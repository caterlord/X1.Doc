---
title: 設定
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
維護終端設定的管理員級使用者。
:::

## 開始前

- 您已登入並具備設定存取權
- 您了解門店對設定變更的政策
- 您的 POS 使用者群組包含 `POS 設定管理`

## 此畫面用途

使用 `Settings` 維護終端行為、服務模式、語言 / POS 代碼、列印、整合和營運規則。

## 調整點餐版面配置

在店員使用的終端機上，您可以加寬按鈕，讓較長的商品名稱更容易閱讀，也可以讓每頁顯示更多商品。版面只套用至目前終端機的 POS 代碼，不會更改菜單或其他收銀機的設定。

1. 開啟 `設定` → `一般`。
2. 點選 `點餐版面配置` 旁的 `自訂`。

<PosScreen file="client/cl-56-ordering-layout.png" width={1440} height={780} caption="「自訂」右側顯示「自動」時，終端機會依可用空間調整按鈕大小。" />

3. 選取 `分類`、`商品` 或 `配料`。藍框標示正在調整的區域。預覽不會把商品加入訂單。
4. 將 `按鈕寬度` 滑向 `寬`，方便閱讀較長的名稱。滑向 `窄` 可讓每列顯示更多按鈕。
5. 將 `按鈕高度` 滑向 `矮` 可顯示更多列，滑向 `高` 可加高按鈕。
6. 拖曳藍色分隔線，調整各區域的空間。例如，將下方分隔線往上拖，可為配料騰出更多空間。

<PosScreen file="client/cl-57-ordering-layout-editor.png" width={1440} height={780} caption="滑桿每移動一格，每列就會增減一個按鈕，或整區增減一列。圖中的商品區每列有六個按鈕，共四列。" />

7. 核對儲存按鈕上的 POS 代碼。
8. 點選對應此終端機的按鈕，例如 `儲存至 POS01`。狀態會變成 `自訂`。X1 會備份原有的終端機設定，並將版面儲存至雲端。其他尚未儲存的變更不會一起套用。
9. 開啟 `點餐`，確認店員能看清楚名稱並輕鬆點選按鈕。

點選 `復原` 可撤回上一步調整。點選 `取消` 可保留原先儲存的版面。如要恢復自動調整大小，請點選 `恢復自動`，再儲存至此終端機。若無法開啟 `設定`，請洽有設定權限的主管。

## 語言設定

在 `General` 的語言區塊可管理：

- 這部終端的預設 UI 語言
- 每種語言的品項名稱顯示來源（`Main` 或 `Alt`）
- 登入畫面的語言快速切換可用性

:::tip[如何理解 `Main` / `Alt`]
`Main` 和 `Alt` 是來自菜單設定的兩個品項名稱來源。
如果某一個來源對某個品項是空白，POS 會改用另一個可用名稱。
:::

<PosScreen file="client/cl-40-settings-language-configuration-grid.png" width={1240} height={460} caption="逐行設定各語言使用的商品名稱，以及登入時可切換的語言。" />

## 主要分區

<Tabs>
  <TabItem value="general" label="一般">
包括語言設定（`Item Mapping`、`Login Quick Switch`）以及必要代碼（`POS Code`、`Cash Register Code`）。
  </TabItem>
  <TabItem value="operation" label="操作">
包括 `Terminal` 模式，以及訂單 / 付款行為切換和服務流程控制。

<PosScreen file="client/cl-50-settings-operation-clearing-local-transaction-retention.png" width={1240} height={565} caption="儲存前先核對本機交易保留天數。日後增加天數無法還原已刪除的本機紀錄。" />

  </TabItem>
  <TabItem value="system" label="系統">
包括 `Number` 控制，例如 `Rounding Method`、`Decimal Places` 和 `Round For Cash Only`。
  </TabItem>
  <TabItem value="printing" label="列印">
