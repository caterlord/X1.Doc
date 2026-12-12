---
sidebar_position: 5
title: Void vs Return
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Rule]
Use `Void` for in-progress transactions. Use `Return` for completed transactions.
:::

## Steps

<Tabs>
  <TabItem value="void" label="Void">
1. Open in-progress order.
2. Tap function menu.
3. In `Select Function`, tap `Void Txn`.
4. If `Void Txn` is on another page, tap `Previous` or `Next`.
5. Confirm prompt.

<PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="Use the void action on the open order. Check the order number before confirming." />

<PosScreen file="client/cl-20-void-confirm-dialog.png" width={910} height={350} caption="Cancel if the wrong transaction is open." />

  </TabItem>
  <TabItem value="return" label="Return">
1. Open completed transaction.
2. Tap `Return`.
3. Confirm prompt.
4. Complete refund payment flow.

<PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="Match the payment in the middle to the order on the left before choosing an action on the right." />

<PosScreen file="client/cl-21-return-confirm-dialog.png" width={910} height={350} caption="Verify that this is a return against the original completed sale." />

  </TabItem>
</Tabs>

## If something goes wrong

:::warning[Action blocked]
Clear pending edits and retry once.
:::

## When to ask manager/admin

- High-value refund/void
- Third-party linked payment restrictions
