# Enrollment and uploads

**SDK 0.2.0** · 8 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## account.status

Read the current enrollment and cloud state, without credentials or pairing codes.

```text
nimbus.account.status() -> AccountStatus
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [AccountStatus](data-types.md#accountstatus) · Read only

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.status --json`

## account.refresh

Request current account and recording transfer state.

```text
nimbus.account.refresh() -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.refresh --json`

## account.sign_in

Begin browser or phone authentication on the controller.

```text
nimbus.account.sign_in(*, with_phone: bool = False) -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `with_phone` | `bool` | Default `False` | — |

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.sign_in --json`

## account.sign_out

Request local sign-out with the controller's normal disarm and shutdown gates.

```text
nimbus.account.sign_out() -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.sign_out --json`

## account.retry_save

Retry saving the operator enrollment after a storage failure.

```text
nimbus.account.retry_save() -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.retry_save --json`

## account.cancel_sign_in

Cancel the active sign-in prompt.

```text
nimbus.account.cancel_sign_in() -> Operation
```

- **Permission** · `account`
- **Screen** · Home → Account and enrollment
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Sign-in can require a person at a second device. Check the final account and admission state.

Follow up with [account.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe account.cancel_sign_in --json`

## recordings.status

Read upload preference and pending, uploaded and failed flight counts.

```text
nimbus.recordings.status() -> RecordingsStatus
```

- **Permission** · `account`
- **Screen** · Settings → Application → uploads
- **Local confirmation** · No additional prompt
- **Result** · [RecordingsStatus](data-types.md#recordingsstatus) · Read only

No arguments.

**Check the result**

Read the upload setting and pending, uploaded and failed counts independently.

Follow up with [recordings.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe recordings.status --json`

## recordings.uploads

Change the operator's flight recording upload preference.

```text
nimbus.recordings.uploads(enabled: bool) -> Operation
```

- **Permission** · `account`
- **Screen** · Settings → Application → uploads
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `enabled` | `bool` | Required | — |

**Check the result**

Read the upload setting and pending, uploaded and failed counts independently.

Follow up with [recordings.status](enrollment-and-uploads.md).

Offline lookup · `nimbus-sdk describe recordings.uploads --json`
