---
sidebar_position: 7
title: 代收 / 代支
---

import PosScreen from '@site/src/components/PosScreen';

:::info[適用對象]
在服務期間記錄錢箱進出款的收銀員和更班經理。
`Manager only`：有些門店會按角色和權限限制 `代收 / 代支`。
:::

## 開始前

- 請先確認您已登入。
- 請先確認目前有營業時段。
- 請先確認門店已設定代收 / 代支原因。

## 步驟

1. 按 `更多工具`。

   <PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="按需要選擇工具。可用的功能視收銀機設定而定。" />

2. 按 `代收 / 代支`。

   <PosScreen file="functions/fn-pay-in-out-dialog.png" width={990} height={710} caption="記錄代收或代支前，先查看錢箱紀錄。" />

3. 按 `代收` 或 `代支`。
4. 在 `請選擇代收原因` 或 `請選擇代支原因` 選擇原因。
5. 在出現 `請輸入金額` 時輸入金額。

   <PosScreen file="functions/fn-pay-in-out-confirm-record.png" width={920} height={345} caption="確認前先核對是代收還是代支，以及金額是否正確。" />

6. 檢查 `確認儲存此記錄？`，然後按 `確定`。

## 您會看到

- 新紀錄會出現在 `代收 / 代支` 清單，並更新 `Reason`、`Amount`、`User` 和 `Time`。
- 如果門店已啟用單據列印，系統會列印代收 / 代支單。

## 如果出現問題

- 如果看到 `目前沒有營業時段，請稍後再試。`，請先查看日結狀態。
- 如果看到 `沒有可用的代收原因` 或 `沒有可用的代支原因`，代表原因設定尚未建立。
- 如果看到 `金額必須大於 0`，請輸入正數金額。
- 如果看到 `無法儲存代收 / 代支記錄`，請先確認網絡，再重試一次，之後交由經理／管理員處理。

## 何時需要找經理／管理員

- 您因角色限制而無法進入 `代收 / 代支`。
- 原因清單遺失或不正確。
- 儲存重複失敗，或列印單據與記錄金額不符。
