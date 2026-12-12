---
sidebar_position: 1
title: Function and Feature Map
---

This page is the full index of POS X1 Client functions and where each function is documented.

## Why This Page Exists

Use-case guides are best for training and operations. This page is best for:

- Audits
- UAT checklist planning
- “Where is this function?” lookup
- Gap analysis for upcoming releases

For one-function-per-page reading, use [Function Guides Overview](../functions/overview.md).

## Module Map

| Module | Core functions | Main references |
| --- | --- | --- |
| Initialization | Language selection, HQ login, brand/shop binding, product type, mode, activation, settings download, first sync | [First-Time Initialization](../getting-started/first-time-initialization.md) |
| Login | PIN login, optional quick language switch, roster clock in/out, sign out | [Access and Navigation](../getting-started/access-and-navigation.md), [Function: Sign In](../functions/sign-in.md) |
| Ordering | Dine-In/Takeaway navigation, table selection, takeaway order contact, item add/remove, qty adjustment, immediate modifier prompts, meal-set selection prompts | [Sales Flow](../client/sales-flow.md), [Screen Guide: Client Overview](../client/overview.md) |
| Online Orders | Server/pickup order monitoring and action handling | [Screen Guide: Online Orders](../client/online-orders.md) |
| Orders Overview | Open/closed/deposit/search transaction lookup | [Screen Guide: Orders Overview](../client/orders-overview.md) |
| Inventory | Sold-out and limited-item controls | [Screen Guide: Inventory](../client/inventory.md) |
| Order Functions | Apply/cancel discount, apply/cancel service charge, change table, order contact, order remark, split/merge txn, void txn, pay in/out, member login, Octopus settlement, paged `Select Function` dialog | [Sales Flow](../client/sales-flow.md), [Function: Order Contact](../functions/order-contact.md), [Function: Octopus Settlement](../functions/octopus-settlement.md), [Refunds and Voids](../client/refunds-and-voids.md) |
| Checkout | Amount, split by amount, deposit, split by item, payment method selection (including paged `Payment Methods` from `More`), payment remark, deposit remark | [Checkout and Payments](../client/checkout-and-payments.md), [Function: Take Payment](../functions/take-payment.md) |
| Payment Recovery | Retry logic, cancellation guardrails, escalation data | [Payment Errors and Retry](../client/payment-errors-and-retry.md), [Troubleshooting](./troubleshooting.md) |
| Completed Transaction | Void, return, reopen, modify payment, reprint receipt | [Refunds and Voids](../client/refunds-and-voids.md), [Function: Void vs Return](../functions/void-vs-return.md) |
| Devices | Printer add/edit/delete, info/status, test print, spooler queue/history/needs-attention actions, print preview, safe and duplicate-risk retry controls, failed-job alert badges, automatic retry details, HQ-managed printer setup status, advanced printer output settings, payment/input/X1 device configuration (including scanner input source selection, Linkly EFTPOS pairing, and Octopus V3 `Device ID`) | [Screen Guide: Devices](../client/devices.md), [Function: Manage Printers](../functions/manage-printers.md), [Function: Configure Payment Devices](../functions/configure-payment-devices.md), [Function: Configure Input Devices](../functions/configure-input-devices.md), [Function: Configure X1 Products](../functions/configure-x1-products.md), [Troubleshooting](./troubleshooting.md) |
| Reports | Report selection, date filters, dashboard summary cards, bar/donut chart inspection, `DETAILS` tables, print output, `Voided Order Report` audit details | [Screen Guide: Reports](../client/reports.md) |
| Settings | Language configuration, item-name mapping (`Main`/`Alt`), login quick-switch enablement, POS code, cash register code, terminal `Mode` (`Restaurant` / `Quick Order`), general order-flow toggles (`Enable Dine In Auto Open Order`, `Enable Takeaway Auto Open Order`, `Enable Default Takeaway Mode`, optional auto-assign table code), paid-table workflow (`Keep Table Active After Payment`, balance settlement, `Release Table`), `Clearing` day-end controls (`Use Starting Day Section`, unclosed-order checks, pre-new-workday processing) plus `Local Transaction Retention (Days)`, restore-from-backup action, rounding controls (`Rounding Method`, `Decimal Places`, `Round For Cash Only`), printing controls (`Mapping`, `Setting`, `Template`), `Auto Print Receipt`, order-contact print toggles, receipt `Customer Contact` font section, template font profiles including `Octopus Add Value Slip` and `Pay In/Out Slip`, label `Enable adaptive text size`, `Show AUTO REPRINT label on automatic retries`, print language override, report print quantity, `Daily Report Sections`, advanced day-end report section toggles, third-party integrations (enabled-only list), ODO channel mapping (mapped-only list) | [Screen Guide: Settings](../client/settings.md), [Troubleshooting](./troubleshooting.md) |
| Info | Version, debug mode, offline reactivation, log export/upload/remove | [Screen Guide: Info](../client/info.md), [Data Retention and Storage](./data-retention-and-storage.md) |
| More Tools | Open drawer, day-end, pay in/out, queue controller | [Screen Guide: More Tools](../client/more-tools.md), [Function: Day-end](../functions/day-end.md), [Function: Pay In / Pay Out](../functions/pay-in-pay-out.md) |

## Function Scope by Role

| Function area | Cashier | Manager |
| --- | --- | --- |
| Start shift, normal ordering, normal checkout | Yes | Yes |
| Change terminal settings (`POS Code`, system-level config) | No | Yes |
| Void/return approval-sensitive actions | Usually limited | Yes |
| Day-end execution | No | Yes |
| Incident escalation and final decision | No | Yes |

Practical boundaries: [Roles and Permissions](../getting-started/roles-and-permissions.md)
