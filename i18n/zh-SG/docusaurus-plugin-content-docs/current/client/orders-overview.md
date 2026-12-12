---
title: 订单总览
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
需要快速找出既有交易的收银员与经理。
:::

## 开始前

- 你已经登录
- 你可以从左侧菜单进入 `订单总览`

## 这个画面的用途

使用 `订单总览` 找出未结、已完成、订金或搜寻到的交易，然后打开目标订单继续处理。

## 主要画面

<Tabs>
  <TabItem value="open" label="未结账">
显示尚未完成的进行中交易。

<PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="打开订单前，先核对餐台、交易编号和总额。" />

  </TabItem>
  <TabItem value="closed" label="已结账">
显示已完成交易，可用来退款、重印或重开。

<PosScreen file="functions/fn-reprint-receipt-select-completed-transaction.png" width={1190} height={370} caption="选择订单前，先核对交易编号和结账时间。" />

  </TabItem>
  <TabItem value="deposit" label="预付">
显示与订金相关的交易。

<PosScreen file="client/cl-59-orders-deposit.png" width={1190} height={370} caption="核对已付订金 20 和订单总额 42。" />

  </TabItem>
  <TabItem value="search" label="搜索">
让你从搜寻对话框里，依支援栏位查询。

<PosScreen file="client/cl-27-orders-overview-search-dialog.png" width={760} height={860} caption="先选日期范围，再按时间或交易状态缩小搜索范围。" />

  </TabItem>
</Tabs>

## 步骤

1. 在左侧菜单点按 `订单总览`。
2. 选择正确页签（`未结账`、`已结账`、`预付` 或 `搜索`）。
3. 需要时使用搜寻／筛选／排序。
4. 点按目标交易。
5. 继续进行所需动作（查看、退款、重开、重印等）。

## 你应该会看到

- 列表会依所选页签／筛选更新
- 点按项目后会打开订单细节，供下一步动作使用

## 如果出现问题

:::warning[找不到交易]
先切换页签（`未结账` vs `已结账`），再用搜寻条件重试。
:::

## 什么时候要找经理／管理员

- 在切换页签与搜寻后，交易还是看不到
- 已完成订单的动作受政策限制
