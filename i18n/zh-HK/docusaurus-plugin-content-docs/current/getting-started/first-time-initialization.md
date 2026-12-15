---
sidebar_position: 1
title: 首次初始化
---

import PosScreen from '@site/src/components/PosScreen';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
店舖經理或設定人員，負責為終端機完成首次啟用。
:::

## 開始前

- 穩定的網路連線
- HQ 登入資料，或從[我的訂閱](../hq/marketplace/my-subscriptions.md)取得的裝置配對碼
- HQ 中已正確指派品牌與店舖
- 已為選定的產品類型啟用訂閱
- 在選擇其他語言前，系統預設為 `English`

## 步驟

1. 在 `選擇語言` 選擇 `English`、`繁體中文` 或 `简体中文`，然後點選 `下一頁`。

   ![Step 1 - 選擇 語言](/img/manual/en/getting-started/miss_0_select_language.png)

   **使用配對碼時**，如畫面顯示 `使用配對碼配對`，請點選此選項，並按照[平板配對指南](../hq/marketplace/my-subscriptions.md)操作。配對碼會指定品牌和店舖，配對後請繼續第 4 步。

2. 在 `登入 HQ` 輸入登入資料，然後點選 `下一頁`。

   ![登入 HQ](/img/manual/en/getting-started/initialize-step1-hq-login.png)

3. 在 `選擇品牌和店舖` 選擇品牌與店舖，然後點選 `下一頁`。

   ![選擇品牌和店舖](/img/manual/en/getting-started/gs-02-initialize-step2-brand-shop.png)

4. 在「`選擇產品類型`」點選這部裝置的卡片。設定收銀機時，請選擇 `POS`。

   確認卡片出現藍框和勾號後，點選 `下一頁`。

   <PosScreen file="getting-started/gs-03-initialize-step3-product-type.png" width={1024} height={768} caption="POS 卡片以平板顯示餐牌和訂單。" />

5. 只有選擇 `POS` 才會看到「`選擇模式`」。店舖的主要收銀機請保留預設的 `主機`。如果這部平板要連接現有主機，請選擇 `分機`。

   點選 `下一頁`。其他產品類型會直接進入「`檢查你的設定`」。

   <PosScreen file="getting-started/gs-step5-select-mode.png" width={1024} height={768} caption="預設已選取主機。圖中較亮的平板代表這部裝置的角色。" />

6. 在 `檢查你的設定` 檢查資料後，點選 `Activate`。

   ![員工 POS 設定畫面顯示建議的收銀機代碼（英文介面）。](/img/manual/en/getting-started/initialize-staff-pos-code.png)

   ![顯示裝置設定畫面顯示建議的裝置名稱（英文介面）。](/img/manual/en/getting-started/initialize-device-name.png)

7. 在 `正在下載設定` 等待所有設定項目完成。

   ![Step 7 - 下載您的設定](/img/manual/en/getting-started/gs-05-initialize-step6-downloading.png)

### 檢查終端機或裝置名稱

- 員工 POS 需檢查`收銀機代碼`。新收銀機可使用建議的代碼，也可輸入專用代碼。之後可在`設定` → `一般`中變更。代碼會顯示在附近裝置清單，並用於新的日誌和部分交易記錄。
- 顯示裝置或其他配套裝置需檢查`裝置名稱`。可保留建議名稱，也可輸入員工在配對時容易辨識的名稱。

需要配對或變更顯示裝置名稱時，請參閱[設定 X1 產品](../functions/configure-x1-products)。

:::tip[設定期間的語言行為]
您在初始化時選擇的語言會立即套用到精靈畫面，包括步驟標題與按鈕文字。
:::

## 後續設定

新的 Android 收銀機必須完成首次同步，員工才能登入。如果下載中斷，請重新連線至網絡，然後再點選 `同步` 以繼續設定。如有提示，請選擇要下載過去幾天的訂單資料。

<Tabs>
  <TabItem value="no-sync" label="未出現同步提示">
1. 終端機會回到一般登入流程。
2. 工作人員可以登入並開班。
  </TabItem>
  <TabItem value="sync-required" label="出現同步提示">
1. 選擇同步天數（`1`、`3`、`5` 或 `7`）。
2. 點選 `同步`。
3. 點選 `完成。點擊登入`。

![訂單 資料 同步 提示](/img/manual/en/getting-started/miss_2_sales_data_sync.png)
![訂單 資料 同步 完成](/img/manual/en/getting-started/miss_1_sales_data_sync_complete.png)
  </TabItem>
</Tabs>

## 如發生問題

:::warning[`沒有可用訂閱`]
停止設定。請先請經理／管理員在 HQ 確認店舖訂閱可用，再繼續。他們應檢查店舖是否有可用的 X1 POS 席位、舊終端是否仍佔用席位，以及最近刪除的 POS 店舖設定是否已正確釋放席位。回報問題時，請提供這個畫面，讓對方看見正確的設定狀態。
:::

<PosScreen file="getting-started/gs-10-initialize-no-available-subscription.png" width={1024} height={768} caption="出現「沒有可用訂閱」時，無法點選「下一頁」。" />

:::warning[Cannot continue 從 `登入 HQ`]
檢查 HQ 登入資料與網路連線，然後重試。
:::

:::note[設定語言顯示不正確]
返回 `選擇語言`，重新選擇語言後再繼續。
:::

:::note[下載步驟卡住]
只有在某個設定項目失敗時才使用 `Retry`。只有在需要完整重新開始時才使用 `Reset`。
:::

## 何時要找經理／管理員

- HQ 帳號或店舖指派不正確
- 您看到 `沒有可用訂閱`
- 清楚重試後仍無法完成設定
