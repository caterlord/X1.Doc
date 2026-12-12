---
title: 库存
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
控制售完与限量品项可用性的经理与授权员工。
:::

## 开始前

- 你已经登录
- 你可以从左侧菜单进入 `库存`
- 门市政策允许在 POS 上做库存覆盖

## 这个画面的用途

使用 `库存` 在营业期间管理临时可用状态。

## 主要画面

<Tabs>
  <TabItem value="sold-out" label="售罄">
管理完全不可用的品项。

<PosScreen file="client/cl-30-inventory-sold-out-tab.png" width={460} height={410} caption="恢复供应前，先核对售罄列表。" />

  </TabItem>
  <TabItem value="limited-item" label="限量商品">
管理带有配额／剩余数量控制的品项。

<PosScreen file="client/cl-31-inventory-limited-item-tab.png" width={460} height={410} caption="第一项的配额是 10，剩余 6。" />

  </TabItem>
</Tabs>

## 步骤

1. 点按 `库存`。
2. 选择 `售罄` 或 `限量商品`。
3. 用分类或搜寻找到目标品项。
4. 执行所需动作（`取消`、`编辑`、`重设` 或批次动作）。
5. 确认列表中的状态已更新。

## 你应该会看到

- 品项列表会显示 `名称`、`配额`、`剩余` 等栏位
- 在可用批次操作时，会出现 `全部取消`／`全部重设`

## 如果出现问题

:::warning[品项状态看起来没有变化]
刷新列表，并确认你改的是正确的品项／分类。
:::

## 什么时候要找经理／管理员

- 品项可用状态与厨房／库存记录冲突
- 批次重设／取消会影响很多进行中的订单
