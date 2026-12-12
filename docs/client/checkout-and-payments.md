---
sidebar_position: 4
title: Checkout and Payments
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Cashiers collecting payment, plus managers handling special payment cases.
:::

## Before you start

- Order is ready for payment
- Customer confirms how they want to pay
- You are on checkout screen
- You know whether `Round For Cash Only` is enabled in `Settings` -> `System`

## Choose the right payment mode

For a bill of 42, check what the guests want before taking payment.

- One guest pays 42 → `Amount`.
- Two guests pay 20 and 22 → `Split By Amount`. After the first payment, check that `Unpaid` shows 22 before continuing.
- Each guest pays for their own dishes → `Split By Item`. Agree who pays for shared items first.
- A guest pays in advance → `Deposit`. Check the remaining balance before treating the bill as settled.

<Tabs>
  <TabItem value="amount" label="Amount (single/normal)">
1. Stay on `Amount`.
2. Select payment method.
3. If the method is not visible, tap `More`, then choose it in `Payment Methods`.
4. If `Payment Methods` shows many choices, tap `Previous` or `Next` to move between pages.
5. Enter amount, then tap `Pay`.
6. Confirm payment line updates correctly.

<PosScreen file="client/cl-13-checkout-payment-methods-more.png" width={940} height={710} caption="Check the total and select a payment method on the right. The pencil beside the amount opens the payment remark." />

  </TabItem>
  <TabItem value="split-amount" label="Split By Amount">
1. Tap `Split By Amount`.
2. Add first partial payment and method.
3. Add remaining payment(s) until `Unpaid` becomes zero.
4. Tap `Pay`.

<PosScreen file="client/cl-14-checkout-split-by-amount.png" width={940} height={710} caption="Check the first payment of 20 and the remaining 22 before adding the next payment." />

  </TabItem>
  <TabItem value="deposit" label="Deposit">
1. Tap `Deposit`.
2. Select method and amount.
3. Fill `Deposit Remark` if required.
4. Tap `Pay`.

<PosScreen file="client/cl-15-checkout-deposit-tab.png" width={940} height={710} caption="Use the deposit tab for advance payments. Add a remark at the bottom left if needed." />

  </TabItem>
  <TabItem value="split-item" label="Split By Item">
1. Tap `Split By Item`.
2. Move items with `>` or `All`.
3. Tap `Next`.
4. Complete payment for each split order.

<PosScreen file="client/cl-16-checkout-split-by-item.png" width={940} height={710} caption="Select a dish on the left and use the arrow to move it. Review the right side before continuing." />

  </TabItem>
</Tabs>

:::tip[Split By Item with unsent items]
You can start `Split By Item` checkout even when some order lines are not yet sent.
:::

:::note[Cash-only rounding behavior]
When `Round For Cash Only` is enabled, rounding is applied only when cash is part of the current checkout payment.
:::

## Add remarks when required

1. Select the payment method you will use.
2. Tap the edit button beside `Paid` to enter `Payment Remark`.
3. Enter the remark, then confirm before you finish payment.
4. For `Deposit`, tap `Deposit Remark` before `Pay`.
5. Confirm the remark is saved before you complete checkout.

## What you should see

- `Rounding` and total values refresh after modifier/discount changes during checkout
- The `Paid` summary area shows an edit button for `Payment Remark`

## If something goes wrong

:::warning[Payment seems stuck]
Do not force-close the app while payment is processing.
:::

:::tip[Payment failed]
If the result is unclear, stop. Do not retry, switch methods or start a new order. Ask a manager to [check the payment](../client/payment-errors-and-retry.md).

Retry once only if the attempt failed or was cancelled, you have confirmed no charge and shop policy allows it.
:::

:::note[Table remains locked after leaving checkout]
Leave checkout and reopen the order once. If table remains locked, escalate with table code and timestamp.
:::

## When to ask manager/admin

- Payment result is unclear (possible duplicate charge risk)
- Third-party linked payment cannot be modified
- Required payment method is blocked by configuration
