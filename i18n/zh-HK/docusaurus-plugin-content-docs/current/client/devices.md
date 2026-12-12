---
title: 裝置
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
檢查印表機和已連接裝置的收銀員和經理。
:::

## 開始前

- 您已登入
- 裝置硬件已開機並連接

## 此畫面用途

使用 `裝置` 檢查連線狀況、維持裝置設定，並在日常營運期間留意裝置警示。

:::note[範圍界線]
`裝置` 只用於硬件和連線設定（印表機 / 付款 / 輸入 / X1 產品）。
如需現金控制和日結，請使用 `更多工具`。
:::

## 主要分頁

- `印表機`
- `付款設備`
- `輸入設備`
- `X1 產品`

`裝置` 或某個分頁出現數字標記，表示一部或多部裝置需要處理。先開啟相關分頁並檢查裝置列上的標記，再返回營運。

<PosScreen file="client/cl-52-devices-alert-badges.png" width={1160} height={940} caption="按紅色提示找到需要處理的分頁。此例有一部自助機離線。" />

## 如何使用各分頁

<Tabs>
  <TabItem value="printer" label="印表機">
此分頁用於印表機生命週期和佇列操作：

`新增印表機`、`資訊`、`測試列印`、編輯印表機、`管理列印佇列`，以及移除印表機。編輯印表機包含進階輸出設定，例如列印縮放、走紙行數，以及針式列印密度 / 顏色。`管理列印佇列` 會顯示 `佇列`、`歷史` 和 `需要處理`；如需在重試前檢查列印結果，請開啟工作的 `開啟列印預覽`。

由 HQ 管理的印表機會顯示 `HQ` 標記。如果印表機已存在於 HQ，但尚未在此 POS 設定，裝置列會顯示 `尚未設定`；請先編輯該列並填寫本機連線資料，再測試列印。列印佇列有錯誤工作時，裝置列也會顯示 `1 error` 或 `3 errors` 等錯誤數量標記。

<PosScreen file="functions/fn-printer-status-badges.png" width={1040} height={425} caption="Kitchen 01 尚未在本機設定，Receipt 01 有一項列印工作失敗。" />

  </TabItem>
  <TabItem value="payments" label="付款設備">
此分頁用於付款終端機狀態 / 設定：

`資訊`、編輯付款裝置設定（包括 Linkly EFTPOS 終端機配對 / 設定及 Octopus V3 `裝置編號`），以及裝置未準備好時的 `需要設定` 標記。

<PosScreen file="client/cl-34-devices-payments-tab-list.png" width={1056} height={360} caption="選擇需要設定的付款終端機，再點按右側的編輯圖示。" />

  </TabItem>
  <TabItem value="input" label="輸入設備">
此分頁用於掃描器 / 輸入設定：

`資訊`、編輯輸入裝置設定（例如條碼 / QR 掃描器的掃描輸入來源）、USB/藍牙掃描器測試欄位、相機備用，以及裝置未準備好時的 `需要設定` 標記。

<PosScreen file="client/cl-35-devices-input-devices-tab-list.png" width={1056} height={360} caption="點按掃描器旁的鉛筆，變更輸入來源。" />

  </TabItem>
  <TabItem value="x1" label="X1 產品">
此分頁用於面向顧客 / 配對的產品：

`資訊`、編輯 X1 產品設定，以及顧客顯示器主機、取餐顯示器配對、express kiosk 配對流程，和產品需要設定時的 `需要設定` 標記。

<PosScreen file="client/cl-36-devices-x1-products-tab-list.png" width={1056} height={740} caption="配對新裝置前，先核對已連線的顯示器和自助機。" />

  </TabItem>
</Tabs>

## 一般步驟

1. 從左側選單按 `裝置`。
2. 選擇您需要的分頁。
3. 先檢查任何數字標記或裝置列標記。
4. 如需快速診斷，按 `資訊`。
5. 執行該分頁需要的操作（測試列印 / 編輯 / 配對 / spooler）。
6. 返回營運前先確認狀態。

## 您會看到

- 裝置項目和狀態指示
- 列印失敗工作、HQ 管理印表機或需要設定裝置的標記
- 維護操作（例如印表機測試 / 資訊）

![裝置 印表機 tab](/img/manual/en/client/cl-01-devices-printer-tab.png)
![印表機 Info 狀態 dialog](/img/manual/en/client/cl-02-devices-printer-info-status.png)
![Test 列印 結果](/img/manual/en/client/cl-03-devices-test-print-result.png)

## 如果出現問題

:::warning[`需要收銀機代碼`]
請開啟 `設定` -> `一般`，填寫 `POS Code`，按 `儲存`，然後重試。
:::

## 何時需要找經理／管理員

- 您無法編輯需要的裝置設定
- 本地檢查後仍然反覆測試失敗
- 裝置專用的配對 / 設定不清楚

## 相關指南

- [開班](./start-shift)
- [管理印表機](../functions/manage-printers)
- [設定付款裝置](../functions/configure-payment-devices)
- [設定輸入裝置](../functions/configure-input-devices)
- [設定 X1 產品](../functions/configure-x1-products)
