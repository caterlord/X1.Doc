---
sidebar_position: 9
title: Reprint Receipt
---

import PosScreen from '@site/src/components/PosScreen';

:::info[Who this is for]
Cashiers and shift managers handling customer requests for an extra receipt copy.
:::

## Before you start

- Confirm the transaction is completed and available in `Orders Overview`.
- Confirm receipt printer is online with paper loaded.

## Steps

1. Tap `Orders Overview`.
2. Select the completed transaction.

   <PosScreen file="functions/fn-reprint-receipt-select-completed-transaction.png" width={1190} height={370} caption="Match the transaction number and closing time before selecting the order." />

   <PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="After selecting the sale, use the receipt button at the bottom right to print another copy." />

3. On the `Completed order` panel, tap `Reprint Receipt`.
4. Wait for the receipt to print.

## What you should see

- A new receipt copy is printed for the selected transaction.
- The action buttons on the `Completed order` panel include `Reprint Receipt`.

## If something goes wrong

- If nothing prints, check printer connection and paper, then retry once.
- If printing still fails, run `Test Print` from `Devices` to confirm printer path.
- If transaction cannot be found, verify date/time range and transaction ID in `Orders Overview`.

## When to ask manager/admin

- Reprint fails after one retry and `Test Print` also fails.
- You need policy confirmation before printing duplicate receipts.
- Transaction history appears missing or inconsistent.
