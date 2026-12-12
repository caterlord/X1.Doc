---
sidebar_position: 10
title: Reopen Order
---

import PosScreen from '@site/src/components/PosScreen';

:::info[Who this is for]
Authorized staff correcting a checked/completed transaction.
`Manager only`: many stores restrict reopen actions by policy.
:::

## Before you start

- Confirm the target transaction in `Orders Overview`.
- Confirm customer/store approval for reopening.
- Confirm payment status is clear before reopening.

## Steps

1. Tap `Orders Overview`.
2. Select the target checked/completed transaction.

   <PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="Check the sale and use the reopen action in the right column." />

3. On the `Completed order` panel, tap `Reopen`.
4. When `Confirm to reopen the Txn?` appears, tap `OK`.

   <PosScreen file="functions/fn-reopen-order-confirm-dialog.png" width={930} height={350} caption="Confirm only if you intend to reopen the selected transaction." />

5. If an extra table prompt appears, follow your store policy (store-configuration dependent).
6. Continue editing the reopened order in `Ordering`.

## What you should see

- The transaction returns to an editable order state.
- You are taken back to the order screen to continue changes.

## If something goes wrong

- If you see `Unable to reopen order`, stop and retry once only.
- If a third-party payment warning appears, confirm with manager before continuing.
- If reopen does not proceed after confirmation, keep the transaction ID and escalate.

## When to ask manager/admin

- Third-party payment warnings are unclear.
- Reopen is blocked after retry.
- Policy approval is needed before editing a completed transaction.
