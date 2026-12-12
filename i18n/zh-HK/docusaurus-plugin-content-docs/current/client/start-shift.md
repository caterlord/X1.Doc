---
sidebar_position: 2
title: 開班
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
在接第一張訂單前準備終端的收銀員和班次經理。
:::

## 開始前

- 終端已開機並連線
- 您已備妥登入 PIN 碼
- 至少有一部印表機可供使用

## 步驟

1. 輸入您的 PIN，然後按 `登入`。
2. 從左側選單開啟 `裝置`。
3. 前往 `印表機` 分頁。
4. 在已啟用的印表機上按 `測試列印`。
5. 確認沒有 `需要收銀機代碼` 警告。
6. 返回 `點餐`。

<Tabs>
  <TabItem value="with-roster" label="有出勤">
1. 在登入畫面按 `出勤`。
2. 按 `上班打卡`。
3. 繼續正常登入。
  </TabItem>
  <TabItem value="without-roster" label="沒有出勤">
1. 如果沒有顯示 `出勤`，請直接繼續正常登入。
2. 不需要額外操作。
  </TabItem>
</Tabs>

## 您會看到

- `裝置` 頁面會開啟，印表機狀態正常
- 會出現 `Test print sent ... successfully` 訊息
- `點餐` 頁面會正常載入堂食 / 訂單畫面

![裝置 印表機 tab](/img/manual/en/client/cl-01-devices-printer-tab.png)
![Add 印表機 dialog](/img/manual/en/client/miss_3_device_printer_add.png)
![印表機 added successfully](/img/manual/en/client/miss_4_device_printer_add_completed.png)
![印表機 Info 狀態 dialog](/img/manual/en/client/cl-02-devices-printer-info-status.png)
![Test 列印 結果](/img/manual/en/client/cl-03-devices-test-print-result.png)

## 如果出現問題

:::warning[`需要收銀機代碼`]
請前往 `設定` -> `一般`，填寫 `收銀機代碼`，然後按 `儲存`。
:::

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="如果印表機清單提示需要收銀機代碼，先檢查本機設定。" />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="輸入分配給本機的收銀機代碼，再儲存設定。" />

:::note[印表機未準備好]
先檢查紙張 / 上蓋 / 網絡，再重試 `測試列印`。
:::

## 何時需要找經理／管理員

- 您無法編輯設定（`收銀機代碼`、系統欄位）
- 印表機在本地檢查後仍然失敗
- 登入 / 訂閱警告阻止開班
