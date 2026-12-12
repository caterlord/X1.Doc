---
sidebar_position: 8
title: Apply Service Charge
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Cashiers who need to add or remove service charge before checkout.
:::

## Before you start

- You are signed in and on `Ordering`.
- You have opened the correct order.
- Service charge rules for your store are confirmed.

## Steps

<PosScreen file="client/cl-58-adjustments-menu.png" width={1000} height={590} caption="Open the three-dot menu. The third and fourth buttons apply or cancel a service charge." />

<Tabs>
  <TabItem value="apply-service-charge" label="Apply Service Charge">
1. Open the target order in `Ordering`.
2. Tap the function button.
3. In `Select Function`, tap `Apply Service Charge`.
4. If `Apply Service Charge` is on another page, tap `Previous` or `Next`.
5. Select the service charge option.
6. Confirm the service charge.

<PosScreen file="client/cl-10-apply-service-charge-dialog.png" width={690} height={535} caption="Check the rate before selecting a service charge. Your shop sets the available rates." />

  </TabItem>
  <TabItem value="cancel-service-charge" label="Cancel Service Charge">
1. Open the target order in `Ordering`.
2. Tap the function button.
3. In `Select Function`, tap `Cancel Service Charge`.
4. If `Cancel Service Charge` is on another page, tap `Previous` or `Next`.
5. Check that the service charge is gone and the total has changed.
  </TabItem>
</Tabs>

## What you should see

- After `Apply Service Charge`, the order shows a service charge line and a higher total.
- After `Cancel Service Charge`, the service charge line is removed and the total returns.

## If something goes wrong

- `Apply Service Charge` or `Cancel Service Charge` is missing: check user role permissions for this account.
- The service charge list is empty: check store setup and reopen the order.
- The total does not update after confirm: close and reopen the order, then check again.

## When to ask manager/admin

- `Manager only`: a manager authorization prompt appears and you cannot continue.
- Service charge options do not match store policy.
- Service charge is applied but checkout validation still blocks payment.
