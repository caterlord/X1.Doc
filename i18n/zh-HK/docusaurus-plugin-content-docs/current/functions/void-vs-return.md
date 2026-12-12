---
sidebar_position: 5
title: 作廢與退回
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[規則]
使用 `Void` 處理進行中的交易。使用 `Return` 處理已完成的交易。
:::

## 步驟

<Tabs>
  <TabItem value="void" label="作廢">
1. 開啟進行中的訂單。
2. 按功能選單。
3. 在 `Select Function` 中按 `Void Txn`。
4. 如果 `Void Txn` 在其他頁，按 `Previous` 或 `Next`。
5. 確認提示。

<PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="在未結訂單選擇作廢操作。確認前先核對訂單編號。" />

<PosScreen file="client/cl-20-void-confirm-dialog.png" width={910} height={350} caption="如開啟的交易有誤，請取消。" />

  </TabItem>
  <TabItem value="return" label="退回">
1. 開啟已完成交易。
2. 按 `Return`。
3. 確認提示。
4. 完成退款付款流程。

<PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="先核對中間的付款記錄和左側訂單，再選擇右側操作。" />

<PosScreen file="client/cl-21-return-confirm-dialog.png" width={910} height={350} caption="核對原本已完成的交易，確認要辦理退貨。" />

  </TabItem>
</Tabs>

## 如果出現問題

:::warning[操作被阻止]
先清除尚未提交的修改，再重試一次。
:::

## 何時需要找經理／管理員

- 高金額退款 / 作廢
- 第三方連結付款有修改限制
