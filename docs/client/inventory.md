---
title: Inventory
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Managers and authorized staff controlling sold-out and limited-item availability.
:::

## Before you start

- You are signed in
- You can access `Inventory` from left menu
- Store policy allows inventory overrides at POS

## What this screen is for

Use `Inventory` to manage temporary availability during service.

## Main views

<Tabs>
  <TabItem value="sold-out" label="Sold Out">
Manage items that are fully unavailable.

<PosScreen file="client/cl-30-inventory-sold-out-tab.png" width={460} height={410} caption="Review the sold-out list before restoring availability." />

  </TabItem>
  <TabItem value="limited-item" label="Limited Item">
Manage items with quota/remain controls.

<PosScreen file="client/cl-31-inventory-limited-item-tab.png" width={460} height={410} caption="The first item has a quota of 10 and 6 remaining." />

  </TabItem>
</Tabs>

## Steps

Open `Inventory`. Check the item code and current status before selecting an item. Use the category or the magnifying glass to find it by code or name.

### The kitchen has run out

1. Choose `Sold Out`. If the item is already on the sold-out list, leave it there.
2. Select the available item once. Confirm it appears on the list. Selecting the same item again reverses the change.
3. When stock returns, confirm availability with the kitchen, then select the sold-out item to restore it. Check it leaves the list. For a limited item, also check the remaining quantity.

### Six portions are left from a batch of ten

1. Choose `Limited Item` and select the item. For an existing entry, use `Edit`.
2. Enter 10 for `Quota` and 6 for `Remain`. Check both columns against the kitchen count.
3. Use `Reset` only when the full batch is available again. It restores the remaining quantity to 10. If two more portions arrive, use `Edit` to enter 8 remaining.

Keep `Cancel All` and `Reset All` for changes to the whole list. Ask a manager before using either.

## What you should see

- Item list columns such as `Name`, `Quota`, and `Remain`
- `Cancel All` / `Reset All` when bulk operation is available

## If something goes wrong

:::warning[Item status looks unchanged]
Refresh the list and verify you changed the correct item/category.
:::

## When to ask manager/admin

- Item availability conflicts with kitchen/stock records
- Bulk reset/cancel impacts many active orders