使用 `對應`、`設定` 及 `模板` 指定印表機和列印內容。如 `設定` 分頁有 `列印提醒`，啟用 `在此 POS 接收列印提醒` 後，這部收銀機會顯示其他收銀機的列印問題。
  </TabItem>
  <TabItem value="platforms" label="第三方平台 + ODO">
包括已啟用的第三方整合和 ODO 控制，例如 `Channel Mapping`。
  </TabItem>
  <TabItem value="report" label="報表">
包括報表輸出設定，例如 `Print Qty` 和 `Daily Report Sections`。
  </TabItem>
</Tabs>

## 常見語言操作

<Tabs>
  <TabItem value="set-ui-language" label="設定預設 UI 語言">
1. 按 `Settings` -> `General`。
2. 在語言設定中，選擇要作為預設的語言列。
3. 確認 UI 文字已更新到所選語言。
4. 按 `儲存`。
  </TabItem>
  <TabItem value="item-mapping" label="設定品項名稱對應">
1. 按 `Settings` -> `General`。
2. 在目標語言列中，將 `Item Mapping` 設為 `Main` 或 `Alt`。
3. 按 `Save`。
4. 開啟 `Ordering`，確認品項名稱顯示正常。
  </TabItem>
  <TabItem value="quick-switch" label="設定登入快速切換">
1. 按 `Settings` -> `General`。
2. 為登入畫面需要切換的語言開啟 `Login Quick Switch`。
3. 按 `Save`。
4. 返回登入畫面，確認語言快速切換按鈕有出現。
  </TabItem>
</Tabs>

## 切換終端模式

<PosScreen file="client/cl-46-settings-operation-terminal-mode.png" width={1240} height={565} caption="核對終端模式及「付款後保留餐檯」的設定。" />

<Tabs>
  <TabItem value="restaurant" label="餐廳模式">
1. 按 `Settings` -> `Operation`。
2. 在 `Terminal` 將 `Mode` 設為 `Restaurant`。
3. 按 `Settings` -> `General`。
4. 關閉 `Enable Dine In Auto Open Order`。
5. 關閉 `Enable Takeaway Auto Open Order`。
6. 如果門店使用平面圖桌台檢視，請開啟 `Enable Floor Plan Mode`。
7. 按 `Save`。
8. 返回 `Ordering`，確認員工必須先選桌台或外賣訂單，才能加入品項。
  </TabItem>
  <TabItem value="quick-order" label="快速點餐">
1. 按 `Settings` -> `Operation`。
2. 在 `Terminal` 將 `Mode` 設為 `Quick Order`。
3. 按 `Settings` -> `General`。
4. 開啟 `Enable Dine In Auto Open Order`。
5. 開啟 `Enable Takeaway Auto Open Order`。
6. 如果外賣應優先開啟，請開啟 `Enable Default Takeaway Mode`；如應先開堂食，則保持關閉。
7. 如果您希望 POS 為新 quick order 自動輪換 counter，請開啟 `Enable Dine In Auto Assign Table Code` 和 `Enable Takeaway Auto Assign Table Code`。
8. 按 `Save`。
9. 返回 `Ordering`，確認 POS 會直接開新訂單，而不是先要求員工選桌台。

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="核對收銀機代碼，以及堂食和外賣各自的設定。" />

  </TabItem>
</Tabs>

:::note[相關設定]
只有在對應的自動開單設定開啟後，`Enable Dine In Auto Assign Table Code` 和 `Enable Takeaway Auto Assign Table Code` 才會出現。
:::

:::tip[Quick Order 工具]
在 `More Tools` 的 `Reset Table Counters` 會配合 Quick Order 模式使用，適合使用輪換 quick-order counters 的門店。
:::

## 付款後保留堂食餐檯

當顧客付款後仍要繼續使用餐檯時，啟用此選項。

1. 按 `設定` -> `操作`。
2. 找到 `餐檯` 區塊。
3. 開啟 `付款後保留餐檯`。
4. 按 `儲存`。
5. 完成一張已全額付款的堂食訂單，確認餐檯仍為佔用狀態。
6. 打開已付款訂單查看。如需修改，先確認警告訊息。
7. 修改訂單後，先結清任何新增的未結餘額。
8. 顧客離開時，按 `釋放餐檯`。

