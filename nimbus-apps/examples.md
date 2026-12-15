# Read telemetry and annotate video

Use the [same virtual environment](first-app.md) and start each project in a new directory. The generated projects share their core logic between the desktop preview and the controller.

## Read a sample

```sh
nimbus-sdk init field-notes
cd field-notes
python preview.py
python -m unittest -v
nimbus-sdk app .
```

Open `app_field_notes.py`. The `report()` function formats a sample offline and on Nimbus. It distinguishes a missing reading from a valid zero. The desktop preview prints three synthetic reports. A controller run requests one local sample using `telemetry`.

Use `nimbus.telemetry.snapshot()` for a single reading. The sample has an availability flag. Check individual values and their age before displaying them. See [Health and telemetry](reference/health-and-telemetry.md).

### The generated telemetry app

```python
"""Log one local telemetry sample. Edit report() and run python preview.py."""

import asyncio

from nimbus_sdk import Nimbus, NimbusError, Telemetry


def report(sample: Telemetry) -> str:
    """Keep missing measurements distinct from real zero readings."""
    if not sample.available:
        return "Local telemetry unavailable"

    battery = sample.battery_percent
    height = sample.height_m
    age = sample.age_ms
    return " | ".join(
        [
            f"Battery {battery:.0f}%" if battery is not None else "Battery unknown",
            f"Height {height:.1f} m" if height is not None else "Height unknown",
            f"Age {age} ms" if age is not None else "Age unknown",
        ]
    )


async def main() -> None:
    """Run inside the approved Nimbus sandbox."""
    async with Nimbus() as nimbus:
        sample = await nimbus.telemetry.snapshot()
        print(report(sample))


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except NimbusError as error:
        raise SystemExit(f"Could not read Nimbus telemetry. {error}") from error
```

## Draw on a camera frame

Return to the parent project directory before running this set of commands.

```sh
nimbus-sdk init framing --template camera
cd framing
python preview.py
python -m unittest -v
nimbus-sdk app .
```

Inspect the grid in `preview.svg`. Open `app_framing.py` and find the loop over `nimbus.camera.frames()`. The starter needs `video` and `draw`. On the controller it draws a grid for 25 frames on the visible local camera.

![Framing preview showing the grid over a synthetic frame](images/framing.svg)

- Use the delivered frame reference for that frame’s annotations. A source change can invalidate an older reference.
- Use normalized camera coordinates relative to the full image. Fly crops them with the preview.
- Local frames contain RGBA pixels. Paired frames carry JPEG bytes. Check the frame format before reading pixels.
- Annotations are separate from the clean frame. A later draw call replaces the layer for that view.

See [Capture and clean video](reference/capture-and-clean-video.md), [Fly annotations](reference/fly-annotations.md) and [stream helpers](helpers.md).

### The generated camera app

```python
"""Draw framing guides on Fly. Edit annotate() and run python preview.py."""

import asyncio

from nimbus_sdk import Frame, Mark, Nimbus, NimbusError, Point, label, line


def annotate(frame: Frame) -> list[Mark]:
    """Return marks in fractions of the source frame, before the display crop."""
    guides: list[Mark] = []
    for fraction in (1 / 3, 2 / 3):
        guides.append(line([Point(fraction, 0), Point(fraction, 1)], width=1))
        guides.append(line([Point(0, fraction), Point(1, fraction)], width=1))
    size = f"{frame.width} × {frame.height}"
    guides.append(label(Point(0.36, 0.38), size))
    return guides


async def main() -> None:
    """Pair every annotation with the exact frame used to compute it."""
    async with asyncio.timeout(12), Nimbus() as nimbus:
        shown = 0
        async for frame in nimbus.camera.frames(fps=5, reconnect=False):
            operation = await nimbus.draw.camera(annotate(frame), frame=frame.ref)
            await operation.wait_confirmed()
            shown += 1
            if shown == 25:
                break


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except TimeoutError:
        raise SystemExit("The camera preview timed out. Check the local feed.")
    except NimbusError as error:
        raise SystemExit(f"Could not draw on the local camera. {error}") from error
```
