---
sidebar_position: 2
title: Troubleshooting
---

import PosScreen from '@site/src/components/PosScreen';

:::info[How to use this page]
Use the symptom index first, then open only the matching issue card below.
:::

## Quick Symptom Index

| Symptom | First action | Jump to |
| --- | --- | --- |
| Cannot sign in | Retry PIN once, check internet | [Login fails](#login-fails) |
| Printer/device not ready | Check status, run `Test Print` | [Printer or device not ready](#printer-or-device-not-ready) |
| `POS Code is required` | Fill `POS Code` in `Settings` | [POS code required](#pos-code-required) |
| Payment fails or is unclear | Check whether the customer was charged | [Payment cannot complete](#payment-cannot-complete) |
| Cannot modify completed payment | Check third-party/payment lock rules | [Modify payment is blocked](#modify-payment-is-blocked) |
| Cannot split/merge/void | Send pending items, clear edits | [Split, merge, or void is blocked](#split-merge-or-void-is-blocked) |
| Day-end cannot proceed | Re-check business date and pending transactions | [Day-end cannot proceed](#day-end-cannot-proceed) |

## Global Triage Rules

:::warning[Stop repeated retries]
If the result is unclear, stop. Do not retry, switch methods or start a new order. Ask a manager to [check the payment](../client/payment-errors-and-retry.md).
:::

:::note[Always capture evidence before escalation]
Keep transaction number, terminal POS code, timestamp, and the exact on-screen message.
:::

For log handling and retention expectations, see [Data Retention and Storage](./data-retention-and-storage.md).

## Issues by Symptom

### Login fails

<details>
  <summary>Open steps</summary>

1. Re-enter PIN carefully and tap `SIGN IN`.
2. Confirm correct staff account/role is being used.
3. Verify internet is stable.

Escalate to manager/admin when:

1. Login still fails after two attempts.
2. Subscription/offline warning blocks login.

</details>

### Printer or device not ready

<details>
  <summary>Open steps</summary>

1. Open `Devices` -> `Printer`.
2. Check status dot and open `Info`.
3. Run `Test Print`.
4. Check paper, cover, and network.
5. Use `Manage Spooler` if queue is stuck.
6. Open the spooler job details and check `Status`, `Attempts`, `Next retry`, and `Error`.
7. If the job is `Waiting for auto retry`, bring the printer back online and wait for the retry. If it is `Permanent error`, remove the failed job and resend the print request after the printer is ready.

Escalate to manager/admin when:

1. Test print keeps failing.
2. Printer remains offline after local checks.
3. Spooler jobs keep returning to `Error` after automatic or manual retry.

<PosScreen file="functions/fn-printer-spooler-needs-attention-actions.png" width={1080} height={730} caption="Check which print job needs attention before retrying it." />

</details>

### POS code required

<details>
  <summary>Open steps</summary>

1. Open `Settings` -> `General`.
2. Fill `POS Code`.
3. Tap `Save`.
4. Return to `Devices` and retry.

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="If the printer list asks for a POS code, check this terminal’s settings first." />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="Enter the POS code assigned to this terminal, then save." />

Escalate to manager/admin when:

1. Cashier cannot edit settings.
2. POS code is unknown or rejected.

</details>

### Payment cannot complete

<details>
  <summary>Open steps</summary>

1. Compare the POS payment line with the terminal result. If processing continues, wait.
2. For a completed sale with a missing receipt, [reprint it](../functions/reprint-receipt.md).
3. Retry once only if the attempt failed or was cancelled, you have confirmed no charge and shop policy allows it. Use Octopus for an Octopus-linked discount.

If the result is unclear, stop. Do not retry, switch methods or start a new order. Ask a manager to [check the payment](../client/payment-errors-and-retry.md).

Escalate to manager/admin when:

1. Payment outcome is unclear (duplicate risk).
2. Payment flow appears stuck.

<PosScreen file="client/cl-17-payment-failed-dialog.png" width={910} height={410} caption="Even after a failure message, check for a charge before retrying." />

</details>

### Modify payment is blocked

<details>
  <summary>Open steps</summary>

1. Check whether payment is third-party linked.
2. Follow store policy for correction (often `Return` flow).
3. Record transaction details before handoff.

Escalate to manager/admin when:

1. Financial impact requires approval.
2. Both modify and return paths are blocked.

<PosScreen file="client/cl-22-modify-payment-3rdparty-warning.png" width={930} height={350} caption="This message limits changes to the payment method name." />

</details>

### Split, merge, or void is blocked

<details>
  <summary>Open steps</summary>

1. Send unsent items.
2. Clear pending edits.
3. Retry action once.

Escalate to manager/admin when:

1. Action stays blocked after clean retry.
2. Operation needs manager approval.

</details>

### Day-end cannot proceed

<details>
  <summary>Open steps</summary>

1. Ask the manager to check the business period and any open orders or uncertain payments.
2. If there is no pending day or the date already closed, check the existing report. Do not close a different date to get a printout.
3. Follow the [manager’s closing checks](../client/end-of-day.md) before proceeding.

Escalate to admin when:

1. Business date appears incorrect.
2. Day-end validation remains blocked.
3. Selected-date turnover/report output is inconsistent after successful day-end.

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="Check the pending period on the left before using the date picker on the right." />

</details>

## Escalation Data Template

Always provide:

- Terminal POS code
- User name
- Transaction/receipt number (if applicable)
- Exact screen/action
- Error message text
- Timestamp
