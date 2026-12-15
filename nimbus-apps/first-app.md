# Preview Area on your computer

Area outlines a region on the Fly map for about three seconds. It asks for `display` and `draw` on the local controller. You can check the shape, text and manifest offline.

## 1. Install the matching Python package

Use Python 3.11 or later. This preview requires the `nimbus-controller-sdk` 0.2.0 wheel. If you have a matching starter kit, look in `wheels/`. In a controller release bundle, look in `installer/sdk/wheels/`. Copy the SDK wheel to a directory named `wheels` in your working folder. The package installs PyZMQ as a dependency.

If you only have `nimbusos-sdk` 0.1.9, use the [legacy quick start](../nimbusos-sdk/python-api/quick-start.md) until you have the preview package.

Run these commands from that folder on macOS or Linux.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install ./wheels/nimbus_controller_sdk-0.2.0-py3-none-any.whl
python -c "from nimbus_sdk import Nimbus"
```

If you are offline, include a compatible PyZMQ wheel in the same folder and use `python -m pip install --no-index --find-links ./wheels nimbus-controller-sdk==0.2.0` instead of the install command above. Your computer and controller may need different PyZMQ wheels.

## 2. Generate a map project

Choose a directory that does not already contain a project.

```sh
nimbus-sdk init area --template map
cd area
python preview.py
python -m unittest -v
nimbus-sdk app .
```

Open `preview.svg`. You should see an amber outline labeled **Sample area**. Two tests check the caption and viewport bounds. The last command checks the file and prints its effective manifest without running the app.

![Offline Area preview showing the amber polygon and Sample area label](images/area.svg)

## 3. Make a visible change

Open `app_area.py` and find `annotate()`. Try changing `color="amber"` to `color="lime"` on the polygon, then run `python preview.py` again. Restore the original color before following the upload guide. Coordinates use fractions of the visible map. The top-left corner is `(0, 0)` and the bottom-right corner is `(1, 1)`.

The preview uses a fixed viewport. It cannot verify live terrain, imagery or the controller’s selected view.

## 4. Follow the app from start to finish

This is the generated `app_area.py`. The preview calls only `annotate()`. On Nimbus, `main()` checks the active view, opens the map if necessary and waits for Nimbus to accept the layer. Although the drawing has a four-second lifetime, the app exits after three seconds and Nimbus clears the layer.

```python
"""Mark a region of the Fly map. Edit annotate() and run python preview.py."""

import asyncio

from nimbus_sdk import Mark, Nimbus, NimbusError, Point, label, polygon


def annotate() -> list[Mark]:
    """Use viewport fractions, with (0, 0) at the top left of the map."""
    area = [Point(0.28, 0.42), Point(0.58, 0.26), Point(0.7, 0.56), Point(0.4, 0.68)]
    return [
        polygon(area, color="amber"),
        label(Point(0.4, 0.48), "Sample area", color="amber"),
    ]


async def main() -> None:
    """Expand the local map and show one temporary layer."""
    async with asyncio.timeout(12), Nimbus() as nimbus:
        screen = (await nimbus.screen.status()).require()
        if screen.view is None or screen.target != "local":
            print("Open Fly with the local controller selected.")
            return
        if screen.view != "map":
            opened = await nimbus.screen.show("map")
            await opened.wait_confirmed()

        drawing = await nimbus.draw.map(
            annotate(), space="viewport", target="local", ttl_ms=4000
        )
        await drawing.wait_confirmed()
        # Nimbus removes the layer when this app exits, even if stopped early.
        await asyncio.sleep(3)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except TimeoutError:
        raise SystemExit("The map preview timed out. Check the Fly view.")
    except NimbusError as error:
        raise SystemExit(f"Could not draw on the local map. {error}") from error
```

See [Fly annotations](reference/fly-annotations.md) for the coordinate systems and lifetime limits.

## 5. See which permissions the app needs

```sh
nimbus-sdk grants screen.status screen.show draw.map
nimbus-sdk describe draw.map --json
```

The first command reports `--grant display --grant draw`. The second prints the draw signature and constraints, including the lifetime of the drawing.

Next, [upload the two app files](upload.md) or [inspect the manifest](manifest.md).
