# Map and terrain

**SDK 0.2.0** · 9 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## map.status

Inspect the mounted map and its available gestures.

```text
nimbus.map.status() -> MapStatus
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [MapStatus](data-types.md#mapstatus) · Read only

No arguments.

**Example** · Run inside an approved app with `display`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        view = await nimbus.map.status()
        if view.available:
            print(view.require().actions)
```

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.status --json`

## map.pan

Drag the map by fractions of its width and height. Positive is right or down.

```text
nimbus.map.pan(*, dx: Axis, dy: Axis) -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `dx` | `number` | Required | min -1, max 1 |
| `dy` | `number` | Required | min -1, max 1 |

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.pan --json`

## map.zoom

Zoom about a viewport fraction. A factor greater than one zooms in.

```text
nimbus.map.zoom(factor: Zoom, *, x: Unit = 0.5, y: Unit = 0.5) -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `factor` | `number` | Required | min 0.1, max 10 |
| `x` | `number` | Default `0.5` | min 0, max 1 |
| `y` | `number` | Default `0.5` | min 0, max 1 |

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.zoom --json`

## map.fit

Fit the route or the visible data using the map's own bounds.

```text
nimbus.map.fit() -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.fit --json`

## map.layer

Choose Satellite or Map on a geographic display.

```text
nimbus.map.layer(*, satellite: bool) -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `satellite` | `bool` | Required | — |

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.layer --json`

## map.perspective

Switch between a flat map and the 3D terrain view where available.

```text
nimbus.map.perspective(*, enabled: bool) -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `enabled` | `bool` | Required | — |

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.perspective --json`

## map.orbit

Adjust a 3D map's orbit in degrees.

```text
nimbus.map.orbit(*, yaw_deg: Degrees, pitch_deg: Degrees) -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `yaw_deg` | `number` | Required | min -360, max 360 |
| `pitch_deg` | `number` | Required | min -360, max 360 |

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.orbit --json`

## map.reset_orientation

Reset the 3D orientation with the same control as the on-screen compass.

```text
nimbus.map.reset_orientation() -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.reset_orientation --json`

## map.credits

Expand or collapse the current offline map's attribution.

```text
nimbus.map.credits(*, expanded: bool) -> Operation
```

- **Permission** · `display`
- **Screen** · Fly or Plan → map
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `expanded` | `bool` | Required | — |

**Check the result**

Inspect actions on the displayed map. Layer changes may be loading after admission.

Follow up with [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe map.credits --json`
