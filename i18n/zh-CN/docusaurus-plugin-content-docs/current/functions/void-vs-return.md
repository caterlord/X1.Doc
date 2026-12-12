---
sidebar_position: 5
title: 作废与退回
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[规则]
`作废` 用于处理中交易。`退回` 用于已完成交易。
:::

## 步骤

<Tabs>
  <TabItem value="void" label="作废">
1. 打开处理中订单。
2. 点按功能菜单。
3. 在 `选择功能` 中点按 `取消交易`。
4. 如果 `取消交易` 在另一页，点按 `上一页` 或 `下一页`。
5. 确认提示。

<PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="在未结订单选择作废操作。确认前先核对订单编号。" />

<PosScreen file="client/cl-20-void-confirm-dialog.png" width={910} height={350} caption="如开启的交易有误，请取消。" />

  </TabItem>
  <TabItem value="return" label="退回">
1. 打开已完成交易。
2. 点按 `退回`。
3. 确认提示。
4. 完成退款付款流程。

<PosScreen file="client/cl-19-completed-order-actions.png" width={1100} height={580} caption="先核对中间的付款记录和左侧订单，再选择右侧操作。" />

<PosScreen file="client/cl-21-return-confirm-dialog.png" width={910} height={350} caption="核对原本已完成的交易，确认要办理退货。" />

  </TabItem>
</Tabs>

## 如果出现问题

:::warning[操作被阻止]
清除未保存的编辑后再重试一次。
:::

## 何时需要找经理／管理员

- 高金额退款/作废
- 第三方关联付款限制
