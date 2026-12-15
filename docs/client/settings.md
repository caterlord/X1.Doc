---
title: Settings
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Managers/admin-level users maintaining terminal configuration.
:::

## Before you start

- You are signed in with settings access rights
- You understand store policy for configuration changes
- Your POS user group includes `POS settings admin`

## What this screen is for

Use `Settings` to maintain terminal behavior, service mode, language/POS code, day-end clearing controls, printing, integrations, and operation rules.

## Adjust the ordering layout

Use this on a staff terminal to make long item names easier to read or fit more items on each page. The layout applies only to the current terminal and POS code. It does not change the menu or other registers.

1. Open `Settings` → `General`.
2. Tap `Customize` beside `Ordering layout`.

<PosScreen file="client/cl-56-ordering-layout.png" width={1440} height={780} caption="The status beside Customize shows Automatic when the terminal fits buttons to the available space." />

3. Select `Categories`, `Items` or `Modifiers`. The blue outline marks the section you are adjusting. The preview cannot add items to an order.
4. Move `Button width` toward `Wide` for longer names or `Narrow` for more columns.
5. Move `Button height` toward `Short` for more rows or `Tall` for larger buttons.
6. Drag a blue divider to give one section more space. For example, drag the lower divider up to make room for more modifiers.

<PosScreen file="client/cl-57-ordering-layout-editor.png" width={1440} height={780} caption="Each slider step changes the grid by one column or row. Here the Items section fits six buttons across and four rows." />

7. Check the POS code on the save button.
8. Tap the button for this terminal, for example `Save for POS01`. The status changes to `Customized`. X1 backs up the previous terminal settings and saves the layout to the cloud. Other unsaved edits stay pending.
9. Open `Ordering` and check that staff can read and tap the buttons comfortably.

Use `Undo` to reverse one adjustment or `Cancel` to keep the saved layout. To restore automatic sizing, tap `Reset to auto` and save for this terminal. If you cannot open `Settings`, ask a manager with settings access.

## Language configuration

Use the language section in `General` to manage:

- Default UI language for this terminal
- Item name display source per language (`Main` or `Alt`)
- Login-screen quick-switch availability per language

:::tip[How to read `Main` / `Alt`]
`Main` and `Alt` are two item-name sources from your menu setup.  
If one source is blank for an item, POS falls back to the other available name.
:::

<PosScreen file="client/cl-40-settings-language-configuration-grid.png" width={1240} height={460} caption="Use the language rows to choose item names and languages available at sign-in." />

## Main sections

<Tabs>
  <TabItem value="general" label="General">
Includes language configuration (`Item Mapping`, `Login Quick Switch`), plus `POS Code` and `Cash Register Code`.
  </TabItem>
  <TabItem value="operation" label="Operation">
Includes `Terminal` mode plus order/payment behavior toggles, table controls, service workflow settings, and `Local Transaction Retention (Days)` under `Clearing`.
  </TabItem>
  <TabItem value="system" label="System">
Includes `Number` controls such as `Rounding Method`, `Decimal Places`, and `Round For Cash Only`.
  </TabItem>
  <TabItem value="printing" label="Printing">
Use `Mapping`, `Setting` and `Template` to control printer routing and output. If `Print Alerts` appears under `Setting`, `Receive print alerts on this POS` lets this register show print problems from other registers.
  </TabItem>
  <TabItem value="platforms" label="Third Party Platform + ODO">
Includes enabled third-party integrations and ODO controls such as `Channel Mapping`.
  </TabItem>
  <TabItem value="report" label="Report">
Includes report-related output settings such as `Print Qty` and `Daily Report Sections`.
  </TabItem>
</Tabs>

## Common language tasks

<Tabs>
  <TabItem value="set-ui-language" label="Set default UI language">
1. Tap `Settings` -> `General`.
2. In language configuration, select the language row you want as default.
3. Confirm UI text updates to the selected language.
4. Tap `Save`.
  </TabItem>
  <TabItem value="item-mapping" label="Set item name mapping">
1. Tap `Settings` -> `General`.
2. In the target language row, set `Item Mapping` to `Main` or `Alt`.
3. Tap `Save`.
4. Open `Ordering` and confirm item names display as expected.
  </TabItem>
  <TabItem value="quick-switch" label="Configure login quick switch">
1. Tap `Settings` -> `General`.
2. Turn `Login Quick Switch` on for the languages staff can switch on login screen.
3. Tap `Save`.
4. Return to login screen and confirm the language quick-switch button appears.
  </TabItem>
</Tabs>

## Switch terminal mode

