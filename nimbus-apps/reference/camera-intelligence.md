# Camera intelligence

**SDK 0.2.0** · 6 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## camera.detect

Enable or disable local object detection for this session.

```text
nimbus.camera.detect(enabled: bool) -> Operation
```

- **Permission** · `intelligence`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `enabled` | `bool` | Required | — |

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.detect --json`

## camera.depth

Enable or disable local depth estimation for this session.

```text
nimbus.camera.depth(enabled: bool) -> Operation
```

- **Permission** · `intelligence`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `enabled` | `bool` | Required | — |

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.depth --json`

## camera.opacity

Set the shared depth or companion mask opacity, from transparent to opaque.

```text
nimbus.camera.opacity(value: Unit) -> Operation
```

- **Permission** · `intelligence`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `value` | `number` | Required | min 0, max 1 |

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.opacity --json`

## camera.overlays

Read detection boxes and depth samples for the active Fly source.

Pass frame.ref to reject source changes. Results are asynchronous and
have independent ages. Compute Companion data is on frame.companion.

```text
nimbus.camera.overlays(*, frame: FrameRef | None = None) -> OverlayStatus
```

- **Permission** · `video`
- **Screen** · Fly → Intelligence
- **Local confirmation** · No additional prompt
- **Result** · [OverlayStatus](data-types.md#overlaystatus) · Read only

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `frame` | [`FrameRef`](data-types.md#frameref) or `None` | Default `None` | — |

**Example** · Run inside an approved app with `video`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        frame = await nimbus.camera.frame()
        result = (await nimbus.camera.overlays(frame=frame.ref)).require()
        if result.depth:
            print(result.depth.meters_at(0.5, 0.5))
```

**Check the result**

Check each result's own capture identity and age. Frame references fence source changes, not time alignment.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.overlays --json`

## camera.probe

Move the depth probe to a normalized viewport coordinate, after cropping.

```text
nimbus.camera.probe(x: Unit, y: Unit) -> Operation
```

- **Permission** · `intelligence`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `x` | `number` | Required | min 0, max 1 |
| `y` | `number` | Required | min 0, max 1 |

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.probe --json`

## camera.clear_probe

Remove the temporary depth probe.

```text
nimbus.camera.clear_probe() -> Operation
```

- **Permission** · `intelligence`
- **Screen** · Settings → Camera and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active source and epoch. Use a fresh frame for image measurements.

Follow up with [camera.status](capture-and-clean-video.md).

Offline lookup · `nimbus-sdk describe camera.clear_probe --json`
