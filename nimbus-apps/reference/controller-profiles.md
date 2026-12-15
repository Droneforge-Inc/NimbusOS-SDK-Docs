# Controller profiles

**SDK 0.2.0** · 11 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## joysticks.status

Read calibration, available profiles and fresh physical inputs. A missing value is unknown.

```text
nimbus.joysticks.status() -> JoystickStatus
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [JoystickStatus](data-types.md#joystickstatus) · Read only

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.status --json`

## joysticks.profile

Read the active complete gamepad profile.

```text
nimbus.joysticks.profile() -> Snapshot
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.profile --json`

## joysticks.samples

Read mapped sticks, signed climb, hardware switches and raw samples from the backend.

```text
nimbus.joysticks.samples() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.samples --json`

## joysticks.devices

Inspect the physical gamepad inventory and selected device.

```text
nimbus.joysticks.devices() -> Snapshot
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.devices --json`

## joysticks.setup

Read calibration and profile request evidence.

```text
nimbus.joysticks.setup() -> Snapshot
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.setup --json`

## joysticks.edit

Edit common deadband, stick sensitivity and switch settings.

```text
nimbus.joysticks.edit(*, deadband: Annotated[float, Limits(0, 0.25)] | None = None, left: Annotated[float, Limits(0.05, 1)] | None = None, right: Annotated[float, Limits(0.05, 1)] | None = None, angle_failsafe: bool | None = None, center_idle: bool | None = None) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `deadband` | `number` or `None` | Default `None` | min 0, max 0.25 |
| `left` | `number` or `None` | Default `None` | min 0.05, max 1 |
| `right` | `number` or `None` | Default `None` | min 0.05, max 1 |
| `angle_failsafe` | `bool` or `None` | Default `None` | — |
| `center_idle` | `bool` or `None` | Default `None` | — |

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.edit --json`

## joysticks.axis

Edit physical axis deadzone or direction in the visible settings draft.

```text
nimbus.joysticks.axis(index: Annotated[int, Limits(0, 3)], *, deadzone: Annotated[float, Limits(0, 0.25)] | None = None, inverted: bool | None = None) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `index` | `int` | Required | min 0, max 3 |
| `deadzone` | `number` or `None` | Default `None` | min 0, max 0.25 |
| `inverted` | `bool` or `None` | Default `None` | — |

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.axis --json`

## joysticks.select

Choose a saved profile for compatible, disarmed hardware.

```text
nimbus.joysticks.select(profile_id: Name) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `profile_id` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.select --json`

## joysticks.save

Request persistence of the complete disarmed profile.

```text
nimbus.joysticks.save() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.save --json`

## joysticks.reload

Restore the active hardware profile in the editor.

```text
nimbus.joysticks.reload() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.reload --json`

## joysticks.calibrate

Start the local calibration workflow. The physical operator must perform the capture.

```text
nimbus.joysticks.calibrate() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Application → Joysticks
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check profile and setup phase. Physical calibration still requires movement at the controller.

Follow up with [joysticks.status](controller-profiles.md), [joysticks.setup](controller-profiles.md).

Offline lookup · `nimbus-sdk describe joysticks.calibrate --json`
