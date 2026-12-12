---
title: 订单总览
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
需要快速查找现有交易的收银员和经理。
:::

## 开始前

- 你已经登录
- 你可以从左侧菜单进入 `订单总览`

## 这个页面的用途

使用 `订单总览` 查找未结账、已完成、预付或搜索到的交易，然后打开目标订单继续操作。

## 主要视图

<Tabs>
  <TabItem value="open" label="未结账">
显示尚未完成的进行中交易。

<PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="打开订单前，先核对餐台、交易编号和总额。" />

  </TabItem>
  <TabItem value="closed" label="已结账">
显示已完成交易，用于退回 / 重印 / 重开流程。

<PosScreen file="functions/fn-reprint-receipt-select-completed-transaction.png" width={1190} height={370} caption="选择订单前，先核对交易编号和结账时间。" />

  </TabItem>
  <TabItem value="deposit" label="预付">
显示与订金相关的交易。

<PosScreen file="client/cl-59-orders-deposit.png" width={1190} height={370} caption="核对已付订金 20 和订单总额 42。" />

  </TabItem>
  <TabItem value="search" label="搜索">
允许你在搜索对话框中按支持的字段查找。

<PosScreen file="client/cl-27-orders-overview-search-dialog.png" width={760} height={860} caption="先选日期范围，再按时间或交易状态缩小搜索范围。" />

  </TabItem>
</Tabs>

## 步骤

1. 在左侧菜单点击 `订单总览`。
2. 选择正确的选项卡（`未结账`、`已结账`、`预付` 或 `搜索`）。
3. 需要时使用搜索 / 筛选 / 排序。
4. 点击目标交易。
5. 继续执行所需操作（查看、退回、重开、重印等）。

## 你应该会看到

- 列表会根据所选选项卡 / 筛选条件更新
- 点击项目后会打开订单详情，供下一步操作使用

## 出现问题时

:::warning[找不到交易]
先切换选项卡（`未结账` vs `已结账`），再用搜索条件重试。
:::

## 何时找经理/管理员

- 在切换选项卡和搜索后仍然找不到交易
- 已完成订单的操作受到制度限制