只有訂單餘額已完全結清時，才可使用 `釋放餐檯`。如果全額付款後應立即釋放餐檯，請關閉此設定。

<PosScreen file="client/cl-54-settings-keep-table-active-after-payment.png" width={1120} height={655} caption="顧客離座後，點按總額下方的「釋放餐檯」。" />

## 常見四捨五入設定

1. 按 `Settings` -> `System`。
2. 在 `Number` 選擇 `Rounding Method`（`None`、`Round Up`、`Round Down` 或 `Round to Nearest 5 cents`）。
3. 如有顯示 `Decimal Places`，請一併設定。
4. 如果四捨五入只應套用於現金付款，請開啟 `Round For Cash Only`。
5. 按 `Save`。
6. 開啟 `Checkout`，確認現金和非現金付款的總額行為正常。

如果 `Rounding Method` 是 `Round to Nearest 5 cents`，`Decimal Places` 會隱藏。

## 從備份還原設定

還原備份會取代所有終端機設定，包括點餐版面配置。若備份中沒有版面配置，系統會使用`自動`模式。更換終端機時，請使用相同的帳戶、分店和 POS 代碼載入最新儲存的版面配置。

1. 按 `Settings`。
2. 按底部操作列中的 `Restore`。
3. 選擇要套用的備份項目。
4. 確認還原完成。
5. 檢查關鍵設定，然後按 `Save`。

目前版本的還原會涵蓋更多設定範圍，因此還原後請確認以下重點：

- 印表機路由和列印設定
- 顧客顯示器和終端行為設定
- 與整合相關的設定

## 常見列印語言覆寫

1. 按 `Settings` -> `Printing`。
2. 開啟 `Template`。
3. 選擇目標列印模板。
4. 將 `Language` 設為需要的列印語言（或保持 `Follow System`）。
5. 按 `Save`。
6. 列印測試收據 / 單據，確認輸出語言。

## 常見列印模板字體設定

1. 按 `Settings` -> `Printing`。
2. 開啟 `Template`。
3. 選擇目標列印模板。
4. 調整該模板的字體大小列。
5. 使用 `即時預覽` 確認輸出容易閱讀。
6. 按 `Save`。
7. 列印測試收據 / 單據，確認列印結果依照已儲存的字體設定輸出。

目前的模板字體設定包含 `收據 / 清單 / 發票`、`廚房單`、`標籤`、`取餐單`、`部門單`、`點單號單`、`ODO QR Code 單據`、`八達通增值單` 和 `入賬 / 出賬單`。

<PosScreen file="client/cl-53-settings-template-font-profiles.png" width={1240} height={950} caption="先選擇單據，再對照即時預覽調整字體大小。" />

## 設定標籤紙尺寸與自動換行

僅限管理員。請先準備標籤紙尺寸與印表機的網路位址。

1. 開啟 `設定` -> `列印` -> `模板`。
2. 將 `模板` 設為 `標籤`。
3. 按照標籤紙設定 `紙張寬度（毫米）` 和 `紙張高度（毫米）`。新設定預設為 40 × 30 毫米；既有設定保留已儲存的寬度。
4. 將 `標籤間距（毫米）` 設為兩張標籤之間的空隙。預設為 3 毫米；連續紙請設為 0。

   <PosScreen file="client/cl-51-settings-template-label-adaptive-text-size.png" width={1240} height={950} caption="核對標籤紙是否為 40 × 30 毫米、間距是否為 3 毫米，再預覽文字換行效果。" />

5. 點選 `儲存`。
6. 開啟 `裝置`，編輯網路標籤印表機。
7. TSC DA210 或相容的 203 dpi TSPL/TSPL2 印表機請選擇 `TSPL 標籤（203 dpi）`，確認 IP 位址與連接埠後儲存。

   <PosScreen file="functions/fn-printer-label-offset-settings.png" width={940} height={760} caption="核對 TSPL 驅動程式，按需要調整水平或垂直偏移。" />

