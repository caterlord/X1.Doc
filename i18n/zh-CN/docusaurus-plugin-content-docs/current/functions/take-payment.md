---
sidebar_position: 4
title: 收款
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
收银员处理结账。
:::

## 开始前

- 订单已准备好可以收款
- 顾客已确认付款方式

## 步骤

<Tabs>
  <TabItem value="amount" label="金额">
1. 点按 `结账`。
2. 保持在 `金额` 页面。
3. 选择付款方式。
4. 输入金额，然后点按 `付款`。

<PosScreen file="client/cl-13-checkout-payment-methods-more.png" width={940} height={710} caption="核对总额，在右侧选择付款方式。金额旁的铅笔可填写付款备注。" />

  </TabItem>
  <TabItem value="split-by-amount" label="按金额分单">
1. 点按 `按金额分单`。
2. 先输入第一笔部分付款。
3. 再输入剩余金额。
4. 点按 `付款`。

<PosScreen file="client/cl-14-checkout-split-by-amount.png" width={940} height={710} caption="确认第一笔付款为 20，尚欠 22，再加入下一笔付款。" />

  </TabItem>
</Tabs>

## 你应该看到什么

- `未付` 金额会正确减少
- 各笔已付金额会按付款方式记录

## 如果出现问题

:::warning[付款失败]
如付款结果不明，请停止操作。切勿重试、改用其他付款方式或另开新单。请经理[核对付款](../client/payment-errors-and-retry.md)。

只有在付款失败或已取消、确认没有扣款，而且店铺允许时，才可重试一次。
:::

## 何时需要找经理／管理员

- 付款结果不清楚
- 付款一直卡住或锁定
