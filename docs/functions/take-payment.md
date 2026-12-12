---
sidebar_position: 4
title: Take Payment
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Cashiers handling checkout.
:::

## Before you start

- Order is ready for payment
- Customer confirms payment method

## Steps

<Tabs>
  <TabItem value="amount" label="Amount">
1. Tap `Checkout`.
2. Stay on `Amount`.
3. Select payment method.
4. Enter amount and tap `Pay`.

<PosScreen file="client/cl-13-checkout-payment-methods-more.png" width={940} height={710} caption="Check the total and select a payment method on the right. The pencil beside the amount opens the payment remark." />

  </TabItem>
  <TabItem value="split-by-amount" label="Split By Amount">
1. Tap `Split By Amount`.
2. Add first partial payment.
3. Add remaining amount.
4. Tap `Pay`.

<PosScreen file="client/cl-14-checkout-split-by-amount.png" width={940} height={710} caption="Check the first payment of 20 and the remaining 22 before adding the next payment." />

  </TabItem>
</Tabs>

## What you should see

- `Unpaid` amount decreases correctly
- Paid lines are recorded by method

## If something goes wrong

:::warning[Payment failure]
If the result is unclear, stop. Do not retry, switch methods or start a new order. Ask a manager to [check the payment](../client/payment-errors-and-retry.md).

Retry once only if the attempt failed or was cancelled, you have confirmed no charge and shop policy allows it.
:::

## When to ask manager/admin

- Payment outcome is unclear
- Payment stays stuck or locked
