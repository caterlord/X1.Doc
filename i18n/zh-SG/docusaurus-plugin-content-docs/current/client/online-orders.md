---
title: 在线订单
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
处理市场／线上渠道与取餐订单状态的员工。
:::

## 开始前

- 你已经登录
- 你的门市已启用线上渠道整合

## 这个画面的用途

`在线订单` 用来监看线上订单状态，并处理取餐流程动作。

## 主要画面

<Tabs>
  <TabItem value="server" label="服务器">
显示服务器连线与订单处理计数／状态（`待处理`、`处理中`、`已完成`、`错误`、`信息`）。

<PosScreen file="client/cl-28-online-orders-server-tab.png" width={1350} height={735} caption="查看最新收到的订单状态和时间。" />

  </TabItem>
  <TabItem value="pickup" label="取餐">
显示取餐订单与动作按钮，例如 `查看`、`拒绝`、`接受`、`备餐`、`取餐` 和 `创建`。

<PosScreen file="client/cl-29-online-orders-pickup-actions.png" width={1350} height={735} caption="核对订单编号，再用同一行右侧的按钮处理订单。" />

  </TabItem>
</Tabs>

## 步骤

1. 在左侧菜单点按 `在线订单`。
2. 选择 `服务器` 或 `取餐`。
3. 检查当前订单状态。
4. 打开目标订单并执行需要的动作（`接受`、`备餐`、`取餐` 等）。
5. 完成动作后确认列表状态更新。

## 你应该会看到

- 顶部的 `服务器` 与 `取餐` 页签
- 状态与列表会依当前页签刷新

## 如果出现问题

:::warning[状态没有更新]
先刷新一次，检查网络，然后再重试动作。
:::

## 什么时候要找经理／管理员

- 重试后订单仍卡在同一种状态
- 预期订单缺少渠道／取餐动作
- 需要门市政策决定是否拒绝／取消处理
