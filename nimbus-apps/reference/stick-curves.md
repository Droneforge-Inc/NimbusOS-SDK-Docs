# Stick curves

**SDK 0.2.0** · 6 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## tuner.status

Read the shared curve table, mode overrides and unsaved changes.

```text
nimbus.tuner.status() -> TunerStatus
```

- **Permission** · `settings`
- **Screen** · Home → Tuner
- **Local confirmation** · No additional prompt
- **Result** · [TunerStatus](data-types.md#tunerstatus) · Read only

No arguments.

**Check the result**

Check the selected axes and active draft. Saving is subject to the controller's disarm checks.

Follow up with [tuner.status](stick-curves.md).

Offline lookup · `nimbus-sdk describe tuner.status --json`

## tuner.load

Read the current controller curve revision into the visible tuner.

```text
nimbus.tuner.load() -> Operation
```

- **Permission** · `settings`
- **Screen** · Home → Tuner
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the selected axes and active draft. Saving is subject to the controller's disarm checks.

Follow up with [tuner.status](stick-curves.md).

Offline lookup · `nimbus-sdk describe tuner.load --json`

## tuner.select

Show one axis and profile on the Tuner screen without editing a curve.

```text
nimbus.tuner.select(axis: StickAxis, *, preset: Preset = 'shared') -> Operation
```

- **Permission** · `display`
- **Screen** · Home → Tuner
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `axis` | `'roll'`, `'pitch'`, `'throttle'`, `'yaw'` | Required | — |
| `preset` | `'shared'`, `'normal'`, `'fast'`, `'rocketship'` | Default `'shared'` | — |

**Check the result**

Check the selected axes and active draft. Saving is subject to the controller's disarm checks.

Follow up with [tuner.status](stick-curves.md).

Offline lookup · `nimbus-sdk describe tuner.select --json`

## tuner.curve

Set a curve in whole percent. Use None to inherit shared pitch or roll.

```text
nimbus.tuner.curve(axis: StickAxis, percent: Annotated[int, Limits(0, 100)] | None = None, *, preset: Preset = 'shared') -> Operation
```

- **Permission** · `settings`
- **Screen** · Home → Tuner
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `axis` | `'roll'`, `'pitch'`, `'throttle'`, `'yaw'` | Required | — |
| `percent` | `int` or `None` | Default `None` | min 0, max 100 |
| `preset` | `'shared'`, `'normal'`, `'fast'`, `'rocketship'` | Default `'shared'` | — |

**Check the result**

Check the selected axes and active draft. Saving is subject to the controller's disarm checks.

Follow up with [tuner.status](stick-curves.md).

Offline lookup · `nimbus-sdk describe tuner.curve --json`

## tuner.save

Submit all edited curves with the original controller identity and revision.

```text
nimbus.tuner.save() -> Operation
```

- **Permission** · `settings`
- **Screen** · Home → Tuner
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the selected axes and active draft. Saving is subject to the controller's disarm checks.

Follow up with [tuner.status](stick-curves.md).

Offline lookup · `nimbus-sdk describe tuner.save --json`

## tuner.discard

Ask to discard unsaved curves and reload the controller's revision.

```text
nimbus.tuner.discard() -> Operation
```

- **Permission** · `settings`
- **Screen** · Home → Tuner
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the selected axes and active draft. Saving is subject to the controller's disarm checks.

Follow up with [tuner.status](stick-curves.md).

Offline lookup · `nimbus-sdk describe tuner.discard --json`
