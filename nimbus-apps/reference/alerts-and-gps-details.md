# Alerts and GPS details

**SDK 0.2.0** · 3 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## controller.alerts

Read current and historical operator alerts without dismissing them.

```text
nimbus.controller.alerts() -> Alerts
```

- **Permission** · `telemetry`
- **Screen** · Home and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Alerts](data-types.md#alerts) · Read only

No arguments.

**Check the result**

Check admission and backend readiness separately. A missing armed value means unknown.

Follow up with [controller.status](home-and-navigation.md), [controller.alerts](alerts-and-gps-details.md).

Offline lookup · `nimbus-sdk describe controller.alerts --json`

## screen.alerts

Expand or close the visible alert history. This never acknowledges an alert.

```text
nimbus.screen.alerts(*, expanded: bool = True) -> Operation
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `expanded` | `bool` | Default `True` | — |

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.alerts --json`

## screen.readiness

Show local readiness, open its GPS detail on camera, collapse or hide the card.

```text
nimbus.screen.readiness(page: Literal['overview', 'gps', 'hidden', 'collapsed'] = 'overview') -> Operation
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `page` | `'overview'`, `'gps'`, `'hidden'`, `'collapsed'` | Default `'overview'` | — |

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.readiness --json`
