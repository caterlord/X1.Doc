---
sidebar_position: 6
title: Refunds and Voids
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Shift managers and authorized staff handling post-order corrections.
:::

## Before you start

- Confirm the target transaction number
- Confirm with customer/store policy
- Know whether transaction is in-progress or completed

## Choose the correct action

<Tabs>
  <TabItem value="void" label="Void in-progress txn">
1. Open the in-progress order.
2. Tap function menu (three dots).
3. In `Select Function`, tap `Void Txn`.
4. If `Void Txn` is on another page, tap `Previous` or `Next`.
5. Confirm `Confirm to void the Txn?`.
6. Complete required reason selection.

<PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="Use the void action on the open order. Check the order number before confirming." />

<PosScreen file="client/cl-20-void-confirm-dialog.png" width={910} height={350} caption="Cancel if the wrong transaction is open." />

  </TabItem>
  <TabItem value="return" label="Return completed txn">
1. Open `Orders Overview` and select completed transaction.
2. Tap `Return`.
3. Confirm `Confirm to return the Txn?`.
4. Complete refund payment steps.

<PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="Match the payment in the middle to the order on the left before choosing an action on the right." />

<PosScreen file="client/cl-21-return-confirm-dialog.png" width={910} height={350} caption="Verify that this is a return against the original completed sale." />

  </TabItem>
</Tabs>

## If something goes wrong

:::warning[`Void` is blocked]
Send/clear pending edits first, then retry.
:::

:::note[`Modify Payment` restrictions]
Some third-party linked payments cannot be fully modified.
Use `Return` flow when store policy requires a true reversal.
:::

<PosScreen file="client/cl-22-modify-payment-3rdparty-warning.png" width={930} height={350} caption="This warning limits changes to the payment method name." />

## Do and don't

:::tip[Do]
Use `Void` for in-progress transactions, and use `Return` for completed transactions.
:::

:::danger[Don't]
Do not use repeated blind retries when payment status is unclear.
:::

## When to ask manager/admin

- High-value or exception refunds
- Third-party payment modification restrictions
- Policy conflicts on void/return decisions

## Related guides

- [Function: Void vs Return](../functions/void-vs-return)
- [Function: Reopen Order](../functions/reopen-order)
- [Function: Reprint Receipt](../functions/reprint-receipt)
