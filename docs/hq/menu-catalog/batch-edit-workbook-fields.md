---
title: Batch Edit Workbook Field Reference
---

Use this reference while editing a workbook downloaded from HQ. Start with [Import and Export a Batch Edit Workbook](./batch-edit-workbook.md) for the download and upload steps.

## Before you edit

Start with a fresh `.xlsx` export from the brand you intend to change. Keep the original copy so you can check what HQ exported. Use the full existing rows when filtering or sorting. The item code is editable on `Shared item details`, and the separate Item ID, Shop ID, and Group ID columns must stay with their original rows.

## Read the worksheet headings

Each editable column has an HQ label followed by a stable name in brackets, such as `Regular price [price]`. The label follows the language used for the export. Use the bracketed name to match a column when working with a different locale. Preserve the entire heading. Gray columns identify the existing item, shop, or group and blue columns hold editable values.

## Enter values in Excel

| Value type | How to enter it | Example |
| --- | --- | --- |
| Text | Keep item codes as text when they contain leading zeros. Use Paste Values when copying from another workbook. | `00100` |
| Number | Use a numeric cell or plain digits with a decimal point. Keep currency symbols, percentage signs, and thousands separators out of the value. | `15.50` |
| Switch | Enter an Excel boolean or the text `TRUE` or `FALSE`. | `FALSE` |
| Existing choice | Copy the entire value for the field from `Reference values`. The number before the separator identifies the exact choice. For devices, match both shop and device type. | `8 \| Bar` |
| No change | Keep the exported value or leave the cell blank. An unchanged export stages zero edits. | Blank cell |
| Clear | Type `[CLEAR]` in a field that supports clearing. For a text field where you need the literal word `[CLEAR]`, enter `\[CLEAR]`. | `[CLEAR]` |

## Shared item details

One row changes the item across the whole brand. Use this worksheet for a name, category, or rule that should apply across shops.

| Workbook columns | What changes and what to enter |
| --- | --- |
| `Item code [itemCode]` | Keep as text, with up to 20 characters. Check that a pasted code still has its leading zeros and that another enabled item in the brand does not use the same code. |
| `Item name [itemName]` | Enter the primary name, with up to 100 characters. Use another name column for a different display context. |
| `Kitchen name [kitchenName]`, `Item Name (Alt) [alternateName]`, `Item Kitchen Name (Alt) [kitchenAlternateName]`, `Item Remarks [remarks]` | Enter the kitchen name, alternate text, or remarks used for the item. Each accepts up to 100 characters or `[CLEAR]`. |
| `Category [categoryId]`, `Department [departmentId]`, `Button style [buttonStyleId]` | Copy an existing category, department, or button style from `Reference values`. |
| `Display Order [displayIndex]` | Enter a nonnegative whole number for display order, such as `10`. |
| `POS Display Name [posName]` | Enter the name used on the POS display, up to 50 characters. Use `[CLEAR]` to remove it. |
| `POS Display Name (Alt) [posAlternateName]`, `Public Display Name [publicName]`, `Public Display Name (Alt) [publicAlternateName]`, `POS Printed Name [printedName]` | Enter the alternate POS name, public display name, alternate public name, or POS printed name in its own column. Each accepts up to 100 characters or `[CLEAR]`. |
| `Staff Note [description]` | Enter an internal staff note of up to 4,000 characters or use `[CLEAR]`. |
| `Item on receipt/invoice [showOnReceipt]`, `Price on receipt/invoice [showPriceOnReceipt]` | Set each receipt visibility option separately with `TRUE` or `FALSE`. |
| `Dine-in orders [dineIn]`, `Takeaway orders [takeaway]`, `Delivery orders [delivery]` | Set `TRUE` for each supported order type and `FALSE` for each order type you want to turn off across the brand. |
| `Kitchen checklist [kitchenChecklist]`, `Combo Required [comboRequired]` | Use `TRUE` or `FALSE` for the kitchen checklist and combo requirement. Check these settings on the affected POS workflow. |
| `Serving Size [servingSize]`, `Production Seconds [productionSeconds]` | Enter a nonnegative serving size with up to two decimals or a nonnegative whole number of production seconds. Either can be removed with `[CLEAR]`. |
| `Manual Price [manualPrice]`, `Manual Name [manualName]` | Use `TRUE` or `FALSE` for manual price or manual name entry. Verify the POS prompt after applying. |
| `Non Discountable [nonDiscountable]`, `Non Service Charge [nonServiceCharge]`, `Non Taxable [nonTaxable]` | Use `TRUE` to turn on the named exemption. Get approval before changing how the item is charged or taxed. |
| `Allow Points Payment [allowPointsPayment]`, `No Point Earning [noPointEarning]` | Use `TRUE` or `FALSE` for each loyalty rule. Check both columns when changing how customers use or earn points. |
| `System Remark [systemRemark]` | Enter up to 200 characters or use `[CLEAR]`. |

