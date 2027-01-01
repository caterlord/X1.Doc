---
sidebar_position: 1
title: Version Notes
toc_max_heading_level: 2
---

Check your [installed POS version](../client/info.md) before following a guide. [Google Play](https://play.google.com/store/apps/details?id=com.everyware.MobilePosApp) and the [App Store](https://apps.apple.com/hk/app/pos-x1/id6749440472) can offer different versions. Dates marked **guide update** tell you when the instructions changed.

## December 2026

### 2026-12-31 · X1 HQ release

[Menu Items](../hq/menu-catalog/menu-items.md) and [Batch Edit](../hq/menu-catalog/batch-edit-menu-items.md) no longer show `Dine-in orders`, `Takeaway orders` and `Delivery orders`. These options do not yet change which items the POS or online ordering offers, so they are hidden for now. Saved values are kept. The [workbook field list](../hq/menu-catalog/batch-edit-workbook-fields.md) no longer includes the three columns.

### 2026-12-18 · X1 HQ release

You can now [design a queue card for each shop](../hq/store-settings/queue-wallet.md). Preview a waiting ticket and a called ticket, choose a logo and colors, and put guest instructions and contact details in `Pass Details`.

### 2026-12-17 · X1 HQ plugin v0.9.3

[Set up X1 HQ in ChatGPT Desktop](../mcp/connect-ai-assistant.md#chatgpt-desktop) to request the four read permissions for sales, currency and item details together. If an older sign-in lets you select a shop but blocks the report, [renew access in Desktop](../mcp/troubleshooting.md#chatgpt-desktop). No terminal setup is needed.

### 2026-12-15 · Booking guide update

Use the [HQ guide](../hq/store-settings/reservations.md) to check seat counts, local times and closed days before sharing the booking link. The [X1 Floor guide](../client/reservations.md) explains how to check an existing POS bill before retrying a request. Follow the connection steps only if your shop has these options.

### 2026-12-14 · POS v1.9.3 on Google Play and in the browser sandbox

- **Ordering layout.** Buttons fit the available space automatically. To make long names easier to read, adjust the button size and space for categories, items and modifiers in [Settings](../client/settings.md). The layout is saved and backed up for that register only.
- **Android tablet setup.** [Choose the product and register mode](../getting-started/first-time-initialization.md) before activation. A new register finishes its first sync before staff sign in. If the download stops, you can resume it after reconnecting.
- **Pairing codes.** The register or pickup controller refreshes an expired QR code automatically when you [pair a display](../functions/configure-x1-products.md).
- **Also included from v1.9.2.** The customer display keeps the paid order and payment breakdown visible while the register shows change due. Find print alerts under `Settings` → `Printing`. Fixed a freeze when loading [open orders](../client/orders-overview.md) and corrected table shapes on the floor plan.

### 2026-12-13 · POS guide update

The [tablet setup guide](../getting-started/first-time-initialization.md) shows which product card to choose. Select `Master` for the main register or `Slave` for a register that connects to it. Companion displays skip this step.

### 2026-12-12 · X1 HQ plugin v0.9.2 and POS guide updates

- [Connect Gemini to X1 HQ](../mcp/connect-ai-assistant.md) with the Gemini connector address. Review the requested permissions and try a price preview that leaves the live menu unchanged.
- New localized screenshots show how to [adjust the ordering layout](../client/settings.md), [hand over a shift](../client/daily-operations.md), [check an uncertain payment](../client/payment-errors-and-retry.md) and [recover a print job](../functions/manage-printers.md). Open a screenshot to enlarge it.

### 2026-12-11 · Display and meal set guide updates

- [Name and pair a display](../functions/configure-x1-products.md) with a nearby register or pickup controller. Check the name on both devices before entering the eight-character code. Renaming a display keeps its pairing.
- In [Menu Items](../hq/menu-catalog/menu-items.md), a shop’s `Set Price` is the default for that item in meal sets. A group price takes priority. Otherwise, a blank uses the regular price and `0` makes the item free.

### 2026-12-09 · POS v1.9.1 on Google Play

- **Pickup.** Since v1.9.0, the pickup display shows larger ticket numbers. On a tablet that [controls the display](../functions/configure-x1-products.md), use the sidebar to mark orders ready or collected. If you mark the wrong ticket as collected, use `Undo` or restore it from `History`. The controller settings determine how long closed tickets stay available.
- **Pairing.** A compatible iPad display can find an Android controller under `Nearby controllers` on the same local network.

### 2026-12-01 · HQ guide update

Owners and admins can use [HQ Logs](../hq/logs.md) to see who changed a menu item in the past 90 days. Compare the old and new values. If the outcome is unresolved, check the item before repeating the change.

## November 2026

### 2026-11-29 · HQ menu and shop guide updates

- **Batch pricing.** Update shop prices for [modifiers](../hq/menu-catalog/modifiers.md) and [meal sets](../hq/menu-catalog/meal-sets.md). You have 30 days to [restore a batch](../hq/menu-catalog/batch-edit-menu-items.md). Check for newer changes first because restoring can overwrite them.
- **Excel.** [Export, edit and upload a workbook](../hq/menu-catalog/batch-edit-workbook.md). A blank cell keeps the value. Use `[CLEAR]` only in [supported fields](../hq/menu-catalog/batch-edit-workbook-fields.md). [Resolve import errors](../hq/menu-catalog/batch-edit-workbook-troubleshooting.md) before applying changes.
- **Holiday hours.** In [Special Days](../hq/store-settings/workday-schedule.md), choose the year and holiday name language. Check which dates use holiday hours. Copying sends all saved dates to the selected shops, each with its own holiday schedule.
- **Table codes.** [Preview and print table QR codes](../hq/online-ordering/general-settings.md) together or save them as a PDF. The preview counts tables skipped because they lack an active code.
- **New shops.** [Copy selected settings](../hq/organization.md) from another shop under the same brand, including storefront images, hours, receipt branding and payment availability. Set up payment provider credentials separately.

### 2026-11-28 · X1 HQ plugin v0.9.1

[Preview shop prices](../hq/menu-catalog/menu-items.md) for Foodpanda and Keeta delivery and pickup. Check the shop and channel before approving a change or clearing an override.

### 2026-11-28 · HQ floor plans

The [floor plan](../hq/store-settings/tables-and-floorplan.md) now fits all placed tables in view, including tables near the edges.

### 2026-11-21 (X1 HQ Release)

- Replacing or removing and re-adding a [receipt logo](../hq/store-settings/general-info.md) now shows the current image.
- Set Foodpanda and Keeta delivery and pickup prices per shop in `Channel Prices`. A blank delivery price uses the base price. A blank pickup price uses the platform’s delivery price when set, then the base price. [Menu Items](../hq/menu-catalog/menu-items.md)
- Configure KPay for credit cards, Apple Pay, Google Pay, Octopus App, and FPS in Online Ordering. You can select the KPay environment and turn on service provider mode. [General Settings](../hq/online-ordering/general-settings.md)

### 2026-11-21 · X1 HQ plugin v0.9.0

Where supported, [reports](../mcp/capabilities.md) run in the background. Ask the assistant for the result or the status of an unfinished report.

### 2026-11-19 (HQ Documentation Updates)

- Added illustrated steps to review POS device seats, pair a tablet, generate a new pairing code, cancel pairing, and release a device. [My Subscriptions](../hq/marketplace/my-subscriptions.md)
- Added a Lemon Tea example showing how to browse for an item, add it to a published online category, save the change, and check the customer-facing menu. [Categories and Items](../hq/online-ordering/categories-and-items.md)
- The [channel price](../hq/menu-catalog/menu-items.md) and [KPay](../hq/online-ordering/general-settings.md) guides explain the settings in the November 21 release.
- The [setup wizard guide](../hq/organization.md) explains how to copy settings and images to a new brand or shop and resume an unfinished shop setup.

### 2026-11-14 · POS v1.8.9 and v1.8.8 on the App Store

- **v1.8.9** checks the original KPay transaction after `Stop waiting`. You can finish reconciliation from a settled bill. If the result is unclear, [check the payment with a manager](../client/payment-errors-and-retry.md) before collecting again.
- **v1.8.8** flags unresolved KPay payments for review if the payment method changes. It also improves recovery after a cancellation or refund.

### 2026-11-13 · X1 HQ plugin v0.8.11–v0.8.18

When [editing several menu items](../mcp/capabilities.md), check the item codes to distinguish identical names. Review shop prices and any meal set group exceptions before approving.

### 2026-11-12 · POS v1.8.7 on the App Store

Fixed missing kitchen slips at checkout, missing choices when paging through modifiers and missed service charge exemptions when assigning a table. [Octopus V3 pairing](../functions/configure-payment-devices.md) errors are easier to identify, and [log uploads](../client/info.md) show when they finish.

### 2026-11-06 · POS v1.8.6 on the App Store and HQ guide update

- Set [automatic extra copies](../client/settings.md) separately for receipts, item checklists and takeaway printing. A `Company Copy` has its own heading and omits item details. Kitchen slips now use the same layout for dine-in and takeaway.
- POS supports FOMO Pay at configured shops using SGD. Payment recovery, table moves and print queue handling also improved.
- In HQ, [Batch Edit](../hq/menu-catalog/batch-edit-menu-items.md) lets you review prices, availability, printer assignments and shared item details across selected shops before applying them.

### 2026-11-03 · HQ online orders and payments

- [Choose a payment provider](../hq/online-ordering/general-settings.md) for each supported regional payment method. The guide covers Global Payments EFT Pay, Aigens and QFPay.
- Brand admins manage [shared Keeta credentials](../hq/online-ordering/third-party-platforms.md) separately from shop settings. Check [API Logs](../hq/logs.md) for the shop’s menu sync result before trying again.

## October 2026

### 2026-10-25 · HQ guide update

The [workspace invitation guide](../hq/organization.md) explains when to invite a member with selected business access and when to grant access across the workspace.

### 2026-10-21 · X1 HQ plugin v0.8.8–v0.8.10

If your direct connection still uses the old address, [reconnect to X1 HQ](../mcp/connect-ai-assistant.md). When adding printers, check which settings your assistant supports.

### 2026-10-20 · POS v1.8.5 on the App Store

- Review the selected shop and device on iPad before activation. Online orders now include modifiers hidden from the POS menu.
- [Printer setup](../functions/manage-printers.md) filters out unsupported Epson models and keeps jobs confirmed as unsent. Adjust a label’s horizontal and vertical position and check the border on a test print.

### 2026-10-12 · POS v1.8.4 on the App Store

Enabled shops can [pair a device with a code from X1 HQ](../hq/marketplace/my-subscriptions.md) or sign in with X1 HQ. Existing Caterlord HQ accounts can still use their usual sign-in.

### 2026-10-06 · HQ booking guide update

[Set up reservations](../hq/store-settings/reservations.md), publish the booking page and check available times as a guest before sharing the link.

### 2026-10-03 · HQ dashboard guide update

[Compare sales trends](../hq/dashboard.md) over 28 days or 12 months, or compare the same weekday across four weeks.

### 2026-10-02 · POS v1.8.3 on the App Store and assistant guide update

- Improved device registration, subscription checks, order recovery and syncing after connection problems.
- The [assistant setup guide](../mcp/connect-ai-assistant.md) lists the new X1 connection address. If an older connection fails, [reconnect the assistant](../mcp/troubleshooting.md).

## September 2026

### 2026-09-30 · X1 HQ plugin v0.8.7

Review each kitchen printer, kitchen display and label printer separately in a [device setup preview](../hq/integrations/device-settings.md).

### 2026-09-23 · HQ Insights guide update

[Compare up to four items](../hq/insights.md) over the same dates, or compare one item across up to four shops. Check sales by order hour and weekday against the previous period.

### 2026-09-22 · X1 HQ plugin v0.8.1–v0.8.6

Ask for a [sales breakdown by category or item](../mcp/capabilities.md). For bulk menu changes, review prices and modifier group links together before approving.

### 2026-09-17 · HQ service charge guide update

A brand can [skip service charges for takeaway tables](../hq/pos-settings/tax-and-surcharge.md). Check an active takeaway order after the register syncs. Completed orders keep their original charges.

### 2026-09-16 · POS v1.8.2 on the App Store

Fixed ingredient stock calculations after quantity changes and cancellations. Repeated [modifier prompts](../client/sales-flow.md) no longer trap staff in a loop. Sync handles overlapping local changes and retries more reliably.

### 2026-09-16 · HQ menus and subscriptions

Updated [item photos](../hq/menu-catalog/menu-items.md) appear on the online menu. New items take their initial item type from the category. Check the selected brand when reviewing [marketplace subscriptions](../hq/marketplace/my-subscriptions.md).

### 2026-09-10 · X1 HQ plugin v0.8.0

Ask the assistant to preview changes to [promotions](../hq/menu-catalog/promotions.md) or a shop’s [tables and floor plan](../hq/store-settings/tables-and-floorplan.md). Check the affected shops before approving.

### 2026-09-09 · POS v1.8.1 on the App Store

[Checkout](../client/checkout-and-payments.md) is more stable when order details change or reload during payment.

### 2026-09-07 · POS label printing guide update

[Match label size and gap to the paper](../client/settings.md), then test the border on a compatible 203 dpi TSPL network printer. Check wrapping before reducing the text size.

### 2026-09-06 · X1 HQ plugin v0.7.1

[Review imported items, prices and modifiers](../mcp/capabilities.md) before approving a menu import. For online ordering, [check the target shops and changes](../mcp/safe-use.md) before publishing menus and photos.

## August 2026

### 2026-08-09 (POS v1.8.0 and HQ Public Portal Alignment)

- `Reports`: documented the v1.8.0 dashboard cards, bar and donut charts, chart value inspection, and `DETAILS` tables.
- `Devices` and `Manage Printers`: aligned the printer spooler tabs with `Queue`, `History`, and `Needs attention`; documented print preview, zoom/pan, safe retry, duplicate-risk retry, `Mark as printed`, `Cancel`, and the new job details.
- `Payment Methods`: documented the 100-row `Beast Mode` limit and all-or-nothing batch validation.
- `Menu Items`: documented per-shop `Takeaway Surcharge` and the expandable `Additional Settings` controls.
- `Smart Categories`, `Online Categories`, and `Online Menus`: documented `Published`, `Public Display`, `Show unpublished`, `Visible in ODO`, and the default publication state for new shop mappings.
- `3rd Party Platforms`: documented the Foodpanda merchant-first form, searchable ID selectors, `Unavailable ID ({id})`, the item picker, saved-settings requirement, and manual `Menu synchronization`.
- `Discounts`: documented the canonical `Discount: Percent` retained-price multiplier and `Applied On Item Level` behavior.
- PAX split payments are more reliable. POS rechecks bill discounts when the order changes. [Review the total before checkout](../client/checkout-and-payments.md).

## July 2026

### 2026-07-29 · POS v1.7.21 on the App Store

Improved iPad stability when loading images, syncing and reconnecting to the network.

### 2026-07-27 · POS v1.7.20 on the App Store

POS can find compatible Epson ePOS and StarIO10 network printers on Android and iPad. [Check the print queue](../functions/manage-printers.md) after refilling paper, closing a cover or reconnecting a printer. If delivery is uncertain, check for a printed slip before retrying.

### 2026-07-19 (POS v1.7.19 and HQ Production Alignment)

- `Settings`: documented `Keep Table Active After Payment`, paid-order review and adjustment, balance settlement, and `Release Table`.
- `Reports`: documented `14. Voided Order Report`, including operator, cancellation reason, item detail, and original-total review.
- `Modifiers` and `Meal Set`: documented the new `Used by Items` tab and the relationship action for checking or changing parent-item links.
- `Promotions`: documented `Save and continue`, `Save and close`, and the remembered rule-editor save action.
- `3rd Party Platforms`: documented the restored `MeiTuan` webhook fields, including `API URL`, `Shop ID`, confidential token fields, and `Token expiry date/time`.

### 2026-07-17 · POS v1.7.18

The [voided order report](../client/reports.md) shows who cancelled the order, the reason, items and original total. Kitchen slips can still print if the receipt fails.

## June 2026

### 2026-06-29 (HQ Merchant Portal Follow-up)

Grant or revoke [X1 Floor access](../hq/store-settings/reservations.md) for a shop. In [Menu Items](../hq/menu-catalog/menu-items.md), choose which items can join meal sets. [Meal Set](../hq/menu-catalog/meal-sets.md) shows required choices and channels, blocks circular links and warns before removing a group linked to items.

### 2026-06-23 · POS v1.7.17

Shops can [keep a dine-in table active after payment](../client/settings.md) and release it when the guests leave. Shops with bookings enabled can [check reservations on POS](../client/reservations.md). This version also corrects manual percentage discounts.

### 2026-06-14 · Booking guide update

The [HQ booking guide](../hq/store-settings/reservations.md) covers guest changes, cancellation rules, booking history and reports. The [POS guide](../client/reservations.md) explains how to record arrivals, seating and no-shows.

### 2026-06-10 (HQ Merchant Portal Documentation Refresh)

- `Dashboard`: documented empty-workspace onboarding prompts, guided setup, the current metric cards, date controls, and dashboard performance sections.
- `Insights`: added the new HQ guide for cross-store findings, presets, date comparisons, chart drilldowns, and table review.
- `Reports`, `Sales Reports`, and `Operations Reports`: documented refreshed report navigation, export actions, sales trend views, payment/table/dine-in and takeaway breakdowns, attendance, and staff cost efficiency.
- `Smart Categories`, `Organization`, and `HQ Overview`: aligned smart category management, workspace/member guidance, onboarding sequence, and sidebar structure with the deployed merchant HQ.
- Added or replaced HQ screenshots for empty-workspace onboarding, guided workspace setup, `Insights`, `Smart Categories`, `Sales Reports`, and `Operations Reports`.

## May 2026

### 2026-05-27 · POS v1.7.16 and HQ guide updates {/* #2026-05-27-v1716-pos-re-spin-hq-fixes-and-hq-agent-review */}

- `Settings` and `Function and Feature Map`: documented that template font profiles now include `Octopus Add Value Slip` and `Pay In/Out Slip`, so those slips can follow saved font-size settings.
- `Connect an AI Assistant`: aligned the ChatGPT setup example with the `X1 HQ Agent` app name used by the HQ Agent submission metadata.
- Initial sync is faster. Checkout, voids and table changes are more stable. Printers recover more reliably after a timeout.

### 2026-05-21 (v1.7.16 POS and HQ Alignment)

- `Sales Flow`: documented the current modifier and meal-set prompt behavior after adding an item.
- `Menu Items`: documented `Auto-show modifier groups on POS`, `Item Relationships`, and the `Manage Relationships` check for modifier groups and meal-set groups.
- `Modifiers` and `Meal Set`: documented `Show recently removed`, the 24-hour restore window, restore-only removed rows, and duplicate-name restore blocking.
- `Categories`, `Smart Categories`, `Menu Items`, `POS Menus`, `Payment Methods`, `Tax & Surcharge`, and `Tables & Sections`: documented recently removed restore flows, 24-hour visibility, restore-only removed rows, and backend validation before restore.
- `Manage Printers`, `Settings`, `Troubleshooting`, and `Function and Feature Map`: documented printer spooler retry details, automatic retry states, and `Show AUTO REPRINT label on automatic retries`.
- `Info Settings`: documented receipt logo printout type coverage for `ODO Slip`.

### 2026-05-19 · POS v1.7.15

Opening an order starts at the top of the item list. Switching orders or resizing the panel no longer leaves a blank or clipped list.

### 2026-05-17 · New booking guides

Use the [HQ booking board](../hq/store-settings/reservations.md) to manage reservations and the [POS list](../client/reservations.md) to check the day’s bookings at the front desk.

### 2026-05-11 · POS v1.7.14 and HQ logs

Automatic retries pause while a printer is offline. [Check retry details](../functions/manage-printers.md) before printing again. A new HQ guide shows how to [find logs uploaded from a register](../hq/logs.md).

### 2026-05-09 (v1.7.13 POS Rebuild)

- `Configure Input Devices`: documented barcode/QR scanner input source selection, including `Camera`, `USB / Bluetooth`, `Test USB/Bluetooth scanner`, and `Enable camera fallback`.
- `Devices` and `Function and Feature Map`: added scanner input source selection to the `Input Devices` scope.

### 2026-05-06 (v1.7.13 POS Alignment)

- `Devices`: documented device alert badges, failed print-job counts, `Setup required`, HQ-managed printer `HQ` badges, and `Not configured` printer rows.
- `Manage Printers`: added the HQ-managed printer setup flow and clarified that failed spooler jobs drive the printer alert badge until the error queue is cleared.
- `My Subscriptions` and `First-Time Initialization`: clarified that POS device names are now recorded during activation/validation, and that deleting a POS shop profile releases the related X1 POS subscription seat before removing local setup.
- `Function and Feature Map`: added device alert badges and HQ-managed printer setup status to the `Devices` scope.

### 2026-05-04 (HQ X1 POS subscription seats)

- `My Subscriptions`: documented the `X1 Product` tab, X1 POS seat counts, occupied and available seat states, masked device ID fallback, and the `Release device` action for replaced tablets.
- `My Subscriptions`: clarified that releasing a POS device seat does not cancel the subscription; it clears the old device so a replacement tablet can register.
- `My Subscriptions`: kept marketplace subscription review and unsubscribe guidance on the `Marketplace` tab.

### 2026-05-01 (v1.7.12 POS Alignment)

- `Manage Printers` and `Devices`: documented advanced printer output settings in the printer edit dialog, including `Print Scale (%)`, line-feed controls, and dot-matrix density/color options.
- `Settings`: clarified that `Auto Print Receipt` controls receipt printing only. A payment method configured to open the drawer still opens the drawer after checkout when receipt auto-print is off.
- `Function and Feature Map`: updated the `Devices` scope for advanced printer output settings.

## April 2026

### 2026-04-29 (v1.7.11 POS Alignment)

- `Settings`: documented `Printing` -> `Template` -> `Label` -> `Enable adaptive text size` for long label item/modifier names.
- `Configure Payment Devices` and `Devices`: documented the Octopus V3 reader `Device ID` field and save requirement.
- New function guide: `Octopus Settlement` from the order function menu.
- `Sales Flow` and `Function and Feature Map`: added `Octopus Settlement` to the documented order functions.

### 2026-04-25 (HQ POS user bulk creation and workspace access)

- `POS Users`: documented `Beast Mode` for creating several POS users from one `New POS User` modal, including per-row fields and shared `User Groups`, `Shop`, login-method, and status settings.
- `Workspace Administration`: documented the `Workspace admin` access state and clarified that workspace admins already have access across the active workspace without direct company, brand, or shop assignments.

### 2026-04-23 · POS v1.7.10

Staff group permissions now apply to more actions, including discounts, voids and table changes. [Check when to ask a manager](../getting-started/roles-and-permissions.md). KPay errors give more detail about declined payments.

### 2026-04-23 (HQ branding and menu-item workflow alignment)

- `Workspace Administration` and `Brand, Shop, and Channel Scope`: documented that brand records can carry receipt branding details such as the printed receipt logo.
- `Menu Items`: documented the drawer header record context, the tab-preserving `Skip to Next` / `Update & Next` workflow, and the refined shop-settings wording for per-shop enablement.

### 2026-04-22 · New AI assistant guides

[Connect an assistant](../mcp/connect-ai-assistant.md), [compare sales or import a menu](../mcp/capabilities.md) and [check proposed changes](../mcp/safe-use.md) before approval.

### 2026-04-19 (HQ/POS Permissions Alignment)

Review [group permissions](../hq/pos-settings/pos-users.md) and [staff approval prompts](../getting-started/roles-and-permissions.md), including when a second person must authorize an action. You can also [create a button style](../hq/menu-catalog/button-styles.md) while editing an item or category.

### 2026-04-18 (HQ Beast Mode Bulk Creation)

- `Categories`: documented `Category Code`, category `Shop Settings`, and `Beast Mode` for creating multiple categories with shared settings.
- `Smart Categories`: documented `Beast Mode` for creating multiple smart categories with shared settings.
- `Payment Methods`: documented `Beast Mode` for creating multiple payment methods by `Code` and `Name`.
- `Departments`: documented `Beast Mode` for `Departments`, `Sub-Departments`, and `Revenue Centers` using `Code`, `Name`, and `Description`.
- `Reasons`: documented `Beast Mode` for creating multiple reasons by `Reason Code` and `Description`.
- `Device Settings`: documented `Beast Mode` for creating multiple printer/KDS records by `Printer Name`.
- `Online Categories`: documented `Beast Mode` for creating multiple online categories by `Name` and `Name Alt`.
- `Menu Items`: documented the copy action, deep-copy behavior, `Beast Mode` multi-copy rows, shared destination category/department, and duplicate `Item Code` validation.
- Copy [modifier groups](../hq/menu-catalog/modifiers.md) with their linked items and shop prices.
- Copy [meal sets](../hq/menu-catalog/meal-sets.md) with their linked items and shop prices.
- A lightning icon shows when `Beast Mode` is on in the copy window.

### 2026-04-17 (HQ Navigation and Billing Alignment)

- `Marketplace & Billing`: renamed the HQ docs section to match the portal sidebar grouping.
- `My Subscriptions`: updated the access path to the top-level `My Subscriptions` sidebar item.
- `Billing`: updated the access path to the top-level `Billing` sidebar item and clarified custom offline contract billing.
- `Billing`: replaced promotional/free-plan wording with `Custom Contract` and `Offline Contract` guidance.
- `Promotions` and `Discounts`: updated the documented access path from `Menu Management` to `POS Settings`.

### 2026-04-14 · POS v1.7.9 · Transaction history {/* #2026-04-14-v179-alignment */}

Managers can set `Local Transaction Retention (Days)` in [Settings](../client/settings.md). After [day-end](../client/end-of-day.md), POS can remove older closed workdays from this device. Open orders are unaffected. See [Data Retention and Storage](../reference/data-retention-and-storage.md). Disabled modifier groups no longer appear when ordering.

### 2026-04-13 · POS v1.7.8

Kitchen slips use the selected print name. The online ordering link follows the shop setting. Fixed a KPay payment issue and clarified the KPay details on invoices.

### 2026-04-12 (HQ Marketplace and Channel Settings Review)

- `Online Ordering`: rewrote `General Settings` to match the current store list and `Shop Settings` workflow.
- `Online Ordering`: added a new `3rd Party Platforms` page for store-level platform subscription and setup.
- `Online Ordering`: rewrote `Channel Settings` to match the new `By Category`, `By Shop`, and `By Channel` matrix views.
- `Online Ordering`: rewrote `Categories and Items`, `Call to Action`, `Menus and Combinations`, and `UI Translations` into the current HQ task/reference format.
- `Marketplace`: updated `Marketplace` and `My Subscriptions` guidance for platform subscriptions and downstream setup impact.
- Added HQ screenshots for the new `Channel Settings` matrix view and the `3rd Party Platforms` shop page.

### 2026-04-10 · HQ guides and language options

The [HQ manual](../hq/overview.md) now covers setup and store operations. Read the manual in English or choose Chinese for Hong Kong, Taiwan, mainland China or Singapore.

### 2026-04-02 · POS v1.7.7 · Receipts and day-end {/* #2026-04-02-v177-alignment */}

- `Settings`: documented `Printing` -> `Setting` -> `Auto Print Receipt`.
- `Settings`: documented `Report` -> `Daily Report Sections`, `Show advanced sections`, and the related day-end report content controls.
- `Day-end` (`client` and `functions`): clarified that printed day-end content follows the `Report` settings.
- `Function and Feature Map`: updated `Settings` scope for receipt auto-print and configurable day-end report sections.
- Use `±` to switch between positive and negative amounts when entering a manual price.

## March 2026

### 2026-03-25 · POS terminal mode guide update {/* #2026-03-25-issue-82-settings-mode-guidance */}

- `Settings`: added operational guidance for switching between `Restaurant` and `Quick Order` terminal modes, including the related `General` settings that control table-first vs direct-order flow.
- `Function and Feature Map`: updated `Settings` scope to include terminal mode and quick-order related general toggles.

### 2026-03-24 · POS v1.7.6 · Takeaway contacts {/* #2026-03-24-v176-alignment */}

- `Sales Flow`: added takeaway `Order Contact` availability in the function menu and clarified that saved contact details appear under the takeaway order header.
- New function guide: `Order Contact` for saving customer `Name` and `Phone` on takeaway orders.
- `Settings`: documented `Printing` -> `Setting` toggles for `Show Order Contact On Receipt` and `Show Order Contact On Kitchen Output`, plus the `Customer Contact` row in receipt template font settings.
- `Function and Feature Map`: updated ordering and settings scope for takeaway contact capture and printing controls.

### 2026-03-15 · POS v1.7.5 · Dialog layout {/* #2026-03-15-v175-review */}

Fixed spacing and title alignment in pop-up dialogs. The steps for selecting a function remain the same.

### 2026-03-13 · POS v1.7.4 · Order and payment remarks {/* #2026-03-13-v174-alignment */}

- `Sales Flow`: documented paged `Select Function` behavior, added `Order Remark`, and clarified where the saved order remark appears for editing.
- `Checkout and Payments`: documented paged `Payment Methods` selection from `More` and current `Payment Remark` / `Deposit Remark` entry points.
- Function-menu guides (`Apply Discount`, `Apply Service Charge`, `Member Login`, `Split or Merge Transaction`, `To Dine-In or To Takeaway`, `Void vs Return`, `Refunds and Voids`): updated entry steps to match the paged `Select Function` dialog.
- `Change Table`: documented the selector dialog toggle between `Table List` and `Floor Plan`, plus `Show Split` / `Hide Split` behavior.
- `Function and Feature Map`: updated ordering and checkout scope for selector pagination and remark flows.

### 2026-03-10 · POS v1.7.3 · Settings and backups {/* #2026-03-10-v173-alignment */}

- `Settings`: expanded to cover current section layout (`General`, `Operation`, `System`, `Printing`, `Third Party Platform`, `ODO`, `Report`), restore-from-backup flow, print language override in `Printing` -> `Template`, and mapped/enabled filtering behavior.
- `Function and Feature Map`: updated `Settings` scope to include restore action, print language override, enabled-only integrations list, and mapped-only ODO channel mapping list.

### 2026-03-06 · POS v1.7.2 · Cash rounding {/* #2026-03-06-v172-alignment */}

- `Settings`: added `System` -> `Number` guidance for `Rounding Method`, `Decimal Places`, and `Round For Cash Only`.
- `Checkout and Payments`: clarified cash-only rounding behavior and expected real-time refresh of `Rounding` totals during checkout changes.
- `Payment Errors and Retry`: clarified expected table unlock behavior when leaving checkout through back/navigation and added cash-only rounding rule context.

### 2026-03-05 · POS v1.7.1 · Language options {/* #2026-03-05-v171-alignment */}

- `Settings`: documented redesigned language configuration layout and task flows.
- `Access and Navigation` + `Sign In`: added login quick language switch guidance.
- `Sales Flow`: clarified item names follow selected language and item mapping (`Main` / `Alt`).
- `Function and Feature Map` + `Terminology`: added language/item-mapping/quick-switch references.

### 2026-03-05 · POS v1.7.0 · Linkly and split payments {/* #2026-03-05-v170-alignment */}

- `Configure Payment Devices`: added `Linkly EFTPOS Terminal` setup flow (pairing and save checklist).
- `Devices`: clarified `Payments` tab includes Linkly EFTPOS terminal setup.
- `Checkout and Payments`: clarified `Split By Item` can proceed even with unsent lines.
- `Payment Errors and Retry`: added EFTPOS terminal handling note (wait for terminal/POS result before retrying).
- `Info`: clarified log export includes Octopus logs when available.

## February 2026

### 2026-02-27 · Data retention guide {/* #2026-02-27-data-retention-guide-added */}

- New reference page: `Data Retention and Storage` with end-user guidance on local logs, media cache, local database persistence, and support uploads.
- `Info`, `Troubleshooting`, and `Function and Feature Map` now link to the retention guide for faster policy lookup.

### 2026-02-27 · POS v1.6.6 · Table views and logs {/* #2026-02-27-v166-alignment */}

- `Sales Flow`: added `Floor Plan`/`Table List` toggle behavior on table screen.
- `Info`: updated log workflow to match current app actions: `Export`, `Upload`, and `Remove` selected log files.
- `Info`: clarified support path expectations for local export vs cloud upload.

### 2026-02-22 · POS v1.6.5 · Setup and day-end {/* #2026-02-22-v165-alignment */}

- `First-Time Initialization`: clarified that selected language applies immediately during setup and setup text is localized.
- `Day-end` (`client` and `functions`): clarified selected-date processing behavior and duplicate day-end blocking for already-closed dates.
- `Troubleshooting`: added guidance for `Day-end has already been processed for the selected day`.

### 2026-02-21 · POS v1.6.4

Fixed the item display during rapid order changes, tap feedback on floor plan tables and the inventory list refresh after bulk changes.

### 2026-02-21 (English Draft Refresh)

- New getting-started guide: `Quick Start (15 mins)`
- New SOP page: `Daily Operations`
- New full function index: `Function and Feature Map`
- New version tracking page
- Initialization flow updated to 7 steps with language selection
- Post-initialization order-data sync flow
- Troubleshooting rewritten into decision-style guidance
- Refund/void and day-end pages now include `Do / Don't` guardrails
- Role/permission guidance rewritten as practical cashier vs manager boundaries
- Screenshot mapping aligned with latest provided captures
