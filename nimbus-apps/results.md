# Check results and handle errors

## Read current state

A status call can return a typed value, a sample with optional fields, or an observation wrapper. Check the result type for the method you selected.

- `controller.status` returns a `ControllerStatus` directly. For example, `armed=None` means the reading is unknown.
- `screen.status` returns a `ScreenStatus` observation. Check `available` before calling `require()`. Calling `require()` on an unavailable observation raises `Unavailable`.
- For telemetry, check the age and whether the individual field is present. A zero value and an unknown value have different meanings.

## Follow an operation

Calls that change state return an `Operation`. The initial response can arrive before the effect is observable. Use `result = await op.wait()`, then check `result.stage`, `result.detail` and `result.evidence`. The original receipt may still show its initial stage.

| Stage | What to do |
| --- | --- |
| `received` or `awaiting_confirmation` | Allow time for processing or the operator’s local decision. |
| `published` or `admitted` | Check the readback listed for the method. These stages alone do not establish completion. |
| `confirmed` | Check the evidence for the specific effect confirmed. |
| `rejected` or `cancelled` | Stop that sequence and review the reported reason. |
| `unconfirmed` | Read fresh state before deciding whether another request is appropriate. |

Use `await op.wait_confirmed()` when a positive confirmation is required and the method can provide it. For a drawing, confirmation means Fly accepted the layer. Whether the operator can see it also depends on the selected view, target and lifetime.

## Recover from errors

For a `NimbusError`, retain the `code` and `request_id` when available. Use the structured code in the program and display the message to the operator.

| Error | Response |
| --- | --- |
| `PermissionDenied` | Check the requested grant, selected target and remaining time. New access needs another operator-approved run. |
| `Unavailable` | Check the active view, device and age of the reading. |
| `Rejected` | Inspect the reported precondition. |
| `Unconfirmed` | Check current state. The action may already have occurred. |
| `ProtocolError` | Compare the SDK version with the controller runtime. |
| `ValueError` | Correct invalid local arguments before sending the request. |
| `TimeoutError` | A bounded wait expired. Check the current state before retrying. |

A lost response does not prove a request failed. Nimbus does not automatically replay a mutation. See [client helpers](helpers.md) and the [API reference](reference/README.md).
