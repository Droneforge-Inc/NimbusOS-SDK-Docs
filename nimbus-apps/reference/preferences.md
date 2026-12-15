# Preferences

**SDK 0.2.0** · 6 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## settings.status

Read the selected panel, local draft, save status and message.

```text
nimbus.settings.status() -> SettingsStatus
```

- **Permission** · `settings`
- **Screen** · Settings
- **Local confirmation** · No additional prompt
- **Result** · [SettingsStatus](data-types.md#settingsstatus) · Read only

No arguments.

**Check the result**

Check the open section, dirty flag, save time and any persistence error.

Follow up with [settings.status](preferences.md).

Offline lookup · `nimbus-sdk describe settings.status --json`

## settings.open

Open Settings at the requested section.

```text
nimbus.settings.open(section: Literal['drone', 'camera', 'application'] = 'application') -> Operation
```

- **Permission** · `display`
- **Screen** · Settings
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `section` | `'drone'`, `'camera'`, `'application'` | Default `'application'` | — |

**Check the result**

Check the open section, dirty flag, save time and any persistence error.

Follow up with [settings.status](preferences.md).

Offline lookup · `nimbus-sdk describe settings.open --json`

## settings.close

Dismiss Settings without applying an unsaved draft.

```text
nimbus.settings.close() -> Operation
```

- **Permission** · `display`
- **Screen** · Settings
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the open section, dirty flag, save time and any persistence error.

Follow up with [settings.status](preferences.md).

Offline lookup · `nimbus-sdk describe settings.close --json`

## settings.edit

Update the preferences draft only. Flight commands have separate owners.

```text
nimbus.settings.edit(*, speed_mps: Limit | None = None, acceleration_mps2: Limit | None = None, jerk_mps3: Limit | None = None, camera: Literal['live', 'sim'] | None = None, path_yaw: bool | None = None, perimeter: bool | None = None, half_extent_m: Limit | None = None) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `speed_mps` | `number` or `None` | Default `None` | min 0, max 1000 |
| `acceleration_mps2` | `number` or `None` | Default `None` | min 0, max 1000 |
| `jerk_mps3` | `number` or `None` | Default `None` | min 0, max 1000 |
| `camera` | `'live'`, `'sim'` or `None` | Default `None` | — |
| `path_yaw` | `bool` or `None` | Default `None` | — |
| `perimeter` | `bool` or `None` | Default `None` | — |
| `half_extent_m` | `number` or `None` | Default `None` | min 0, max 1000 |

**Check the result**

Check the open section, dirty flag, save time and any persistence error.

Follow up with [settings.status](preferences.md).

Offline lookup · `nimbus-sdk describe settings.edit --json`

## settings.restore

Restore default local preferences in the draft.

```text
nimbus.settings.restore() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the open section, dirty flag, save time and any persistence error.

Follow up with [settings.status](preferences.md).

Offline lookup · `nimbus-sdk describe settings.restore --json`

## settings.save

Persist the visible preference draft to this device.

```text
nimbus.settings.save() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the open section, dirty flag, save time and any persistence error.

Follow up with [settings.status](preferences.md).

Offline lookup · `nimbus-sdk describe settings.save --json`
