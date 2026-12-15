---
sidebar_position: 5
title: Payment Errors and Retry
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[Could the customer have been charged?]
Keep the original order open. Do not collect again, change methods, cancel a paid line or force-close POS while the result is unclear.
:::

For cashiers and managers. Keep the register and payment terminal available. Ask one person to handle the incident.

## Compare both results

1. Note the order number, amount, time and payment method.
2. Read the POS payment line and any message on the terminal. If it is still processing, follow the terminal prompts and wait.
3. If the screens disagree, ask a manager to check the matching transaction in the provider’s records. Match the time, amount and payment reference. A missing receipt or a customer notification alone cannot settle the question.

<PosScreen file="client/cl-17-payment-failed-dialog.png" width={910} height={410} caption="This Octopus payment failed. Check whether the customer was charged before continuing." />

For **KPay**, POS checks the original payment when you tap `Stop waiting`. The customer may still have been charged. If a settled bill shows `KPay reconciliation required`, ask a manager to check the original transaction in KPay and resolve any duplicate charge before selecting `Complete reconciliation`.

{/* Screenshot pending: cl-kpay-reconciliation.png */}

## Choose the next action

- **Approved and the POS sale is complete.** Check the total in [Orders Overview](./orders-overview.md). If only the paper is missing, [reprint the receipt](../functions/reprint-receipt.md).
- **Approved on the terminal but missing in POS, timed out or unknown.** Hold the sale and contact the manager. Keep the transaction reference for support. Do not take cash as a replacement.
- **Failed or cancelled, with no charge confirmed.** Correct the cause. If the method is still valid and your shop allows it, retry once. Check the new result before doing anything else.
- **A second attempt failed.** Stop and check both attempts. Only consider another permitted method after a manager verifies neither was charged. An Octopus-linked discount requires Octopus.

<PosScreen file="client/cl-18-payment-retry-state.png" width={910} height={410} caption="Use Retry only after you verify that no payment went through." />

## Check the outcome

A completed sale should match the amount collected. For a split bill, check each successful payment and the remaining balance separately. For example, if 20 of 42 was accepted, check the other 22 before collecting more. Never repeat the full 42.

Some approved payments are locked. Cancelling checkout can affect existing payment lines. Ask a manager to [review a completed sale](./refunds-and-voids.md) before making corrections.

## Hand over an unresolved payment

Record the shop, POS code, table or pickup number, transaction number, amount, method, time, exact messages on both screens and the result of each attempt. Include a provider reference if available. Leave out PINs, passwords and full card numbers.

[Return to checkout](./checkout-and-payments.md) · [Shift handover](./daily-operations.md)
