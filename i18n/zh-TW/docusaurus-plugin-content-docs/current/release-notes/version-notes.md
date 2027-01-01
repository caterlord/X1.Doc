---
sidebar_position: 1
title: 版本說明
toc_max_heading_level: 2
---

使用指南前，先查看[已安裝的 POS 版本](../client/info.md)。[Google Play](https://play.google.com/store/apps/details?id=com.everyware.MobilePosApp) 和 [App Store](https://apps.apple.com/hk/app/pos-x1/id6749440472) 提供的版本可能不同。標示為「**指南更新**」的日期是操作說明的更新日期。

## 2026 年 12 月

### 2026-12-31 · X1 HQ 更新

[菜單項目](../hq/menu-catalog/menu-items.md)和[批次編輯](../hq/menu-catalog/batch-edit-menu-items.md)不再顯示 `堂食訂單`、`外帶訂單` 和 `外送訂單`。這三個選項目前不會改變 POS 或網上點餐顯示的商品，所以暫時隱藏。已儲存的設定會保留。[活頁簿欄位參考](../hq/menu-catalog/batch-edit-workbook-fields.md)也已移除這三欄。

### 2026-12-18 · X1 HQ 更新

現在可以[為每間門市設計 Apple Wallet 排隊卡](../hq/store-settings/queue-wallet.md)。加入商標及配色，預覽等候和叫號狀態，並在 `票卡詳細資訊` 填寫等候須知及聯絡資訊。

### 2026-12-17 · X1 HQ 外掛程式 v0.9.3

[在 ChatGPT 桌面版設定 X1 HQ](../mcp/connect-ai-assistant.md#chatgpt-desktop) 時，可一次確認查看銷售額、幣別和品項資料所需的四項權限。如原本能選擇分店卻無法查看報表，可[在桌面版重新授權](../mcp/troubleshooting.md#chatgpt-desktop)，不必輸入指令。

### 2026-12-15 · 訂位指南更新

分享訂位連結前，請按 [HQ 指南](../hq/store-settings/reservations.md) 核對座位數、當地時間和休息日。[X1 Floor 指南](../client/reservations.md) 說明重試開單要求前如何核對已有的 POS 帳單。只有已提供連線選項的分店才需跟隨連線步驟。

### 2026-12-14 · POS v1.9.3（Google Play 與瀏覽器沙盒）

- **點餐版面配置**　按鈕會自動配合可用空間調整大小。如名稱較長，請在[設定](../client/settings.md)調整按鈕大小，以及分類、商品和配料各自佔用的空間。這個版面只會為該收銀機儲存和備份。
- **Android 平板設定**　啟用前先[選擇產品和收銀機模式](../getting-started/first-time-initialization.md)。新收銀機完成首次同步後，員工才可登入。如果下載中斷，重新連線後即可繼續下載。
- **配對碼**　[配對顯示器](../functions/configure-x1-products.md)時，收銀機或取餐控制端會自動更新已過期的 QR Code。
- **也包括 v1.9.2 的改動**　收銀機顯示找零金額時，顧客顯示器會繼續顯示已付款的訂單和付款明細。可在 `設定` → `列印` 查看列印提醒。修正了載入[未結帳訂單](../client/orders-overview.md)時畫面停頓的問題，以及平面圖上餐桌的形狀。

### 2026-12-13 · POS 指南更新

[平板設定指南](../getting-started/first-time-initialization.md)說明如何選擇產品卡片。主要收銀機請選 `主機`，連接主機的收銀機請選 `分機`。設定顯示器時會略過這一步。

### 2026-12-12 · X1 HQ 外掛程式 v0.9.2 與 POS 指南更新

- 使用 Gemini 專用的連接器網址[將 Gemini 連接至 X1 HQ](../mcp/connect-ai-assistant.md)。核對要求的權限，再試用價格預覽。預覽不會更改現有菜單。
- 新增繁體中文截圖，示範如何[調整點餐版面](../client/settings.md)、[交班](../client/daily-operations.md)、[核對結果未明的付款](../client/payment-errors-and-retry.md)和[恢復列印工作](../functions/manage-printers.md)。點選截圖即可放大。

### 2026-12-11 · 顯示器與套餐指南更新

- [為顯示器命名並配對](../functions/configure-x1-products.md)時，請選擇附近的收銀機或取餐控制端。輸入 8 碼配對碼前，先核對兩部裝置顯示的名稱。更改顯示器名稱後，配對仍然有效。
- 在[菜單項目](../hq/menu-catalog/menu-items.md)中，店舖的 `套餐價格` 是該商品用於套餐時的預設價格。群組專屬價格優先。沒有群組專屬價格時，留空會採用一般售價，輸入 `0` 則不收費。

### 2026-12-09 · POS v1.9.1（Google Play）

- **取餐**　從 v1.9.0 起，取餐顯示器以較大的字體顯示單號。可用平板控制[取餐顯示器](../functions/configure-x1-products.md)，在側欄將訂單標記為可取餐或已取餐。如誤將訂單標記為已取餐，請點選 `復原` 或從 `歷史` 還原。已結束的訂單可保留多久，取決於控制端的設定。
- **配對**　用作顯示器的相容 iPad 可在 `附近的控制端` 找到同一區域網路上的 Android 控制端。

### 2026-12-01 · HQ 指南更新

擁有人和管理員可在 [HQ 日誌](../hq/logs.md)查看過去 90 天內誰更改了菜單項目，並比較更改前後的值。如果結果未明，請先核對商品的現有設定，再決定是否重試。

## 2026 年 11 月

### 2026-11-29 · HQ 菜單與店舖指南更新

- **批次調價**　按店舖更新[口味群組](../hq/menu-catalog/modifiers.md)和[套餐群組](../hq/menu-catalog/meal-sets.md)的價格。套用後 30 天內可以[還原整批變更](../hq/menu-catalog/batch-edit-menu-items.md)。請先檢查有沒有較新的變更，以免還原時覆寫。
- **Excel**　[匯出、編輯與上傳活頁簿](../hq/menu-catalog/batch-edit-workbook.md)。儲存格留空會保留原值。只可在[支援的欄位](../hq/menu-catalog/batch-edit-workbook-fields.md)輸入 `[CLEAR]`。套用變更前，請先[修正匯入錯誤](../hq/menu-catalog/batch-edit-workbook-troubleshooting.md)。
- **假日營業時間**　在[特別日子](../hq/store-settings/workday-schedule.md)選擇年份和假日名稱的語言，核對哪些日期採用假日營業時間。複製時，所有已儲存的日期都會複製到選定的店舖。各店舖沿用自己的假日時間表。
- **桌號 QR Code**　[一次預覽與列印多張桌號 QR Code](../hq/online-ordering/general-settings.md)，或儲存為 PDF。預覽會列出因沒有有效 QR Code 而略過的餐桌數目。
- **新店舖**　從同一品牌的其他店舖[複製選定的設定](../hq/organization.md)，包括店面圖片、營業時間、收據標誌和可用付款方式。付款服務商的登入憑證須另行設定。

### 2026-11-28 · X1 HQ 外掛程式 v0.9.1

[預覽各店舖的價格](../hq/menu-catalog/menu-items.md)，核對 Foodpanda 和 Keeta 的外送與自取價格。批准變更或清除個別價格設定前，請先確認店舖和渠道。

### 2026-11-28 · HQ 平面圖

[平面圖](../hq/store-settings/tables-and-floorplan.md)現會自動調整顯示範圍，讓你看到所有已擺放的餐桌，包括靠近邊緣的餐桌。

### 2026-11-21（X1 HQ 更新）

- 在 HQ 更換[收據標誌](../hq/store-settings/general-info.md)，或刪除後重新加入時，現會顯示最新圖片。
- 在 `渠道價格` 為各店舖設定 Foodpanda 和 Keeta 的外送與自取價格。外送價格留白時套用基本價格。自取價格留白時，優先套用同一平台的外送價格，未設定外送價格則套用基本價格。[菜單項目](../hq/menu-catalog/menu-items.md)
- 線上點餐現可設定 KPay 信用卡、Apple Pay、Google Pay、Octopus App 和 FPS 付款。你可以選擇 KPay 環境並啟用服務商模式。[一般設定](../hq/online-ordering/general-settings.md)

### 2026-11-21 · X1 HQ 外掛程式 v0.9.0

如支援在背景產生[報表](../mcp/capabilities.md)，可向助理查詢報表結果或尚未完成的工作進度。

### 2026-11-19（HQ 文件更新）

- 新增操作截圖，說明如何查看 POS 裝置席位、配對平板、重新產生配對碼、取消配對與釋放裝置。[我的訂閱](../hq/marketplace/my-subscriptions.md)
- 新增冰檸檬茶範例，示範如何瀏覽項目、加入已發佈的線上分類、儲存變更，並核對顧客看到的菜單。[分類及項目](../hq/online-ordering/categories-and-items.md)
- [渠道價格](../hq/menu-catalog/menu-items.md)和 [KPay](../hq/online-ordering/general-settings.md) 指南說明 11 月 21 日更新的設定。
- [設定精靈指南](../hq/organization.md)說明如何將設定和圖片複製到新品牌或店舖，以及如何繼續未完成的店舖設定。

### 2026-11-14 · POS v1.8.9 與 v1.8.8（App Store）

- **v1.8.9** 點選 `停止等待` 後，POS 會查核原有的 KPay 交易。可從已結帳的帳單完成對帳。如結果未明，請先[與經理核對付款](../client/payment-errors-and-retry.md)，再決定是否重新收款。
- **v1.8.8** 更改付款方式時，POS 會標示結果未明的 KPay 付款，提醒你核對。取消付款或退款後的復原流程也有所改善。

### 2026-11-13 · X1 HQ 外掛程式 v0.8.11–v0.8.18

用助理[同時編輯多個菜單項目](../mcp/capabilities.md)時，可按項目編號分辨同名項目。批准前，請核對各店舖價格和套餐群組的個別定價。

### 2026-11-12 · POS v1.8.7（App Store）

修正了結帳時漏印廚房單、配料選項翻頁時遺漏項目，以及安排餐桌時未套用服務費豁免的問題。[八達通 V3 配對](../functions/configure-payment-devices.md)的錯誤提示更清楚，[上傳日誌](../client/info.md)後也會顯示完成提示。

### 2026-11-06 · POS v1.8.6（App Store）與 HQ 指南更新

- 可為收據、項目清單與外帶單分別設定[自動額外列印份數](../client/settings.md)。`店存聯` 有獨立標題，並會略去商品明細。內用與外帶廚房單現採用相同版面。
- 已設定 FOMO Pay 並使用新加坡元（SGD）的店舖可在 POS 使用此付款方式。付款復原、換桌與列印佇列的處理也有所改善。
- 在 HQ [批次編輯](../hq/menu-catalog/batch-edit-menu-items.md)時，可先核對所選店舖的價格、供應狀態、印表機分配和共用商品資料，再套用變更。

### 2026-11-03 · HQ 線上訂單與付款

- 為各地區支援的付款方式[選擇付款服務商](../hq/online-ordering/general-settings.md)。指南涵蓋 Global Payments EFT Pay、Aigens 和 QFPay。
- 品牌管理員可分開管理 [Keeta 品牌共用憑證](../hq/online-ordering/third-party-platforms.md)和店舖設定。重試前，請先在 [API 日誌](../hq/logs.md)查看該店舖的菜單同步結果。

## 2026 年 10 月

### 2026-10-25 · HQ 指南更新

[工作區邀請指南](../hq/organization.md)說明何時應只授予成員指定業務的存取權，何時應授予整個工作區的存取權。

### 2026-10-21 · X1 HQ 外掛程式 v0.8.8–v0.8.10

如直接連線仍使用舊網址，請[重新連接 X1 HQ](../mcp/connect-ai-assistant.md)。新增印表機時，請先確認助理支援哪些設定。

### 2026-10-20 · POS v1.8.5（App Store）

- 在 iPad 啟用前，請核對所選的店舖和裝置。線上訂單現會包含在 POS 菜單中隱藏的配料。
- [印表機設定](../functions/manage-printers.md)會排除不支援的 Epson 型號，並保留已確認尚未送出的列印工作。你可以調整標籤的水平和垂直位置，再試印檢查邊框。

### 2026-10-12 · POS v1.8.4（App Store）

已啟用此功能的店舖可[使用 X1 HQ 配對碼配對裝置](../hq/marketplace/my-subscriptions.md)，或使用 X1 HQ 帳戶登入。現有 Caterlord HQ 帳戶仍可沿用原來的登入方式。

### 2026-10-06 · HQ 訂位指南更新

[設定訂位功能](../hq/store-settings/reservations.md)並發布訂位頁面後，請先以顧客身分檢查可供預訂的時段，再分享連結。

### 2026-10-03 · HQ 儀表板指南更新

[比較銷售趨勢](../hq/dashboard.md)時，可查看 28 天或 12 個月的數據，也可比較連續四週內同一星期幾的銷售表現。

### 2026-10-02 · POS v1.8.3（App Store）與助理指南更新

- 改善了裝置註冊、訂閱檢查、訂單復原與網路連線中斷後的同步。
- [助理設定指南](../mcp/connect-ai-assistant.md)列出新的 X1 連接網址。如舊連線失效，請[重新連接助理](../mcp/troubleshooting.md)。

## 2026 年 9 月

### 2026-09-30 · X1 HQ 外掛程式 v0.8.7

使用助理預覽[裝置設定](../hq/integrations/device-settings.md)時，可逐一核對廚房印表機、廚房顯示器和標籤印表機。

### 2026-09-23 · HQ 洞察指南更新

在相同日期範圍內[比較最多四項商品](../hq/insights.md)，或比較同一商品在最多四家店舖的表現。按下單時段與星期幾查看銷售額，並與上一期比較。

### 2026-09-22 · X1 HQ 外掛程式 v0.8.1–v0.8.6

可請助理[按分類或項目列出銷售明細](../mcp/capabilities.md)。批次修改菜單時，請一併核對價格和口味群組的連結，再批准變更。

### 2026-09-17 · HQ 服務費指南更新

品牌可設定[外帶桌位免收服務費](../hq/pos-settings/tax-and-surcharge.md)。收銀機同步後，請核對一筆未結帳的外帶訂單。已完成的訂單會保留原有收費。

### 2026-09-16 · POS v1.8.2（App Store）

修正了更改數量或取消訂單後的食材庫存計算問題。[配料選擇提示](../client/sales-flow.md)不會再重複彈出而讓員工無法繼續操作。同步時也能更可靠地處理同一筆資料的多次本機變更和重試。

### 2026-09-16 · HQ 菜單與訂閱

更新後的[商品照片](../hq/menu-catalog/menu-items.md)會顯示在線上菜單。新增商品時，商品類型預設沿用所屬分類的類型。查看[市集訂閱](../hq/marketplace/my-subscriptions.md)時，請核對已選取的品牌。

### 2026-09-10 · X1 HQ 外掛程式 v0.8.0

可請助理預覽[推廣活動](../hq/menu-catalog/promotions.md)或店舖的[餐桌及平面圖](../hq/store-settings/tables-and-floorplan.md)變更。批准前請核對受影響的店舖。

### 2026-09-09 · POS v1.8.1（App Store）

付款期間如訂單資料變更或重新載入，[結帳](../client/checkout-and-payments.md)流程會更穩定。

### 2026-09-07 · POS 標籤列印指南更新

[按標籤紙設定尺寸和間距](../client/settings.md)，再用相容的 203 dpi TSPL 網路印表機試印，檢查邊框位置。縮小字體前，請先檢查文字換行的位置。

### 2026-09-06 · X1 HQ 外掛程式 v0.7.1

批准匯入菜單前，先[核對匯入的商品、價格和加配選項](../mcp/capabilities.md)。為線上點餐發布菜單和照片前，請先[檢查目標店舖與變更內容](../mcp/safe-use.md)。

## 2026 年 8 月

### 2026-08-09（POS v1.8.0 與 HQ 公開商戶後台對齊）

- `報表`：補充 v1.8.0 儀表板卡片、長條圖與圓環圖、圖表數值查看，以及 `DETAILS` 明細表。
- `裝置` 和 `管理印表機`：將印表機 spooler 分頁對齊為 `佇列`、`歷史` 和 `需要處理`；補充列印預覽、縮放／平移、安全重試、重複列印風險提示、`標記為已列印`、`取消` 及工作詳情。
- `付款方式`：補充 `猛獸模式` 每批最多 100 行，以及整批驗證失敗時不會建立部分資料的說明。
- `菜單項目`：補充每間店舖的 `外帶附加費` 和可展開的 `其他設定`。
- `智慧分類`、`線上分類` 和 `線上菜單`：補充 `已發佈`、`公開顯示`、`顯示未發佈`、`顯示於 ODO`，以及新店舖對應的預設發佈狀態。
- `第三方平台`：補充 Foodpanda 的商戶優先表單、可搜尋 ID 選擇器、`無法使用的 ID（{id}）`、品項選擇器、儲存後同步要求，以及手動 `菜單同步`。
- `折扣`：補充標準 `折扣：百分比` 保留價格倍率和 `套用到商品層級` 行為。
- 改善 PAX 分拆付款，以及更改訂單後重新核對全單折扣的處理。[結帳前請核對總額](../client/checkout-and-payments.md)。

## 2026 年 7 月

### 2026-07-29 · POS v1.7.21（App Store）

改善 iPad 載入圖片、同步資料及重新連線時的穩定性。

### 2026-07-27 · POS v1.7.20（App Store）

Android 和 iPad 可搜尋支援的 Epson ePOS 及 StarIO10 網路印表機。補紙、關上機蓋或重新連線後，請[檢查列印佇列](../functions/manage-printers.md)。如結果未明，重試前先確認單據是否已印出。

### 2026-07-19（POS v1.7.19 與 HQ 正式環境對齊）

- `設定`：補充 `付款後保留餐檯`、已付款訂單查看與調整、餘額結清，以及 `釋放餐檯`。
- `報表`：補充 `14. 全單取消報表`，包括操作人員、取消原因、品項明細與原品項總額查看。
- `口味群組` 與 `套餐群組`：補充新的 `使用此群組的品項` 分頁，以及檢查或更改父品項連結的關聯操作。
- `推廣活動`：補充 `儲存並繼續`、`儲存並關閉`，以及規則編輯器會記住上次儲存操作的行為。
- `第三方平台`：補充已恢復的 `MeiTuan` Webhook 欄位，包括 `API URL`、`Shop ID`、機密 Token 欄位與 `Token 到期日期／時間`。

### 2026-07-17 · POS v1.7.18

[全單取消報表](../client/reports.md)列出操作員、作廢原因、項目和原來的總額。收據列印失敗時，廚房單仍可印出。

## 2026 年 6 月

### 2026-06-29 · HQ 訂位及套餐

可按店舖[授予或撤銷 X1 Floor 權限](../hq/store-settings/reservations.md)。在[菜單項目](../hq/menu-catalog/menu-items.md)選擇哪些項目可加入套餐。[套餐群組](../hq/menu-catalog/meal-sets.md)會顯示必選項目和渠道、阻止循環連結，並在移除已連結項目的群組前發出提示。

### 2026-06-23 · POS v1.7.17

店舖可[在付款後保留堂食餐桌](../client/settings.md)，待客人離開才釋放餐桌。已啟用訂位的店舖可[在 POS 查看訂位](../client/reservations.md)。此版本亦修正了手動輸入百分比折扣的計算。

### 2026-06-14 · 訂位指南更新

[HQ 訂位指南](../hq/store-settings/reservations.md)涵蓋顧客更改訂位、取消規則、訂位記錄和報表。[POS 指南](../client/reservations.md)說明如何記錄客人到達、入座和未有到場的情況。

### 2026-06-10（HQ 商戶後台文件更新）

- `儀表板`：補充空工作區 onboarding 提示、引導式設定、目前的指標卡、日期控制項，以及儀表板表現區塊。
- `Insights`：新增 HQ 指南，說明跨店鋪發現、預設篩選、日期比較、圖表 drilldown 和表格檢視。
- `報表`、`銷售報表` 和 `營運報表`：補充目前的報表導覽、匯出動作、銷售趨勢視圖、付款／桌號／內用及外帶分析、出勤和員工成本效率。
- `智慧分類`、`工作區管理` 和 `HQ 使用者手冊`：將智慧分類管理、工作區／成員指引、onboarding 次序和側邊欄結構，對齊已部署的商戶 HQ。
- 新增或替換 HQ 截圖，涵蓋空工作區 onboarding、引導式工作區設定、`Insights`、`智慧分類`、`銷售報表` 和 `營運報表`。

## 2026 年 5 月

### 2026-05-27 · POS v1.7.16 及 HQ 指南更新 {/* #2026-05-27v1716-pos-重新發布hq-修復和-hq-agent-複查 */}

- `設定` 和 `功能與特性索引`：補充範本字型設定現在包含 `八達通增值單` 和 `入賬 / 出賬單`，這些單據可依已儲存的字型大小設定輸出。
- `連接 AI 助理`：將 ChatGPT 設定範例與 HQ Agent 提交資料中的 `X1 HQ Agent` app 名稱對齊。
- 首次同步更快，結帳、作廢及轉檯更穩定。印表機逾時後亦更容易恢復列印。

### 2026-05-21（v1.7.16 POS 及 HQ 對齊）

- `銷售流程`：補充加入商品後目前的口味／套餐提示行為。
- `菜單項目`：補充 `POS 自動顯示口味組別`、`商品關聯`，以及在 `管理關聯` 檢查口味組別與套餐組別的說明。
- `口味群組` 和 `套餐群組`：補充 `顯示最近已移除`、24 小時還原範圍、已移除列只顯示還原動作，以及同名群組會阻止還原的說明。
- `菜單分類`、`智能分類`、`菜單項目`、`POS Menus`、`付款方式`、`稅項及附加費` 和 `桌台與區塊`：補充最近移除還原流程、24 小時顯示範圍、已移除列只顯示還原動作，以及還原前的後端驗證。
- `管理印表機`、`設定`、`疑難排解` 和 `功能與特性地圖`：補充印表機 spooler 重試詳情、自動重試狀態，以及 `自動重印時顯示「自動重印」標籤`。
- `店舖資料`：補充收據標誌列印類型可套用到 `ODO 配對紙`。

### 2026-05-19 · POS v1.7.15

開啟訂單時會從項目清單頂部顯示。切換訂單或調整面板大小時，清單不會再變成空白或顯示不全。

### 2026-05-17 · 新增訂位指南

使用 [HQ 訂位看板](../hq/store-settings/reservations.md)管理訂位，並在接待處透過 [POS 清單](../client/reservations.md)查看當日訂位。

### 2026-05-11 · POS v1.7.14 及 HQ 日誌

印表機離線時，系統會暫停自動重試。再次列印前，請先[查看重試詳情](../functions/manage-printers.md)。新增的 HQ 指南說明如何[查找收銀機上傳的日誌](../hq/logs.md)。

### 2026-05-09（v1.7.13 POS 重新發布）

- `設定輸入設備`：補充條碼／QR code 掃描器的掃描輸入來源選擇，包括 `相機`、`USB / 藍牙`、`測試 USB/藍牙掃描器` 和 `啟用相機備用`。
- `裝置` 和 `功能與特性索引`：把掃描輸入來源選擇加入 `Input Devices` 範圍。

### 2026-05-06（v1.7.13 POS 對齊）

- `裝置`：補充裝置警示標記、列印失敗工作數量、`需要設定`、HQ 管理印表機的 `HQ` 標記，以及 `尚未設定` 印表機列。
- `管理印表機`：新增 HQ 管理印表機設定流程，並說明列印佇列錯誤工作會觸發印表機警示標記，直到 `Error` 佇列清空。
- `我的訂閱` 和 `首次初始化`：說明 POS 裝置名稱現在會在啟用／驗證訂閱時記錄，並說明刪除 POS 店舖設定前會釋放相關 X1 POS 訂閱席位。
- `功能與特性地圖`：把裝置警示標記和 HQ 管理印表機設定狀態加入 `裝置` 範圍。

### 2026-05-04（HQ X1 POS 訂閱席位）

- `我的訂閱`：新增 `X1 產品` 分頁、X1 POS 席位數量、已佔用／可用席位狀態、縮短裝置 ID fallback，以及替換平板使用的 `釋放裝置` 動作。
- `我的訂閱`：說明釋放 POS 裝置席位不會取消訂閱；它只會清除舊裝置，讓替換平板可以註冊。
- `我的訂閱`：保留 `市集` 分頁中的市集訂閱檢查和取消訂閱指引。

### 2026-05-01（v1.7.12 POS 對齊）

- `管理印表機` 和 `裝置`：補充印表機編輯視窗中的進階印表機輸出設定，包括 `列印縮放 (%)`、走紙行數控制，以及針式列印密度 / 顏色選項。
- `設定`：說明 `自動列印收據` 只控制收據列印。付款方式已設定為開錢箱時，即使收據自動列印關閉，結帳後錢箱仍會打開。
- `功能與特性地圖`：更新 `裝置` 範圍，加入進階印表機輸出設定。

## 2026 年 4 月

### 2026-04-29（v1.7.11 POS 對齊）

- `設定`：新增 `列印` -> `模板` -> `標籤` -> `啟用自適應文字大小`，用於較長標籤品項 / 配料名稱。
- `設定付款設備` 和 `裝置`：新增 Octopus V3 讀卡機 `裝置編號` 欄位和儲存要求。
- 新增功能指南：訂單功能選單中的 `八達通結算`。
- `銷售流程` 和 `功能與特性索引`：將 `八達通結算` 加入訂單功能說明。

### 2026-04-25（HQ POS 使用者批量建立及工作區存取）

- `POS Users`：新增在同一個 `New POS User` 視窗使用 `Beast Mode` 建立多個 POS 使用者的說明，包括每列欄位，以及共用 `User Groups`、`Shop`、登入方式及狀態設定。
- `Workspace Administration`：新增 `Workspace admin` 存取狀態說明，並說明工作區管理員即使沒有直接公司、品牌或店鋪分配，也已擁有目前工作區的存取權。

### 2026-04-23 · POS v1.7.10

更多操作會按員工群組權限決定是否需要授權，包括折扣、作廢和轉檯。[了解何時需要經理授權](../getting-started/roles-and-permissions.md)。KPay 付款被拒時會顯示更詳細的原因。

### 2026-04-23（HQ 品牌及菜單項目流程調整）

- `Workspace Administration` 及 `Brand, Shop, and Channel Scope`：補充品牌記錄可包含收據品牌資料，例如列印收據使用的標誌。
- `Menu Items`：補充抽屜標題中的目前記錄資訊、`Skip to Next` / `Update & Next` 會保留目前分頁的流程，以及各店舖啟用狀態相關的店舖設定文字。

### 2026-04-22 · 新增 AI 助理指南

[連接助理](../mcp/connect-ai-assistant.md)後，可[比較銷售數據或匯入菜單](../mcp/capabilities.md)，並在批准前[核對建議變更](../mcp/safe-use.md)。

### 2026-04-19 · HQ/POS 權限調整

查看[員工群組權限](../hq/pos-settings/pos-users.md)及[員工授權提示](../getting-started/roles-and-permissions.md)，了解哪些操作需要另一位員工授權。編輯項目或分類時，亦可直接[建立按鈕樣式](../hq/menu-catalog/button-styles.md)。

### 2026-04-18（HQ 猛獸模式批量建立）

- `Categories`：新增 `Category Code`、分類 `Shop Settings`，以及用共用設定一次建立多個分類的 `猛獸模式` 說明。
- `Smart Categories`：新增用共用設定一次建立多個智能分類的 `猛獸模式` 說明。
- `Payment Methods`：新增以 `Code` 和 `Name` 一次建立多個付款方式的 `猛獸模式` 說明。
- `Departments`：新增 `Departments`、`Sub-Departments` 及 `Revenue Centers` 以 `Code`、`Name`、`Description` 批量建立的說明。
- `Reasons`：新增以 `Reason Code` 和 `Description` 一次建立多個原因的 `猛獸模式` 說明。
- `Device Settings`：新增以 `Printer Name` 一次建立多個印表機/KDS 記錄的 `猛獸模式` 說明。
- `Online Categories`：新增以 `Name` 和 `Name Alt` 一次建立多個網上分類的 `猛獸模式` 說明。
- `Menu Items`：新增複製動作、深度複製行為、`猛獸模式` 多列複製、共用目標分類／部門，以及重複 `Item Code` 檢查說明。
- 複製[口味群組](../hq/menu-catalog/modifiers.md)時，可一併複製已連結的項目和各店舖價格。
- 複製[套餐群組](../hq/menu-catalog/meal-sets.md)時，可一併複製已連結的項目和各店舖價格。
- 複製視窗中的閃電圖示表示已啟用 `猛獸模式`。

### 2026-04-17（HQ 導航與帳單調整）

- `市集與帳單`：將 HQ 文件章節名稱調整為與後台側邊欄一致。
- `My Subscriptions`：將進入路徑更新為頂層 `My Subscriptions` 側邊欄項目。
- `Billing`：將進入路徑更新為頂層 `Billing` 側邊欄項目，並補充自訂線下合約帳單說明。
- `Billing`：移除免費／推廣方案說法，改為說明 `Custom Contract` 與 `Offline Contract`。
- `Promotions` 與 `Discounts`：將文件中的進入路徑由 `Menu Management` 更新為 `POS Settings`。

### 2026-04-14 · POS v1.7.9 · 交易記錄

經理可在[設定](../client/settings.md)調整 `本機交易保留天數`。[日結](../client/end-of-day.md)後，POS 可從這部裝置清除超過期限的已結業日交易，未結訂單不受影響。詳見[資料保留及儲存](../reference/data-retention-and-storage.md)。點餐時不再顯示已停用的配料群組。

### 2026-04-13 · POS v1.7.8

廚房單會使用所選的列印名稱，線上點餐連結會按店舖設定顯示。修正了 KPay 付款問題，並改善發票上的 KPay 資料顯示。

### 2026-04-12（HQ Marketplace 與渠道設定檢查）

- `Online Ordering`：重寫 `General Settings`，使其符合目前的店舖清單與 `Shop Settings` 工作流程。
- `Online Ordering`：新增 `3rd Party Platforms` 頁面，用於店舖層級的平台訂閱與設定。
- `Online Ordering`：重寫 `Channel Settings`，使其符合新的 `By Category`、`By Shop` 與 `By Channel` 矩陣檢視。
- `Online Ordering`：把 `Categories and Items`、`Call to Action`、`Menus and Combinations` 與 `UI Translations` 改寫成目前 HQ 任務／設定參考格式。
- `Marketplace`：更新 `Marketplace` 與 `My Subscriptions` 指引，補充平台訂閱及其對後續設定的影響。
- 新增 HQ 的 `Channel Settings` 矩陣檢視與 `3rd Party Platforms` 店舖頁截圖。

### 2026-04-10 · HQ 指南及語言選項

[HQ 手冊](../hq/overview.md)新增設定和店舖營運指引。可選擇英文或香港、台灣、中國大陸和新加坡適用的中文版本。

### 2026-04-02 · POS v1.7.7 · 收據和日結 {/* #2026-04-02-v177-alignment */}

- `Settings`：新增 `Printing` -> `Setting` -> `Auto Print Receipt` 的說明。
- `Settings`：新增 `Report` -> `Daily Report Sections`、`Show advanced sections`，以及相關的日結報表內容控制。
- `Day-end`（`client` 與 `functions`）：說明列印的日結內容會依照 `Report` 設定。
- `Function and Feature Map`：更新 `Settings` 範圍，涵蓋收據自動列印與可設定的日結報表區塊。
- 手動輸入價格時，可用 `±` 切換正負數。

## 2026 年 3 月

### 2026-03-25 · POS 終端機模式指南更新 {/* #2026-03-25-issue-82-設定-mode-guidance */}

- `Settings`：新增在 `Restaurant` 與 `Quick Order` 終端機模式之間切換的操作說明，也包含控制桌台優先與直接下單流程的相關 `General` 設定。
- `Function and Feature Map`：更新 `Settings` 範圍，納入終端機模式與快速訂單相關的一般切換項目。

### 2026-03-24 · POS v1.7.6 · 外賣聯絡資料 {/* #2026-03-24-v176-alignment */}

- `Sales Flow`：新增外賣 `Order Contact` 的可用性說明，並釐清已儲存的聯絡資料會顯示在外賣訂單標題下方。
- 新增功能指南：`Order Contact`，用來在外賣訂單上儲存客戶 `Name` 與 `Phone`。
- `Settings`：新增 `Printing` -> `Setting` 切換項目，包含 `Show Order Contact On Receipt` 與 `Show Order Contact On Kitchen Output`，以及收據範本字型設定中的 `Customer Contact` 列。
- `Function and Feature Map`：更新訂單與設定範圍，納入外賣聯絡人擷取與列印控制。

### 2026-03-15 · POS v1.7.5 · 對話框版面 {/* #2026-03-15-v175-檢查 */}

修正了彈出視窗的間距及標題對齊問題。選擇功能的步驟維持不變。

### 2026-03-13 · POS v1.7.4 · 訂單和付款備註 {/* #2026-03-13-v174-alignment */}

- `Sales Flow`：記錄分頁式 `Select Function` 行為，新增 `Order Remark`，並說明已儲存的訂單備註在哪裡可以編輯。
- `Checkout and Payments`：記錄從 `More` 開啟分頁式 `Payment Methods` 的選擇流程，以及目前 `Payment Remark`／`Deposit Remark` 的輸入入口。
- 功能選單指南（`Apply Discount`、`Apply Service Charge`、`Member Login`、`Split or Merge Transaction`、`To Dine-In or To Takeaway`、`Void vs Return`、`Refunds and Voids`）：更新進入步驟，使其符合分頁式 `Select Function` 對話框。
- `Change Table`：記錄選擇器對話框可在 `Table List` 與 `Floor Plan` 之間切換，以及 `Show Split`／`Hide Split` 的行為。
- `Function and Feature Map`：更新訂單與結帳範圍，涵蓋選擇器分頁與備註流程。

### 2026-03-10 · POS v1.7.3 · 設定和備份 {/* #2026-03-10-v173-alignment */}

- `Settings`：擴充為目前的區塊版面（`General`、`Operation`、`System`、`Printing`、`Third Party Platform`、`ODO`、`Report`），包含從備份還原流程、`Printing` -> `Template` 的列印語言覆寫，以及已對應／已啟用的篩選行為。
- `Function and Feature Map`：更新 `Settings` 範圍，納入還原動作、列印語言覆寫、僅列出已啟用的整合項目，以及僅列出已對應的 ODO 渠道清單。

### 2026-03-06 · POS v1.7.2 · 現金四捨五入 {/* #2026-03-06-v172-alignment */}

- `Settings`：新增 `System` -> `Number` 的說明，涵蓋 `Rounding Method`、`Decimal Places` 與 `Round For Cash Only`。
- `Checkout and Payments`：釐清僅現金四捨五入的行為，以及在結帳過程中 `Rounding` 總額會即時更新。
- `Payment Errors and Retry`：釐清離開結帳頁面（透過返回或導覽）時的桌台解鎖行為，並補充僅現金四捨五入的規則背景。

### 2026-03-05 · POS v1.7.1 · 語言選項 {/* #2026-03-05-v171-alignment */}

- `Settings`：記錄重新設計的語言設定版面與操作流程。
- `Access and Navigation` + `Sign In`：新增登入時快速切換語言的說明。
- `Sales Flow`：釐清品項名稱會依照選擇的語言，以及品項對應（`Main`／`Alt`）顯示。
- `Function and Feature Map` + `Terminology`：新增語言／品項對應／快速切換的參考。

### 2026-03-05 · POS v1.7.0 · Linkly 和分拆付款 {/* #2026-03-05-v170-alignment */}

- `Configure Payment Devices`：新增 `Linkly EFTPOS Terminal` 設定流程（配對與儲存清單）。
- `Devices`：釐清 `Payments` 分頁包含 Linkly EFTPOS 終端機設定。
- `Checkout and Payments`：釐清即使有未送出的品項，`Split By Item` 仍可繼續進行。
- `Payment Errors and Retry`：新增 EFTPOS 終端機處理備註（在重試前先等待終端機／POS 結果）。
- `Info`：釐清日誌匯出在八達通日誌可用時也會包含相關內容。

## 2026 年 2 月

### 2026-02-27 · 資料保留指南 {/* #2026-02-27-資料-retention-指南-added */}

- 新增參考頁面：`Data Retention and Storage`，提供本機日誌、媒體快取、本機資料庫保留，以及支援上傳的使用者說明。
- `Info`、`Troubleshooting` 與 `Function and Feature Map` 現在都連結到保留指南，方便更快查找政策。

### 2026-02-27 · POS v1.6.6 · 餐桌檢視和日誌 {/* #2026-02-27-v166-alignment */}

- `Sales Flow`：新增桌台畫面上的 `Floor Plan`／`Table List` 切換行為。
- `Info`：更新日誌流程以符合目前應用程式動作：`Export`、`Upload` 與 `Remove` 所選日誌檔。
- `Info`：釐清本機匯出與雲端上傳的支援路徑預期。

### 2026-02-22 · POS v1.6.5 · 初始設定和日結 {/* #2026-02-22-v165-alignment */}

- `First-Time Initialization`：釐清在設定期間選擇的語言會立即套用，而且整個設定文字都會本地化。
- `Day-end`（`client` 與 `functions`）：釐清所選日期的處理行為，以及已關閉日期的重複日結阻擋。
- `Troubleshooting`：新增 `Day-end has already been processed for the selected day` 的對應說明。

### 2026-02-21 · POS v1.6.4

修正了快速更改訂單時的項目顯示、點選平面圖餐桌時的回應，以及批次更改後庫存清單未更新的問題。

### 2026-02-21 (英文草稿整理)

- 新增 getting-started 指南：`Quick Start (15 mins)`
- 新增 SOP 頁面：`Daily Operations`
- 新增完整功能索引：`Function and Feature Map`
- 新增版本追蹤頁面
- 初始化流程更新為 7 個步驟，含語言選擇
- 新增初始化後的訂單資料同步流程
- 疑難排解已改寫為決策式指引
- 退回／作廢與日結頁面現在包含 `Do / Don't` 原則
- 角色／權限說明已改寫為實用的收銀員與經理邊界
- 截圖對應已與最新提供的畫面對齊
