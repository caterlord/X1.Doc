---
sidebar_position: 4
title: 收款
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
负责结账的收银员。
:::

## 开始前

- 订单已经准备好收款
- 客户确认付款方式

## 步骤

<Tabs>
  <TabItem value="amount" label="Amount">
1. 点按 `Checkout`。
2. 保持在 `Amount`。
3. 选择付款方式。
4. 输入金额，然后点按 `Pay`。

<PosScreen file="client/cl-13-checkout-payment-methods-more.png" width={940} height={710} caption="核对总额，在右侧选择付款方式。金额旁的铅笔可填写付款备注。" />

  </TabItem>
  <TabItem value="split-by-amount" label="Split By Amount">
1. 点按 `Split By Amount`。
2. 输入第一笔部分付款。
3. 再输入剩余金额。
4. 点按 `Pay`。

<PosScreen file="client/cl-14-checkout-split-by-amount.png" width={940} height={710} caption="确认第一笔付款为 20，尚欠 22，再加入下一笔付款。" />

  </TabItem>
</Tabs>

## 你应该会看到

- `Unpaid` 金额会正确减少
- 每一笔已付项目都会按方式记录

## 如果出现问题

:::warning[付款失败]
如付款结果不明，请停止操作。切勿重试、改用其他付款方式或另开新单。请经理[核对付款](../client/payment-errors-and-retry.md)。

只有在付款失败或已取消、确认没有扣款，而且店铺允许时，才可重试一次。
:::

## 什么时候要找经理／管理员

- 付款结果不清楚
- 付款卡住或被锁定