8. 使用 `測試列印`，印出一張帶邊框的標籤。確認邊框位於紙張內，下一張標籤從間隙後開始。

文字會按紙張寬度自動換行，每個品項的紙張尺寸保持一致。如果文字超出高度，請在同一模板中開啟 `啟用自適應文字大小` 並儲存。系統會先換行，再視高度縮小文字。如果仍有內容被裁切，請使用較大的標籤或減小本文字體。

此驅動程式使用網路列印連線，也可搭配相容的網路列印伺服器。不支援 300 dpi 印表機或直接 USB／藍牙連線。如果標籤跳紙或位置偏移，請確認紙張尺寸與間距，再請管理員校準印表機的間隙感應器。預覽不能確認實際對位。

<PosScreen file="client/cl-label-paper-size-and-tspl.png" width={320} height={240} caption="對照測試樣張，確認四邊框線都印在同一張標籤內。" />

## 常見自動重印標籤設定

1. 按 `設定` -> `列印`。
2. 開啟 `模板`。
3. 選擇需要恢復標籤的列印模板，例如 `廚房單`、`部門單` 或 `點單號單`。
4. 如果廚房或取餐櫃台員工需要識別由 spooler 自動重試列印的輸出，請開啟 `自動重印時顯示「自動重印」標籤`。
5. 如果是顧客可見輸出，而門店不希望列印恢復標籤，請保持關閉。
6. 按 `Save`。
7. 如正在測試印表機恢復情況，請確認自動重試輸出有顯示預期的 `自動重印` 標籤。

## 常見收據自動列印

1. 按 `設定` -> `列印`。
2. 開啟 `設定`。
3. 在 `收據` 中，如果收據應在成功結賬後自動列印，請開啟 `自動列印收據`；如果應由員工手動決定，則關閉。
4. 按 `儲存`。
5. 完成一次正常結賬，確認收據列印符合門店政策。

`自動列印收據` 只控制收據是否自動列印。如果付款方式已設定為開錢箱，即使 `自動列印收據` 關閉，結賬後錢箱仍會打開。

<PosScreen file="client/cl-48-settings-print-auto-print-receipt.png" width={1240} height={950} caption="核對是否自動列印收據，以及收據是否顯示訂單聯絡資料。" />

## 自動列印完整收據複本

當顧客及餐廳各需要一張包含餐點明細的相同收據時，使用此設定。

1. 開啟 `設定` -> `列印` -> `設定`。
2. 在 `收據` 中開啟 `自動列印收據`。
3. 將 `額外列印份數` 設為 `1`，即共印兩張收據。
4. 點選 `儲存`。
5. 完成一次正常結賬，確認印出兩張包含完整餐點明細的相同收據。

各區塊的 `額外列印份數` 獨立設定。預設 `0` 只印原本一張；`1` 共印兩張；`2` 共印三張，最多可額外印 `9` 張。如需複本，請分別設定 `項目清單` 及 `外賣印表機`。原有的啟用開關及項目篩選仍然適用。外賣複本同時支援收據樣式及 `列印為單張廚房單`。

此份數僅適用於自動列印。手動重印收據或項目清單仍只印一張。`列印店存聯` 是獨立功能：店存聯按原有設計不列印餐點明細。如需完整收據複本，請使用 `收據` -> `額外列印份數`。

若看不到 `額外列印份數`，請先使用 `重印收據`，並請經理確認 POS 更新安排。若沒有印出複本，請與經理檢查相應的自動列印開關及印表機設定。將份數改回 `0` 即恢復只印原本一張。

![收據額外列印份數設為 1；項目清單及外賣印表機獨立設定](/img/manual/zh-TW/client/cl-print-extra-copies.png)

## 常見外賣聯絡資料列印

