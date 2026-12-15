# Draft editing

**SDK 0.2.0** · 15 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## plan.status

Read the open editor, route, draft flags, active point and review state.

```text
nimbus.plan.status() -> PlannerStatus
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [PlannerStatus](data-types.md#plannerstatus) · Read only

No arguments.

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.status --json`

## plan.create

Begin a new draft in Plan. A GPS draft also needs an area.

```text
nimbus.plan.create(name: Name, *, kind: Literal['local', 'gps'] = 'local', fleet: bool = False) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `name` | `str` | Required | min characters 1, max characters 128 |
| `kind` | `'local'`, `'gps'` | Default `'local'` | — |
| `fleet` | `bool` | Default `False` | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.create --json`

## plan.edit

Open a saved mission in the visible planner.

```text
nimbus.plan.edit(mission_id: Name, *, fleet: bool = False) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |
| `fleet` | `bool` | Default `False` | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.edit --json`

## plan.rename

Rename this draft.

```text
nimbus.plan.rename(name: Name) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `name` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.rename --json`

## plan.coordinates

Switch a new unsaved draft between local and GPS coordinates.

```text
nimbus.plan.coordinates(kind: Literal['local', 'gps']) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `kind` | `'local'`, `'gps'` | Required | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.coordinates --json`

## plan.local_points

Replace the selected local draft route with two to 24 body-relative points.

```text
nimbus.plan.local_points(points: LocalPoints) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `points` | array of [`Waypoint`](data-types.md#waypoint) | Required | min items 2, max items 24 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.local_points --json`

## plan.select_point

Select a zero-based waypoint in the editor.

```text
nimbus.plan.select_point(index: PointIndex) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `index` | `int` | Required | min 0, max 79 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.select_point --json`

## plan.insert

Insert a local or GPS point. Omit index to append.

```text
nimbus.plan.insert(point: RoutePoint, *, index: PointIndex | None = None) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `point` | [`Waypoint`](data-types.md#waypoint) or [`GpsPoint`](data-types.md#gpspoint) | Required | — |
| `index` | `int` or `None` | Default `None` | min 0, max 79 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.insert --json`

## plan.move

Replace a waypoint's coordinates, height, heading and optional terrain settings.

```text
nimbus.plan.move(index: PointIndex, point: RoutePoint) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `index` | `int` | Required | min 0, max 79 |
| `point` | [`Waypoint`](data-types.md#waypoint) or [`GpsPoint`](data-types.md#gpspoint) | Required | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.move --json`

## plan.remove

Remove a waypoint. Sweep conversion still requires operator confirmation.

```text
nimbus.plan.remove(index: PointIndex) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `index` | `int` | Required | min 0, max 79 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.remove --json`

## plan.reorder

Move one waypoint to another position in the same route.

```text
nimbus.plan.reorder(index: PointIndex, to: PointIndex) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `index` | `int` | Required | min 0, max 79 |
| `to` | `int` | Required | min 0, max 79 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.reorder --json`

## plan.timing

Set route timing. Local speed tops out at 1 m/s. GPS needs a positive hold.

```text
nimbus.plan.timing(*, speed_mps: Annotated[float, Limits(0.1, 6)], hold_s: Annotated[float, Limits(0, 30)]) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `speed_mps` | `number` | Required | min 0.1, max 6 |
| `hold_s` | `number` | Required | min 0, max 30 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.timing --json`

## plan.save

Save through the visible editor's map and occlusion checks. Optionally select it.

```text
nimbus.plan.save(*, select: bool = False) -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Save
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `select` | `bool` | Default `False` | — |

**Check the result**

Read back the saved mission ID and points. Saving a route never starts it.

Follow up with [missions.list](mission-library-and-execution.md), [missions.get](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe plan.save --json`

## plan.back

Return to the library or previous page. Unsaved changes require local confirmation.

```text
nimbus.plan.back() -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.back --json`

## plan.help

Show or dismiss contextual help for the visible mission editor.

```text
nimbus.plan.help(*, visible: bool = True) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `visible` | `bool` | Default `True` | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.help --json`
