# POS X1 English Manual - Pending Screenshot List

The checklist tracks outstanding captures. Completed walkthroughs are listed separately.

## Where to put screenshots

Put all screenshots under:

`static/img/manual/en/`

HQ screenshots used by `docs/hq/` should go under:

`static/img/hq/`

Use these subfolders:

- `static/img/manual/en/getting-started/`
- `static/img/manual/en/client/`
- `static/img/manual/en/functions/`

## Pending checklist

| Filename (relative to `static/img/manual/en/`) | Document placement | What to capture |
|---|---|---|
| `client/cl-kpay-reconciliation.png` | Payment Errors and Retry in all locales | Show a sample settled bill with `KPay reconciliation required` and `Complete reconciliation`. Omit customer and payment identifiers. |
| `functions/fn-pickup-history-restore.png` | Configure X1 Products, Pickup Display tab in all locales | Show the pickup history on the controller with a sample collected ticket and the `Restore` action. |
| `hq/online-ordering/oo_regional_payment_providers.png` (under `static/img/`) | HQ Online Ordering General Settings and all translations | Online payment catalog and KPay, Global Payments EFT Pay, Aigens and QFPay settings with sample data. Show KPay service-provider mode, environment, wallet fields and the distinction between Octopus and Octopus App. |

## Captured POS walkthroughs

The POS guides use the app’s English, Traditional Chinese and Simplified Chinese views with sample data. `PosScreen` selects `en`, `zh-TW` for Taiwan and Hong Kong, or `zh-CN` for mainland China and Singapore. Update all three files together. Use the same filename across languages.

- First-time setup uses `gs-03-initialize-step3-product-type.png`, `gs-step5-select-mode.png` and `gs-10-initialize-no-available-subscription.png`. Capture POS selected, Master selected and the unavailable subscription state at 1024 × 768.
- `cl-56-ordering-layout.png` and `cl-57-ordering-layout-editor.png` show the automatic status and the item grid with six columns and four rows. Use POS01 and sample menu data.
- Reuse the two function menu pages, checkout amount screen, table selector, destination order and printer badges across related guides.
- The label setup guide pairs the paper dimensions and preview with the TSPL driver settings. Verify alignment on physical stock when testing a printer.
- Local transaction retention is in Operation under Clearing.

### POS sidebar coverage

The 47 POS pages share the same coverage across all five manual locales. The 42 instructional pages include screenshots. Keep the introduction, screen and function indexes, feature map and terminology text-only for quick lookup.

- Walk through register setup beside each wizard step. Follow A02 from ordering through payment and closed-sale lookup in Quick Start.
- Show the second staff approval prompt in the permissions guide and More Tools. Use the device badges and open orders for shift handover.
- Use `cl-58-adjustments-menu.png` for discounts and service charges and `cl-59-orders-deposit.png` for deposit lookup.
- Keep each payment mode, deposit lookup, void and return example inside its own tab. The split example has a total of 42, a first payment of 20 and 22 outstanding.
- Check the completed-sale controls before showing the confirmation dialog. Review the day-end period and warning in sequence.
- Keep troubleshooting examples inside the relevant symptom. Use the clearing and log selection views to explain local storage.
- Use enabled sample items for ordinary sales. A line through an item indicates a deleted item.

Some older setup wizard, roster, printer, order action and customer display examples use shared English images. Localize those when refreshing the corresponding flows.

## Pending HQ screenshots

| Filename (relative to `static/img/hq/`) | Document placement | What to capture |
|---|---|---|
| `workspace-invitation-role.png` | `docs/hq/organization.md` and all translations | After deployment, capture the full HQ Workspace Administration invitation dialog with the Role dropdown open showing Member and Admin. Component previews are for QA only. |
| `organization/copy-settings-*.png` | `docs/hq/organization.md` and all translations | After the HQ rollout, capture the settings-copy step with a same-brand source shop selected and the Online storefront, Online ordering rules, and Shop settings groups visible. Use a demo workspace in each supported locale. |
| `menu-catalog/modifiers-used-by-items.png` | `docs/hq/menu-catalog/modifiers.md` | Expanded modifier group with `Used by Items` selected and linked item rows visible |
| `menu-catalog/meal-sets-used-by-items.png` | `docs/hq/menu-catalog/meal-sets.md` | Expanded meal-set group with `Used by Items` selected and linked parent items visible |
| `menu-catalog/promotions-rule-editor-save-actions.png` | `docs/hq/menu-catalog/promotions.md` | Promotion rule editor with `Choose save action` open, showing `Save and continue` and `Save and close` |
| `online-ordering/meituan-webhook-settings.png` | `docs/hq/online-ordering/third-party-platforms.md` | `MeiTuan` card showing `API URL`, `Shop ID`, the separate `Shared Keeta brand credentials` form with masked tokens, UTC expiry, `Save shared brand credentials`, and webhook/menu-sync switches |
| `menu-catalog/menu-items-shop-takeaway-surcharge.png` | `docs/hq/menu-catalog/menu-items.md` | Menu item `Shop Settings`/availability area showing per-shop `Price`, `Takeaway Surcharge`, and expanded `Additional Settings` with `Set Price` and its default/override help text |
| `menu-catalog/smart-categories-odo-public-display.png` | `docs/hq/menu-catalog/smart-categories.md` | Smart category shop display details showing `Published`, `Public Display`, and the `Publish` switch |
| `menu-catalog/discount-percent-multiplier.png` | `docs/hq/menu-catalog/discounts.md` | Discount rule editor showing `Discount: Percent`, `Discount Percent`, the retained-price multiplier example/help, and `Applied On Item Level` |
| `online-ordering/online-categories-publication-status.png` | `docs/hq/online-ordering/categories-and-items.md` | `Online Categories` list showing `Published` and `Show unpublished`, plus the selected category's shop publication state |
| `online-ordering/online-menu-publication-and-shop-schedule.png` | `docs/hq/online-ordering/menus-and-combinations.md` | `Online Menus` editor showing `Published`, `Categories ({count})`, `Shop Schedule ({count})`, `Public`, `Public Display`, and `Visible in ODO` |
| `online-ordering/foodpanda-settings-and-menu-sync.png` | `docs/hq/online-ordering/third-party-platforms.md` | Foodpanda card showing `Connect Foodpanda`, store details, searchable `Payment method`/`Discount`, `Container charge item`, `More order options`, `Save Settings`, and `Menu synchronization`/`Sync Menu` |
| `pos-settings/takeaway_service_charge_settings.png` | `docs/hq/pos-settings/tax-and-surcharge.md` | Tax & Surcharge → Surcharge, showing Takeaway orders in Edit mode with the checkbox, Cancel and Confirm and save. Capture after deployment; component QA images are not full product screenshots. |

