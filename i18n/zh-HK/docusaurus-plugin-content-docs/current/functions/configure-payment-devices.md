---
title: 設定付款裝置
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
在 `裝置` -> `付款設備` 設定付款終端機的經理或授權員工。
:::

## 開始前

- 您已登入並具備裝置設定權限
- 已設定 `POS Code`
- 相關付款方式 / gateway 已在門店設定中啟用

## 步驟

1. 開啟 `裝置`。
2. 開啟 `付款設備` 分頁。
3. 選擇目標裝置列。
4. 按 `Info` 檢查狀態，或按編輯圖示進行設定。
5. 儲存變更並重新檢查狀態。

## 您會看到

- 付款裝置清單和狀態指示
- 每列都有 `Info` 和編輯操作
- 不可用裝置會顯示不可用標記 (`!`)

<PosScreen file="client/cl-34-devices-payments-tab-list.png" width={1056} height={360} caption="選擇需要設定的付款終端機，再點按右側的編輯圖示。" />

## 常見編輯視窗

<Tabs>
  <TabItem value="linkly-eftpos" label="Linkly EFTPOS 終端機">
常見欄位和操作：

- `Environment` (`正式環境` / `沙盒環境`)
- `Username`
- `Password`
- `Pair Code`
- `Pair` / `Unpair`
- `POS Name`、`POS Version`、`POS ID`、`POS Vendor ID`

成功配對後，請儲存設定，並確認裝置仍然可在 `付款設備` 分頁中使用。

<PosScreen file="functions/fn-payment-linkly-terminal-dialog.png" width={1000} height={710} caption="輸入配對資料前，先核對 Linkly 環境。" />

  </TabItem>
  <TabItem value="octopus-v3" label="Octopus V3 讀卡器">
常見欄位包括 `IP 位址`、`連接埠`、`裝置編號`、`API ID`、`API Token` 和 Octopus 開關。

1. 在 `IP 位址` 和 `連接埠` 輸入讀卡器網絡資料。
2. 在 `裝置編號` 輸入 Octopus 讀卡器編號。
3. 輸入 `API ID` 和 `API Token`。
4. 檢查 Octopus 開關。
5. 儲存設定。

:::warning[`裝置編號` 為必填]
Octopus V3 讀卡器設定必須填寫 `裝置編號`、`API ID` 和 `API Token` 後才能儲存。
:::

<PosScreen file="functions/fn-payment-octopus-v3-reader-dialog.png" width={820} height={700} caption="核對讀卡器和 API 識別碼是否與此終端的資料相符。" />

  </TabItem>
  <TabItem value="other-ecr" label="其他付款終端機">
一般視窗通常包括 `連線`、`IP 位址` 和 `連接埠` 等連線設定。

<PosScreen file="functions/fn-payment-generic-device-dialog.png" width={650} height={450} caption="核對付款終端機的 IP 位址和連接埠。" />

  </TabItem>
</Tabs>

## 如果出現問題

:::warning[付款裝置未在 Payments 分頁顯示]
付款裝置是否顯示，可能視已啟用的連結 gateway 而定。
:::

## 何時需要找經理／管理員

- 所需的付款終端機類型不存在
- 設定儲存成功，但裝置仍然不可用
