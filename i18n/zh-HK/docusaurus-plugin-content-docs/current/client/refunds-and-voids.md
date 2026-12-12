---
sidebar_position: 6
title: 退款與作廢
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
處理訂單後更正的更班經理和授權員工。
:::

## 開始前

- 確認目標交易編號
- 確認顧客 / 門店政策
- 了解交易是進行中還是已完成

## 選擇正確操作

<Tabs>
  <TabItem value="void" label="作廢進行中交易">
1. 開啟進行中的訂單。
2. 按功能選單（三點按鈕）。
3. 在 `Select Function` 中按 `Void Txn`。
4. 如果 `Void Txn` 在其他頁，按 `Previous` 或 `Next`。
5. 確認 `Confirm to void the Txn?`。
6. 完成所需的原因選擇。

<PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="在未結訂單選擇作廢操作。確認前先核對訂單編號。" />

<PosScreen file="client/cl-20-void-confirm-dialog.png" width={910} height={350} caption="如開啟的交易有誤，請取消。" />

  </TabItem>
  <TabItem value="return" label="退回已完成交易">
1. 開啟 `Orders Overview`，然後選擇已完成交易。
2. 按 `Return`。
3. 確認 `Confirm to return the Txn?`。
4. 完成退款付款步驟。

<PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="先核對中間的付款記錄和左側訂單，再選擇右側操作。" />

<PosScreen file="client/cl-21-return-confirm-dialog.png" width={910} height={350} caption="核對原本已完成的交易，確認要辦理退貨。" />

  </TabItem>
</Tabs>

## 如果出現問題

:::warning[`Void` 被阻止]
先送出 / 清除尚未處理的修改，再重試。
:::

:::note[`Modify Payment` 限制]
部分第三方連結付款無法完全修改。
如果門店政策要求真正撤銷，請使用 `Return` 流程。
:::

<PosScreen file="client/cl-22-modify-payment-3rdparty-warning.png" width={930} height={350} caption="此提示表示只能更改付款方式的名稱。" />

## 建議與不建議

:::tip[建議]
進行中交易用 `Void`，已完成交易用 `Return`。
:::

:::danger[不建議]
付款狀態不清楚時，不要重複盲目重試。
:::

## 何時需要找經理／管理員

- 高金額或例外退款
- 第三方付款修改限制
- 作廢 / 退回決策與政策衝突

## 相關指南

- [作廢與退回](../functions/void-vs-return)
- [重新開啟訂單](../functions/reopen-order)
- [重印收據](../functions/reprint-receipt)
