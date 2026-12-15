# Capture and clean video

**SDK 0.2.0** · 6 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## camera.select

Select a local device by the stable ID from camera.status().

```text
nimbus.camera.select(device_id: Name) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `device_id` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.select --json`

## camera.status

List local devices and supported modes, the active source and capture state.

```text
nimbus.camera.status() -> CameraStatus
```

- **Permission** · `video`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [CameraStatus](data-types.md#camerastatus) · Read only

No arguments.

**Example** · Run inside an approved app with `video`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        for camera in (await nimbus.camera.status()).require().devices:
            print(camera.name, camera.id)
```

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.status --json`

## camera.open

Open the current camera selection through the existing capture owner.

```text
nimbus.camera.open() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.open --json`

## camera.close

Close the local preview and invalidate outstanding frames.

```text
nimbus.camera.close() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.close --json`

## camera.mode

Select a mode by its zero-based index. None restores automatic negotiation.

```text
nimbus.camera.mode(mode_index: Annotated[int, Limits(0, 1023)] | None = None) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mode_index` | `int` or `None` | Default `None` | min 0, max 1023 |

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.mode --json`

## camera.frame

Wait for the next clean frame. Use frames() for continuous, pull-based delivery.

```text
nimbus.camera.frame() -> Frame
```

- **Permission** · `video`
- **Screen** · Fly → selected source
- **Local confirmation** · No additional prompt
- **Result** · [Frame](data-types.md#frame) · Read only

No arguments.

**Example** · Run inside an approved app with `video`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        async for frame in nimbus.camera.frames(fps=5):
            print(frame.source, frame.format, frame.width, frame.height)
```

**Check the result**

RGBA8 pixels are a separate tightly packed binary part. JPEG is one compressed peer frame. Compare source, generation and sequence.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.frame --json`

### Stream with camera.frames

Use `async for` with this helper. It reads `camera.frame` on demand.

```text
nimbus.camera.frames(*, fps: float = 15, reconnect: bool = True) -> AsyncGenerator[Frame]
```

Yield fresh frames on demand. Slow readers skip frames without queuing.

Only one request is outstanding. The next frame can belong to a different
source. Use its ref for annotations. Set reconnect=False to fail on loss.

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `fps` | `number` | Default `15` | greater than 0, max 15 |
| `reconnect` | `bool` | Default `True` | — |
