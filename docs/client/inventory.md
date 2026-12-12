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

1. Tap `Inventory`.
2. Select `Sold Out` or `Limited Item`.
3. Find target item using category/search.
4. Apply required action (`Cancel`, `Edit`, `Reset` or bulk actions).
5. Confirm item status updates in the list.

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
