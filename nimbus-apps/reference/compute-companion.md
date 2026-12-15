# Compute Companion

**SDK 0.2.0** · 3 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## companion.status

Read the paired companion's visualization, capture age and activity.

```text
nimbus.companion.status() -> CompanionStatus
```

- **Permission** · `video`
- **Screen** · Settings → Camera → Intelligence and Fly → 3D
- **Local confirmation** · No additional prompt
- **Result** · [CompanionStatus](data-types.md#companionstatus) · Read only

No arguments.

**Check the result**

Check the scan identity and the visible view. A camera pose can arrive without geometry.

Follow up with [companion.status](compute-companion.md), [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe companion.status --json`

## companion.view

Choose the flat local map or the available 3D camera views.

```text
nimbus.companion.view(mode: Literal['map', 'orbit', 'follow']) -> Operation
```

- **Permission** · `display`
- **Screen** · Settings → Camera → Intelligence and Fly → 3D
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mode` | `'map'`, `'orbit'`, `'follow'` | Required | — |

**Check the result**

Check the scan identity and the visible view. A camera pose can arrive without geometry.

Follow up with [companion.status](compute-companion.md), [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe companion.view --json`

## companion.point_size

Set the point-cloud marker width in logical pixels.

```text
nimbus.companion.point_size(pixels: Literal[2, 4, 6, 8, 10, 12]) -> Operation
```

- **Permission** · `display`
- **Screen** · Settings → Camera → Intelligence and Fly → 3D
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `pixels` | `2`, `4`, `6`, `8`, `10`, `12` | Required | — |

**Check the result**

Check the scan identity and the visible view. A camera pose can arrive without geometry.

Follow up with [companion.status](compute-companion.md), [map.status](map-and-terrain.md).

Offline lookup · `nimbus-sdk describe companion.point_size --json`