<PosScreen file="client/cl-46-settings-operation-terminal-mode.png" width={1240} height={565} caption="Check the terminal mode and whether paid tables stay active." />

<Tabs>
  <TabItem value="restaurant" label="Restaurant">
1. Tap `Settings` -> `Operation`.
2. In `Terminal`, set `Mode` to `Restaurant`.
3. Tap `Settings` -> `General`.
4. Turn `Enable Dine In Auto Open Order` off.
5. Turn `Enable Takeaway Auto Open Order` off.
6. Turn `Enable Floor Plan Mode` on if your store uses floor-plan table view.
7. Tap `Save`.
8. Return to `Ordering` and confirm staff must choose a table or takeaway order before adding items.
  </TabItem>
  <TabItem value="quick-order" label="Quick Order">
1. Tap `Settings` -> `Operation`.
2. In `Terminal`, set `Mode` to `Quick Order`.
3. Tap `Settings` -> `General`.
4. Turn `Enable Dine In Auto Open Order` on.
5. Turn `Enable Takeaway Auto Open Order` on.
6. Turn `Enable Default Takeaway Mode` on if takeaway should open first. Leave it off if dine-in should open first.
7. Turn `Enable Dine In Auto Assign Table Code` and `Enable Takeaway Auto Assign Table Code` on if you want POS to rotate counters automatically for new quick orders.
8. Tap `Save`.
9. Return to `Ordering` and confirm POS opens a new order directly instead of asking staff to pick a table first.

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="Check the POS code and the separate dine-in and takeaway settings." />

  </TabItem>
</Tabs>

:::note[Related settings]
`Enable Dine In Auto Assign Table Code` and `Enable Takeaway Auto Assign Table Code` only appear after the matching auto-open setting is turned on.
:::

:::tip[Quick-order tools]
`Reset Table Counters` in `More Tools` is used with Quick Order mode when your store uses the rotating quick-order counters.
:::

## Keep a paid dine-in table active

Use this option when customers pay before they finish using the table.

1. Tap `Settings` -> `Operation`.
2. Find the `Table` section.
3. Turn `Keep Table Active After Payment` on.
4. Tap `Save`.
5. Complete a fully paid dine-in order and confirm the table remains occupied.
6. Open the paid order to review it. Confirm the warning before you make any further changes.
7. Settle any new outstanding balance after an adjustment.
8. Tap `Release Table` when the customer leaves.

`Release Table` is available only after the order balance is fully settled. Turn this setting off if the table should become available immediately after full payment.

<PosScreen file="client/cl-54-settings-keep-table-active-after-payment.png" width={1120} height={655} caption="When the guests leave, use Release Table below the total." />

## Common rounding tasks

1. Tap `Settings` -> `System`.
2. In `Number`, select `Rounding Method` (`None`, `Round Up`, `Round Down`, or `Round to Nearest 5 cents`).
3. Set `Decimal Places` when that field is shown.
4. Turn `Round For Cash Only` on when rounding should apply only to cash payments.
5. Tap `Save`.
6. Open `Checkout` and confirm totals behave as expected for cash and non-cash methods.

If `Rounding Method` is `Round to Nearest 5 cents`, `Decimal Places` is hidden.

## Restore settings from backup

Restoring a backup replaces all terminal settings, including the ordering layout. Backups without a layout use `Automatic`. On a replacement terminal, use the same account, shop and POS code to load the latest saved layout.

1. Tap `Settings`.
2. Tap `Restore` in the bottom action bar.
3. Select the backup entry you want to apply.
4. Confirm restore completes.
5. Review key settings and tap `Save`.

Restore now covers more configuration areas in current builds, so verify critical items after restore:

- Printer routing and print settings
- Customer display and terminal behavior settings
- Integration-related settings

## Common print language override task

1. Tap `Settings` -> `Printing`.
2. Open `Template`.
3. Select the target print template.
4. Set `Language` to the required print language (or keep `Follow System`).
5. Tap `Save`.
6. Print a test receipt/slip and confirm output language.

## Common print template font task

1. Tap `Settings` -> `Printing`.
2. Open `Template`.
3. Select the target print template.
4. Adjust the font size rows for that template.
5. Use `Preview` to confirm the output is readable.
6. Tap `Save`.
7. Print a test receipt/slip and confirm the printed output follows the saved font settings.

Current template font profiles include `Receipt / Checklist / Invoice`, `Kitchen Slip`, `Label`, `Pickup Slip`, `Department Slip`, `Item Order Slip`, `ODO QR Code Slip`, `Octopus Add Value Slip`, and `Pay In/Out Slip`.

