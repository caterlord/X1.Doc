---
title: More Tools
---

import PosScreen from '@site/src/components/PosScreen';

:::info[Who this is for]
Managers and authorized staff performing operational controls.
:::

## Before you start

- You are signed in with required role rights
- Store policy allows manager-tool actions on this terminal
- Your POS user group includes the tool permission, or a manager is available to authorize it

## What this screen is for

`More Tools` is the manager operations hub.

:::note[Scope boundary]
`More Tools` is for manager operational controls (`Day-end`, `Pay In / Pay Out`, drawer/queue tools).
For hardware/device setup and printer troubleshooting, use `Devices`.
:::

## Available tools

- `Open Drawer`
- `Day-end`
- `Pay In / Pay Out`
- `Reservations` (if native booking is enabled)
- `Reset Table Counters` (quick-order mode only)
- `Pickup Controller` (if enabled)
- `Queue Controller` (if enabled)

<PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="Choose the tool for your task. The cards available depend on the register setup." />

## Steps

1. Tap `More Tools`.
2. Select the required tool card.
3. Complete the confirmation flow for that tool.
4. If POS asks for `Input authorizing staff code`, ask an authorized manager or staff member to enter their own code.

<PosScreen file="getting-started/gs-11-second-approval.png" width={640} height={780} caption="When asked for a second approval, let the authorizing staff member enter their own code." />

## If something goes wrong

:::warning[Card is missing]
Some tools are role/platform/configuration dependent.
:::

:::warning[`Permission denied`]
Your POS user group does not allow that action. Ask a manager/admin to review your group in HQ `POS Users`.
:::

## When to ask manager/admin

- Tool access is blocked by permissions
- Quick-order/pickup/queue controls do not match store setup

## Related guides

- [End of Day](./end-of-day)
- [Reservations](./reservations)
- [Function: Pay In / Pay Out](../functions/pay-in-pay-out)
- [Function: Day-end](../functions/day-end)
