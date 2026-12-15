# Speed presets

**SDK 0.2.0** · 5 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## motion.open

Load the active preset into the shared motion tuner.

```text
nimbus.motion.open() -> Operation
```

- **Permission** · `settings`
- **Screen** · Fly → speed preset
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the shared draft and persistence result. The flight owner decides when saving is allowed.

Follow up with [motion.status](speed-presets.md).

Offline lookup · `nimbus-sdk describe motion.open --json`

## motion.edit

Edit speed, response and optional fine tuning in that order.

```text
nimbus.motion.edit(*, speed_mps: Annotated[float, Limits(0.1, 16)] | None = None, feel: Literal['gentle', 'balanced', 'firm'] | None = None, acceleration_mps2: Annotated[float, Limits(0.2, 3)] | None = None, jerk_mps3: Annotated[float, Limits(0.5, 10)] | None = None) -> Operation
```

- **Permission** · `settings`
- **Screen** · Fly → speed preset
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `speed_mps` | `number` or `None` | Default `None` | min 0.1, max 16 |
| `feel` | `'gentle'`, `'balanced'`, `'firm'` or `None` | Default `None` | — |
| `acceleration_mps2` | `number` or `None` | Default `None` | min 0.2, max 3 |
| `jerk_mps3` | `number` or `None` | Default `None` | min 0.5, max 10 |

**Check the result**

Check the shared draft and persistence result. The flight owner decides when saving is allowed.

Follow up with [motion.status](speed-presets.md).

Offline lookup · `nimbus-sdk describe motion.edit --json`

## motion.save

Submit the complete draft for controller admission and persistence.

```text
nimbus.motion.save() -> Operation
```

- **Permission** · `settings`
- **Screen** · Fly → speed preset
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the shared draft and persistence result. The flight owner decides when saving is allowed.

Follow up with [motion.status](speed-presets.md).

Offline lookup · `nimbus-sdk describe motion.save --json`

## motion.dismiss

Close the tuner without saving.

```text
nimbus.motion.dismiss() -> Operation
```

- **Permission** · `settings`
- **Screen** · Fly → speed preset
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the shared draft and persistence result. The flight owner decides when saving is allowed.

Follow up with [motion.status](speed-presets.md).

Offline lookup · `nimbus-sdk describe motion.dismiss --json`

## motion.status

Read the active draft, admission state and persistence message.

```text
nimbus.motion.status() -> MotionStatus
```

- **Permission** · `settings`
- **Screen** · Fly → speed preset
- **Local confirmation** · No additional prompt
- **Result** · [MotionStatus](data-types.md#motionstatus) · Read only

No arguments.

**Check the result**

Check the shared draft and persistence result. The flight owner decides when saving is allowed.

Follow up with [motion.status](speed-presets.md).

Offline lookup · `nimbus-sdk describe motion.status --json`