<PosScreen file="client/cl-53-settings-template-font-profiles.png" width={1240} height={950} caption="Select the slip first, then check the font sizes against the live preview." />

## Set label paper size and text wrapping

Manager only. Have the label stock dimensions and the printer's network address ready.

1. Open `Settings` -> `Printing` -> `Template`.
2. Set `Template` to `Label`.
3. Set `Paper width (mm)` and `Paper height (mm)` to match the stock. New configurations default to 40 × 30 mm; existing saved widths are retained.
4. Set `Label gap (mm)` to the space between labels. The default is 3 mm; use 0 for continuous stock.

   <PosScreen file="client/cl-51-settings-template-label-adaptive-text-size.png" width={1240} height={950} caption="Compare the 40 × 30 mm label and 3 mm gap with your stock. Check text wrapping in the preview." />

5. Tap `Save`.
6. Open `Devices` and edit the network label printer.
7. Select `TSPL label (203 dpi)` for a TSC DA210 or a compatible 203 dpi TSPL/TSPL2 printer. Confirm its IP address and port, then save.

   <PosScreen file="functions/fn-printer-label-offset-settings.png" width={940} height={760} caption="Check the TSPL driver and adjust the horizontal or vertical offset if needed." />

8. Use `Test Print` to print one bordered label. Check that the border fits and the next label starts at the gap.

Text wraps automatically at the paper edge. Every item keeps the same page size. If text is too tall, turn on `Enable adaptive text size` in the same template and save. This reduces the font only after wrapping. If content still clips, use a larger label or reduce the body font size.

This driver uses a raw network print connection, including compatible network print servers. It does not support 300 dpi printers or direct USB/Bluetooth connections. If labels skip or drift, confirm the paper dimensions and gap, then ask your manager to calibrate the printer's gap sensor. Preview alone cannot confirm physical alignment.

<PosScreen file="client/cl-label-paper-size-and-tspl.png" width={320} height={240} caption="Compare your test print with this sample. All four edges of the border should fit on one label." />

## Common automatic reprint label task

1. Tap `Settings` -> `Printing`.
2. Open `Template`.
3. Select the print template that needs recovery labels, such as `Kitchen Slip`, `Department Slip`, or `Item Order Slip`.
4. Turn `Show AUTO REPRINT label on automatic retries` on when kitchen or counter staff need to identify output that was printed again by the automatic spooler retry.
5. Leave it off for customer-facing output where your store does not want the recovery label printed.
6. Tap `Save`.
7. If you are testing a printer recovery case, confirm automatic retry output shows the expected `AUTO REPRINT` label.

## Common receipt auto print task

1. Tap `Settings` -> `Printing`.
2. Open `Setting`.
3. In `Receipt`, turn `Auto Print Receipt` on if receipts should print automatically after successful checkout. Turn it off if staff should decide manually when to print.
4. Tap `Save`.
5. Complete a normal checkout and confirm receipt printing matches your store policy.

`Auto Print Receipt` controls receipt printing only. If the payment method is configured to open the cash drawer, the drawer still opens after checkout when `Auto Print Receipt` is off.

<PosScreen file="client/cl-48-settings-print-auto-print-receipt.png" width={1240} height={950} caption="Check automatic receipt printing and whether receipts include order contact details." />

## Print an extra itemized receipt

Use this when the customer needs one receipt and the restaurant needs an identical copy with all item details.

1. Open `Settings` -> `Printing` -> `Setting`.
2. In `Receipt`, turn `Auto Print Receipt` on.
3. Set `Extra Copies` to `1` for two receipts in total.
4. Tap `Save`.
5. Complete a normal checkout and confirm that two identical itemized receipts print.

Each section has its own `Extra Copies` setting. The default is `0` (one original); `1` prints two copies, and `2` prints three. You can add up to `9` extra copies. Configure `Item Checklist` and `Takeaway Printer` separately if those outputs also need duplicates. Their existing enable switches and item filters still apply. Takeaway copies work with either receipt-style output or `Print As Single Kitchen Slip`.

These counts apply only to automatic printing. Manual receipt and checklist reprints still produce one copy. `Print Company Copy` is separate: Company Copy intentionally omits item details. Use `Receipt` -> `Extra Copies` when you need a full duplicate receipt.

If `Extra Copies` is not shown, use `Reprint Receipt` and ask your manager about updating POS. If duplicates do not print, check the relevant automatic-print switch and printer assignment with your manager. Return the count to `0` to print one original again.

![Receipt Extra Copies = 1, with independent Item Checklist and Takeaway Printer counters](/img/manual/en/client/cl-print-extra-copies.png)

## Common takeaway contact print task

