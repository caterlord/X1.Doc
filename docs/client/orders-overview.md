---
title: Orders Overview
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Cashiers and managers who need to find existing transactions quickly.
:::

## Before you start

- You are signed in
- You can access `Orders Overview` from the left menu

## What this screen is for

Use `Orders Overview` to find open, completed, deposit, or searched transactions, then open the target order for action.

## Main views

<Tabs>
  <TabItem value="open" label="Open">
Shows in-progress transactions that are not completed.

<PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="Match the table, transaction number and total before opening an order." />

  </TabItem>
  <TabItem value="closed" label="Closed">
Shows completed transactions for return/reprint/reopen workflows.

<PosScreen file="functions/fn-reprint-receipt-select-completed-transaction.png" width={1190} height={370} caption="Match the transaction number and closing time before selecting the order." />

  </TabItem>
  <TabItem value="deposit" label="Deposit">
Shows deposit-related transactions.

<PosScreen file="client/cl-59-orders-deposit.png" width={1190} height={370} caption="Check the recorded deposit of 20 against the order total of 42." />

  </TabItem>
  <TabItem value="search" label="Search">
Lets you search by supported fields from the search dialog.

<PosScreen file="client/cl-27-orders-overview-search-dialog.png" width={760} height={860} caption="Set the date range first, then narrow the search by time or transaction status." />

  </TabItem>
</Tabs>

## Steps

1. Tap `Orders Overview` in the left menu.
2. Choose the correct tab (`Open`, `Closed`, `Deposit`, or `Search`).
3. Use search/filter/sort if needed.
4. Tap the target transaction.
5. Continue with the required action (view, return, reopen, reprint, etc.).

## What you should see

- List updates based on selected tab/filter
- Tapping an entry opens order detail context for next action

## If something goes wrong

:::warning[Cannot find transaction]
Switch tab first (`Open` vs `Closed`), then retry with search filters.
:::

## When to ask manager/admin

- Transaction appears missing after tab/search checks
- Completed-order actions are restricted by policy
