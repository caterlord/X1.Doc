---
title: Online Orders
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Staff handling marketplace/online channels and pickup order states.
:::

## Before you start

- You are signed in
- Online channel integration is enabled for your store
- Your POS user group allows `Online order operations` or `ODO pickup orders` for the action you need

## What this screen is for

`Online Orders` helps you monitor online order status and process pickup workflow actions.

## Main views

<Tabs>
  <TabItem value="server" label="Server">
Shows server connection and order processing counters/status (`Pending`, `Processing`, `Completed`, `Error`, `Info`).

<PosScreen file="client/cl-28-online-orders-server-tab.png" width={1350} height={735} caption="Check the status and time of the latest incoming order." />

  </TabItem>
  <TabItem value="pickup" label="Pickup">
Shows pickup orders and action buttons such as `View`, `Reject`, `Accept`, `Prepare`, `Pick up`, and `Create`.

<PosScreen file="client/cl-29-online-orders-pickup-actions.png" width={1350} height={735} caption="Match the order number to the action buttons on the same row." />

  </TabItem>
</Tabs>

## Steps

1. Tap `Online Orders` in the left menu.
2. Choose `Server` or `Pickup`.
3. Review current order statuses.
4. Open target order and apply required action (`Accept`, `Prepare`, `Pick up`, etc.).
5. Confirm list status updates after action.

`Accept`, `Reject`, `Prepare`, and `Pick up` use `Online order operations` permission. `Create` uses `ODO pickup orders` permission.

## What you should see

- `Server` and `Pickup` tabs at top
- Status and list refresh behavior based on current tab

## If something goes wrong

:::warning[Status does not update]
Refresh once, verify internet, then retry the action.
:::

:::warning[`Permission denied`]
Ask a manager/admin to check your POS user group in HQ `POS Users`. Do not process the online order from another staff account unless store policy allows it.
:::

## When to ask manager/admin

- Orders are stuck in one status after retry
- Channel/pickup actions are missing for expected orders
- POS shows `Permission denied` for an online order action
- Store policy decision is needed for reject/cancel handling