## Captured HQ walkthroughs

- The Apple Wallet queue card guide uses 15 localized HQ captures under `static/img/hq/store-settings/queue-wallet/<locale>/`. Refresh the shop selector, card front and Pass Details together. Use fictional shop data and the preview code only.

- The booking guides use 35 localized screenshots under `static/img/hq/store-settings/bookings/<locale>/` showing the board, history, settings, reports, sharing, closures and POS connection, and Floor access. The data is fictional. Capture the same pages with each language selected when the workflow changes.
- The X1 Floor screenshots in `static/img/manual/en/client/` show table selection (`booking-select.png`), seating confirmation (`booking-seat.png`), a move between tables (`booking-move.png`) and the two bill states (`booking-pos-{offline,recovered}.png`). All five guides use the English labels in the Floor app.

- The Logs guide uses localized captures under `static/img/hq/logs/<locale>/` for the Logs overview, HQ Logs filters and results, and menu item change details with sample data.
- The Batch Edit workbook guide uses localized captures under `static/img/hq/menu-catalog/batch-workbook/<locale>/` for the download scope, the edited worksheet in Microsoft Excel, the pending batch queue, a cell-level validation error, and the mixed-change review.

- The Menu Items Batch Edit, Modifiers, and Meal Set guides show the restore preview and overwrite warning under `static/img/hq/menu-catalog/batch-restore/<locale>/`. The group preview is shared by both group guides.

- The Modifiers and Meal Set guides use captures under `static/img/hq/menu-catalog/batch-group-prices/<locale>/` for the inline group price grid. The `price-grid.png` capture in each locale shows the shared toolbar, two groups, two shop columns, and a staged change. The `price-fill.png` capture shows the item and shop scope controls.

- The five online category guides use the captures under `static/img/hq/online-ordering/<locale>/add-item-by-category/` for the expanded category, item selection, and save steps. The publication-status capture in the pending checklist covers the separate shop display settings.

## Insights workspace update

- `insights_workspace_overview.png`: replace the long-page overview capture with the five-view navigation and business summary. Capture after the matching HQ release.
- `insights_item_comparison.png`: show two items, business-date history, comparison cards, and the calculation note. Use a demonstration brand with no customer-sensitive data. Needed by the Insights guide in all five locales.
- `insights_item_hourly.png`: show Time of day with two items, Units sold, weekdays, previous-period comparison, and matching-day counts using demo data. Needed in all five locales after release.
- `insights_item_weekday_heatmap.png`: show one item's current and previous Weekday × hour heatmaps on the shared scale, with the exact-value table. Needed in all five locales after release.
- `insights_item_shop_comparison.png`: show Shop comparison for one item across two demo shops, with separate daily lines, shop totals, and the scoped shop selector. Include an additional Time of day frame with per-shop current/previous lines and matching-day counts. Confirm Apply has refreshed the global shop scope before capturing. Needed by all five locales after release.

Insights overview refresh: capture `Load leading item` before loading its optional summary, then the populated summary after selection.

- `mcp-chatgpt-desktop-plugin.png` — Show X1 HQ in X1 Plugins on the ChatGPT Desktop Plugins screen. Crop other plugins and workspace details. Used by the connection guide in all five languages.
- `mcp-chatgpt-desktop-permissions.png` — Show the X1 sign-in request for the four reporting reads. Exclude the browser address bar, account information and any shop data.
- `mcp-chatgpt-desktop-sign-in.png` — Show the x1-hq entry and Authenticate action in Desktop MCP servers for the troubleshooting guide. Use a test account and crop all unrelated connections.

- `mcp-gemini-connect.png` — Capture the Gemini custom connector form with the public Gemini URL and both credential fields blank. Crop personal account details. Used by the Connect an AI Assistant page in all locales.
- `mcp-gemini-x1-consent.png` — Capture the X1-branded Gemini consent screen showing requested permissions, the Language menu, and the Continue to X1 sign-in button.
- `mcp-gemini-save-app.png` — Capture Gemini’s Save your custom app dialog with X1 HQ in the name field. Crop account information and chat history.
