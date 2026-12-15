# GPS area, sweep and review

**SDK 0.2.0** · 9 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## plan.gps_points

Set the selected route's GPS points and default terrain-follow setting.

```text
nimbus.plan.gps_points(points: GeoPoints, *, terrain_follow: bool = False) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `points` | array of [`GpsPoint`](data-types.md#gpspoint) | Required | min items 2, max items 80 |
| `terrain_follow` | `bool` | Default `False` | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.gps_points --json`

## plan.lookup

Look up a place or a latitude and longitude for the GPS area picker.

```text
nimbus.plan.lookup(query: Name) -> PlaceSearchStatus
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [PlaceSearchStatus](data-types.md#placesearchstatus) · Read only

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `query` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.lookup --json`

## plan.area

Load the selected GPS area, including street and available satellite imagery.

```text
nimbus.plan.area(*, latitude: Latitude, longitude: Longitude, width_m: Literal[500, 1000, 2000] = 1000) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `latitude` | `number` | Required | min -85.051128779807, max 85.051128779807 |
| `longitude` | `number` | Required | min -180, max 180 |
| `width_m` | `500`, `1000`, `2000` | Default `1000` | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.area --json`

## plan.terrain

Set route-wide GPS terrain following and reset individual overrides, as in Plan.

```text
nimbus.plan.terrain(enabled: bool) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `enabled` | `bool` | Required | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.terrain --json`

## plan.panel

Open a GPS tool or close the current panel.

```text
nimbus.plan.panel(name: Literal['closed', 'add', 'points', 'route', 'sweep', 'occlusions']) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `name` | `'closed'`, `'add'`, `'points'`, `'route'`, `'sweep'`, `'occlusions'` | Required | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.panel --json`

## plan.point_tab

Show one inspector tab for the selected GPS waypoint.

```text
nimbus.plan.point_tab(tab: Literal['position', 'heading', 'timing']) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `tab` | `'position'`, `'heading'`, `'timing'` | Required | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.point_tab --json`

## plan.sweep

Generate a GPS sweep from a WGS84 outline using the operator's offline planner.

```text
nimbus.plan.sweep(outline: Outline, *, spacing_m: Annotated[float, Limits(1, 10000)], angle_deg: Annotated[float, Limits(0, 179.99)] = 0, entry: Annotated[int, Limits(0, 3)] = 0, height_m: Annotated[float, Limits(0.3, 3)] = 1.0) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `outline` | array of [`Coordinate`](data-types.md#coordinate) | Required | min items 3, max items 24 |
| `spacing_m` | `number` | Required | min 1, max 10000 |
| `angle_deg` | `number` | Default `0` | min 0, max 179.99 |
| `entry` | `int` | Default `0` | min 0, max 3 |
| `height_m` | `number` | Default `1.0` | min 0.3, max 3 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.sweep --json`

## plan.cancel_sweep

Cancel outline editing without generating a route.

```text
nimbus.plan.cancel_sweep() -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.cancel_sweep --json`

## plan.review

Read mapped building and terrain warnings for this specific draft.

```text
nimbus.plan.review() -> ReviewStatus
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [ReviewStatus](data-types.md#reviewstatus) · Read only

No arguments.

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.review --json`