1. Tap `Settings` -> `Printing`.
2. Open `Setting`.
3. In `Receipt`, turn `Show Order Contact On Receipt` on or off.
4. In `Kitchen Slip`, turn `Show Order Contact On Kitchen Output` on or off.
5. Tap `Save`.
6. Print a takeaway receipt or kitchen slip and confirm the contact details show only where your store expects them.

:::note
If you need to adjust receipt font size for this section, open `Template` and review the `Customer Contact` row in the receipt font settings.
:::

<PosScreen file="client/cl-45-settings-print-order-contact-toggles.png" width={1240} height={950} caption="Check the kitchen output switch separately from the receipt switch." />

## Common day-end report section task

1. Tap `Settings` -> `Report`.
2. Set `Print Qty` if your store needs more than one printed copy.
3. In `Daily Report Sections`, turn `Summary`, `Cash Movement`, `Sales Breakdown`, and `Payment Breakdown` on or off based on what managers should print at close.
4. Turn `Show advanced sections` on if you need to control parts inside those sections.
5. In `Advanced Sections`, turn specific parts such as `Open Amount`, `Pay In`, `Pay Out`, `Cash Difference`, `Close Amount`, `Audit`, `Cashier Summary`, `Department Sales`, or `Payment Tips` on or off.
6. Tap `Save`.
7. Run a day-end report and confirm only the required sections are printed.

:::note
Advanced section toggles only apply when the matching parent section stays on.
:::

<PosScreen file="client/cl-49-settings-report-day-end-sections.png" width={1240} height={565} caption="Check the number of copies and the sections to include at day-end." />

## Common local transaction retention task

1. Tap `Settings` -> `Operation`.
2. Scroll to `Clearing`.
3. In `Local Transaction Retention (Days)`, enter how many days of closed workday transaction history this device should keep locally.
4. Tap `Save`.
5. After later day-end processing or scheduled cleanup, confirm recent transaction history still matches your store's expected local lookup window.

:::note[What this setting changes]
Only older closed workdays are removed from this device when they are outside the retention window. Open workdays and unclosed orders are not removed.
:::

:::warning[Retention is one-way on this device]
If you increase `Local Transaction Retention (Days)` later, POS does not restore local history that was already removed. Full history remains available in the cloud according to your company policy.
:::

<PosScreen file="client/cl-50-settings-operation-clearing-local-transaction-retention.png" width={1240} height={565} caption="Review the retention period before saving. Increasing it later cannot restore deleted local history." />

## Integration and channel visibility behavior

- In `Third Party Platform`, only enabled integrations are shown.
- In `ODO` -> `Channel Mapping`, only mapped channels are shown.
- If the terminal is offline, channel mapping shows an online-only hint and mapping rows are unavailable.

## Steps

1. Tap `Settings`.
2. Select the section on left panel.
3. Update required fields/toggles.
4. Tap `Save`.
5. Verify changes are applied.

## What you should see

- `Language Configuration` grid with `Item Mapping` and `Login Quick Switch`
- `Operation` -> `Terminal` includes `Mode` with `Restaurant` and `Quick Order`
- `Operation` -> `Table` includes `Keep Table Active After Payment`
- `General` includes the auto-open and auto-assign settings that control table-first vs direct-order flow
- `System` -> `Number` with `Rounding Method`, `Decimal Places` (when shown), and `Round For Cash Only`
- `Printing` with `Mapping`, `Setting`, and `Template` tabs
- `Printing` -> `Setting` includes `Auto Print Receipt`
- `Printing` -> `Setting` includes `Show Order Contact On Receipt` and `Show Order Contact On Kitchen Output`
- `Printing` -> `Template` receipt font settings include `Customer Contact`
- `Printing` -> `Template` includes font profiles for `Octopus Add Value Slip` and `Pay In/Out Slip`
- `Printing` -> `Template` label settings include `Enable adaptive text size`
- `Printing` -> `Template` includes `Show AUTO REPRINT label on automatic retries`
- `Operation` -> `Clearing` includes `Local Transaction Retention (Days)` and the warning text about older closed workdays being removed from this device
- `Report` includes `Print Qty`, `Daily Report Sections`, and `Show advanced sections`
- `Restore` action at the bottom of settings

## If something goes wrong

:::warning[Cannot save settings]
Check required fields (`POS Code`, required codes) and retry.
:::

:::warning[`Permission denied`]
Your POS user group does not allow settings changes. Ask a manager/admin to update the group in HQ `POS Users` or have an authorized person make the change.
:::

## When to ask manager/admin

- You do not have permission to change settings
- Change may affect all terminals/store behavior
