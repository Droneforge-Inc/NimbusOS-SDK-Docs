# Pilot history

**SDK 0.2.0** · 3 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## account.profile

Read the signed-in pilot's published profile, including cache status.

```text
nimbus.account.profile() -> ProfileStatus
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [ProfileStatus](data-types.md#profilestatus) · Read only

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.profile --json`

## account.refresh_profile

Request a refresh on the displayed Profile page. Check account.profile afterwards.

```text
nimbus.account.refresh_profile() -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.refresh_profile --json`

## account.activity_day

Select a day in the profile grid. The oldest day is 0 and the newest is 90.

```text
nimbus.account.activity_day(index: Annotated[int, Limits(0, 90)]) -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `index` | `int` | Required | min 0, max 90 |

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.activity_day --json`