1. 按 `Settings` -> `Printing`。
2. 開啟 `Setting`。
3. 在 `Receipt` 中開啟或關閉 `Show Order Contact On Receipt`。
4. 在 `Kitchen Slip` 中開啟或關閉 `Show Order Contact On Kitchen Output`。
5. 按 `Save`。
6. 列印外賣收據或廚房單，確認聯絡資料只會出現在門店需要的位置。

:::note
如果您需要調整這部分的收據字體大小，請開啟 `Template`，並查看收據字體設定中的 `Customer Contact` 列。
:::

<PosScreen file="client/cl-45-settings-print-order-contact-toggles.png" width={1240} height={950} caption="廚房輸出和收據的聯絡資料開關需分別設定。" />

## 常見日結報表區塊

1. 按 `Settings` -> `Report`。
2. 如果門店需要多於一份列印副本，請設定 `Print Qty`。
3. 在 `Daily Report Sections` 中，按關店時經理需要列印的內容，開啟或關閉 `Summary`、`Cash Movement`、`Sales Breakdown` 和 `Payment Breakdown`。
4. 如需控制各區塊內的項目，請開啟 `Show advanced sections`。
5. 在 `Advanced Sections` 中，開啟或關閉 `Open Amount`、`Pay In`、`Pay Out`、`Cash Difference`、`Close Amount`、`Audit`、`Cashier Summary`、`Department Sales` 或 `Payment Tips` 等項目。
6. 按 `Save`。
7. 執行日結報表，確認只會列印所需區塊。

:::note
只有在對應的上層區塊開啟時，進階區塊切換才會生效。
:::

<PosScreen file="client/cl-49-settings-report-day-end-sections.png" width={1240} height={565} caption="核對日結時的列印份數和報表內容。" />

## 整合和渠道顯示行為

- 在 `Third Party Platform` 中，只會顯示已啟用的整合。
- 在 `ODO` -> `Channel Mapping` 中，只會顯示已對應的渠道。
- 如果終端離線，渠道對應會顯示僅限 online 的提示，而且對應列會不可用。

## 步驟

1. 按 `Settings`。
2. 在左側面板選擇需要的區塊。
3. 更新所需欄位 / 切換。
4. 按 `Save`。
5. 確認變更已套用。

## 您會看到

- `Language Configuration` 網格會顯示 `Item Mapping` 和 `Login Quick Switch`
- `Operation` -> `Terminal` 包含 `Mode`，以及 `Restaurant` 和 `Quick Order`
- `操作` -> `餐檯` 包含 `付款後保留餐檯`
- `General` 包含控制桌台先開還是直接開單流程的自動開單和自動分配設定
- `System` -> `Number` 包含 `Rounding Method`、`Decimal Places`（如有顯示）和 `Round For Cash Only`
- `Printing` 包含 `Mapping`、`Setting` 和 `Template` 分頁
- `Printing` -> `Setting` 包含 `Auto Print Receipt`
- `Printing` -> `Setting` 包含 `Show Order Contact On Receipt` 和 `Show Order Contact On Kitchen Output`
- `Printing` -> `Template` 的收據字體設定包含 `Customer Contact`
- `Printing` -> `Template` 包含 `八達通增值單` 和 `入賬 / 出賬單` 的字體設定
- `列印` -> `模板` 的標籤設定包含 `啟用自適應文字大小`
- `列印` -> `模板` 包含 `自動重印時顯示「自動重印」標籤`
- `Report` 包含 `Print Qty`、`Daily Report Sections` 和 `Show advanced sections`
- `Restore` 操作位於設定底部

## 如果出現問題

:::warning[無法儲存設定]
請檢查必要欄位（`POS Code`、必要代碼）後再重試。
:::

:::warning[`權限不足`]
您的 POS 使用者群組不允許變更設定。請經理／管理員在 HQ `POS Users` 更新群組，或由已授權人員處理變更。
:::

## 何時需要找經理／管理員

- 您沒有更改設定的權限
- 變更可能會影響所有終端 / 門店行為
