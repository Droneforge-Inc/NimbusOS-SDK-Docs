# Wi-Fi

**SDK 0.2.0** · 8 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## wifi.status

Read scan results and connectivity. Passwords are never returned.

```text
nimbus.wifi.status() -> WifiStatus
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · No additional prompt
- **Result** · [WifiStatus](data-types.md#wifistatus) · Read only

No arguments.

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.status --json`

## wifi.open

Open the shared Wi-Fi panel and request a scan.

```text
nimbus.wifi.open() -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.open --json`

## wifi.close

Dismiss Wi-Fi and clear the selection.

```text
nimbus.wifi.close() -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.close --json`

## wifi.scan

Refresh the visible Wi-Fi network list.

```text
nimbus.wifi.scan() -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.scan --json`

## wifi.select

Select a listed or hidden network.

```text
nimbus.wifi.select(ssid: Name, *, hidden: bool = False) -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `ssid` | `str` | Required | min characters 1, max characters 128 |
| `hidden` | `bool` | Default `False` | — |

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.select --json`

## wifi.power

Change Wi-Fi radio power after local confirmation.

```text
nimbus.wifi.power(enabled: bool) -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `enabled` | `bool` | Required | — |

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.power --json`

## wifi.connect

Join an operator-approved network. Omit password for an open network.

```text
nimbus.wifi.connect(ssid: Name, *, password: Password = '', automatic: bool = True, hidden: bool = False) -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `ssid` | `str` | Required | min characters 1, max characters 128 |
| `password` | `str` | Default `''` | max characters 128 |
| `automatic` | `bool` | Default `True` | — |
| `hidden` | `bool` | Default `False` | — |

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.connect --json`

## wifi.disconnect

Disconnect the active network after local confirmation.

```text
nimbus.wifi.disconnect() -> Operation
```

- **Permission** · `network`
- **Screen** · Settings → Wi-Fi
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the active network and connectivity after any transition. A successful scan does not establish connectivity.

Follow up with [wifi.status](wi-fi.md).

Offline lookup · `nimbus-sdk describe wifi.disconnect --json`
