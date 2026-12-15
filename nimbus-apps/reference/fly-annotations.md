# Fly annotations

**SDK 0.2.0** · 3 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## draw.map

Replace the map layer on the selected aircraft.

The default viewport uses fractions of the expanded map, with (0, 0)
at the top left. Use space="local" and Point.local() for metres in the
map's local frame, or space="gps" and Point.gps() for WGS84 positions.
Geographic and local marks follow the matching map as its view changes.

```text
nimbus.draw.map(marks: Marks, *, space: Literal['local', 'gps', 'viewport'] = 'viewport', target: Target = 'local', ttl_ms: Lifetime = 1000) -> Operation
```

- **Permission** · `draw`
- **Screen** · Fly → map and camera
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `marks` | array of [`Mark`](data-types.md#mark) | Required | min items 1, max items 64 |
| `space` | `'local'`, `'gps'`, `'viewport'` | Default `'viewport'` | — |
| `target` | `str` | Default `'local'` | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |
| `ttl_ms` | `int` | Default `1000` | min 50, max 5000 |

**Example** · Run inside an approved app with `draw`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        from nimbus_sdk import Point, dot
        point = Point.local(right_m=1, forward_m=2)
        op = await nimbus.draw.map([dot(point, text='sample')], space='local')
        (await op.wait()).require_confirmed()
```

**Check the result**

Confirmed means Fly accepted this layer. Only matching views display it. Expiry, source changes and Stop clear it.

Offline lookup · `nimbus-sdk describe draw.map --json`

## draw.camera

Replace this run's camera layer. Use normalized source coordinates and the delivered frame.ref.

```text
nimbus.draw.camera(marks: Marks, *, frame: FrameRef, ttl_ms: Lifetime = 500) -> Operation
```

- **Permission** · `draw`
- **Screen** · Fly → map and camera
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `marks` | array of [`Mark`](data-types.md#mark) | Required | min items 1, max items 64 |
| `frame` | [`FrameRef`](data-types.md#frameref) | Required | — |
| `ttl_ms` | `int` | Default `500` | min 50, max 5000 |

**Example** · Run inside an approved app with `draw`, `video`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        from nimbus_sdk import box
        frame = await nimbus.camera.frame()
        mark = box(.2, .3, .6, .8, text='sample')
        op = await nimbus.draw.camera([mark], frame=frame.ref)
        (await op.wait()).require_confirmed()
```

**Check the result**

Confirmed means Fly accepted this layer. Only matching views display it. Expiry, source changes and Stop clear it.

Offline lookup · `nimbus-sdk describe draw.camera --json`

## draw.clear

Remove this run's annotations immediately. Ending the run clears both layers.

```text
nimbus.draw.clear(view: Literal['camera', 'map', 'all'] = 'all') -> Operation
```

- **Permission** · `draw`
- **Screen** · Fly → map and camera
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `view` | `'camera'`, `'map'`, `'all'` | Default `'all'` | — |

**Check the result**

Confirmed means Fly accepted this layer. Only matching views display it. Expiry, source changes and Stop clear it.

Offline lookup · `nimbus-sdk describe draw.clear --json`
