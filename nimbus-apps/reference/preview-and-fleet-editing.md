# Preview and fleet editing

**SDK 0.2.0** · 6 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## plan.preview

Open the planner's route playback. Playback cannot start a mission.

```text
nimbus.plan.preview() -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.preview --json`

## plan.playback

Play, pause, seek to a fraction of the simulation or close the preview.

```text
nimbus.plan.playback(*, playing: bool | None = None, position: Unit | None = None, close: bool = False) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `playing` | `bool` or `None` | Default `None` | — |
| `position` | `number` or `None` | Default `None` | min 0, max 1 |
| `close` | `bool` | Default `False` | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.playback --json`

## plan.fleet

Switch the draft between solo and fleet planning.

```text
nimbus.plan.fleet(enabled: bool) -> Operation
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

Offline lookup · `nimbus-sdk describe plan.fleet --json`

## plan.craft

Select the fleet member whose route is being edited.

```text
nimbus.plan.craft(craft: Craft) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `craft` | `'atlas'`, `'birch'`, `'cedar'` | Required | — |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.craft --json`

## plan.delay

Set the selected fleet member's departure delay in seconds.

```text
nimbus.plan.delay(seconds: Annotated[float, Limits(0, 60)]) -> Operation
```

- **Permission** · `missions`
- **Screen** · Home → Plan
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `seconds` | `number` | Required | min 0, max 60 |

**Check the result**

Edits affect the current draft. Use missions.list after saving and plan.review for mapped obstructions.

Follow up with [plan.status](draft-editing.md).

Offline lookup · `nimbus-sdk describe plan.delay --json`

## fleet.timing

Request a timing check for the selected plan and assigned peers.

```text
nimbus.fleet.timing() -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.timing --json`