## Shop item settings

One row changes one item at one shop. Use separate rows for separate shops. To apply the same value in several shops, edit each intended shop row and check every shop in HQ review.

| Workbook columns | What changes and what to enter |
| --- | --- |
| `Regular price [price]` | Enter the shop's regular selling price to two decimal places at most. When the item has no regular price at this shop, enter it on the same row as related settings that need one. |
| `Set Price [setItemPrice]` | Enter the default amount used when the item is sold as part of a meal set at this shop. Use a nonnegative number with up to two decimals. `[CLEAR]` removes this default so the regular price applies when there is no group override. |
| `Takeaway surcharge [takeawaySurcharge]` | Enter a nonnegative amount with up to two decimals. Set `0` to remove the surcharge. |
| `Foodpanda Delivery [foodpandaDeliveryPrice]`, `Foodpanda Pickup [foodpandaPickupPrice]`, `Keeta Delivery [keetaDeliveryPrice]`, `Keeta Pickup [keetaPickupPrice]` | Set or clear the override for the specific channel and order type. Use a nonnegative amount with up to two decimals or `[CLEAR]`. Review other inactive overrides at the same shop if HQ blocks the update. |
| `Enabled at shop [enabled]`, `Out of Stock [outOfStock]` | Use `Enabled at shop [enabled]` to control whether the item is published to this shop. Use `Out of Stock [outOfStock]` for its stock status. Each takes `TRUE` or `FALSE`. |
| `Limited [limited]` | Use `TRUE` to enable limited availability. Turning it off can reset both quantity fields to zero. Check the extra changes in the preview. |
| `Original Qty [quantity]`, `Remaining Qty [soldCount]` | Enter the initial quantity or the latest available quantity. Use nonnegative numbers with up to three decimals. Keep limited availability on or enable it on the same shop row. |
| `Group Print [groupPrintByPrinter]` | Use `TRUE` or `FALSE` for Group Print on a supported item at the shop. |
| `Printer 1 [printer1]`, `Printer 2 [printer2]`, `Printer 3 [printer3]`, `Printer 4 [printer4]`, `Printer 5 [printer5]` | Copy a printer value for this shop from `Reference values`. Use `[CLEAR]` to remove the assignment in that slot. Test an affected item at the POS after applying. |
| `KDS 1 [kds1]`, `KDS 2 [kds2]`, `KDS 3 [kds3]`, `KDS 4 [kds4]`, `KDS 5 [kds5]` | Copy a KDS value for the same shop. Use `[CLEAR]` to remove the assignment in that slot. Modifier items cannot be routed through these workbook fields. |

## Modifier Group prices and Meal Set prices

Each row identifies a group, an existing member item, and a shop. The price column uses the label and key `Regular price [groupPrice]`.

| Workbook columns | What changes and what to enter |
| --- | --- |
| Set an override | Enter a nonnegative amount with up to two decimal places, such as `4.50`. `0` is an explicit zero-price override. |
| Remove an override | Enter `[CLEAR]` in the group price cell. X1 uses the item's `Set Price` at that shop when available, then its regular price. |
| Keep a price | Leave the exported value or an empty cell. An empty exported group price represents an inherited price. |
| Choose a different group or shop | Locate that existing group-member-and-shop row. If it is missing from the workbook, select the member item and target shop in a new export. |

For upload and review errors, see [Troubleshoot a Batch Edit Workbook](./batch-edit-workbook-troubleshooting.md).
