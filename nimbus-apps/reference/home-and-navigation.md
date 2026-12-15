# Home and navigation

**SDK 0.2.0** · 6 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## controller.status

Read a live kiosk status, including admission, connection and current view.

```text
nimbus.controller.status() -> ControllerStatus
```

- **Permission** · `telemetry`
- **Screen** · Home and Fly
- **Local confirmation** · No additional prompt
- **Result** · [ControllerStatus](data-types.md#controllerstatus) · Read only

No arguments.

**Example** · Run inside an approved app with `telemetry`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        status = await nimbus.controller.status()
        print(status.page, status.backend_ready)
```

**Check the result**

Check admission and backend readiness separately. A missing armed value means unknown.

Follow up with [controller.status](home-and-navigation.md), [controller.alerts](alerts-and-gps-details.md).

Offline lookup · `nimbus-sdk describe controller.status --json`

## screen.status

Inspect the current page, visible panels, main view, flight lock and target.

```text
nimbus.screen.status() -> ScreenStatus
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [ScreenStatus](data-types.md#screenstatus) · Read only

No arguments.

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.status --json`

## screen.open

Navigate to a named page. Select local before leaving a paired Fly view. Armed and pending-run locks still apply.

```text
nimbus.screen.open(page: Page) -> Operation
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `page` | `'home'`, `'apps'`, `'nodes'`, `'profile'`, `'plan'`, `'fly'`, `'tuner'` | Required | — |

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.open --json`

## screen.show

Make the camera or map the main Fly surface. Preserve its current viewport.

```text
nimbus.screen.show(view: Literal['camera', 'map']) -> Operation
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `view` | `'camera'`, `'map'` | Required | — |

**Example** · Run inside an approved app with `display`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        op = await nimbus.screen.show('map')
        (await op.wait()).require_confirmed()
```

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.show --json`

## screen.node_picker

Show or hide the Fly node picker.

```text
nimbus.screen.node_picker(*, visible: bool = True) -> Operation
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `visible` | `bool` | Default `True` | — |

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.node_picker --json`

## screen.mission_picker

Open or dismiss the Fly mission picker without changing the selection.

```text
nimbus.screen.mission_picker(*, visible: bool = True) -> Operation
```

- **Permission** · `display`
- **Screen** · Home → workspace
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `visible` | `bool` | Default `True` | — |

**Check the result**

Check page, view and the relevant panel. A flight lock or draft can block navigation.

Follow up with [screen.status](home-and-navigation.md).

Offline lookup · `nimbus-sdk describe screen.mission_picker --json`
