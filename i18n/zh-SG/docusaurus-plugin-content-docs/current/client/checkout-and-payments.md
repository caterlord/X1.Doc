---
sidebar_position: 4
title: 结账与收款
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
负责收款的收银员，以及处理特殊付款情况的经理。
:::

## 开始前

- 订单已经可以收款
- 客户已确认付款方式
- 你已经在结账画面
- 你知道 `设置` -> `System` 是否启用了 `Round For Cash Only`

## 选择正确的付款模式

以总额 42 的订单为例，先询问客人如何付款。

- 一人付 42 → `金额`。
- 两人分别付 20 和 22 → `按金额分单`。收到第一笔款项后，先确认 `未付` 显示 22，再收下一笔。
- 各自支付自己的餐点 → `按项目分单`。先确认共用餐点由谁支付。
- 客人预付款项 → `订金`。先核对余额，再确认是否已付清。

<Tabs>
  <TabItem value="amount" label="Amount（单笔／一般）">
1. 保持在 `金额`。
2. 选择付款方式。
3. 如果看不到该方式，点按 `更多`，再到 `付款方式` 选择。
4. 如果 `付款方式` 有很多选项，点按 `上一页` 或 `下一页` 翻页。
5. 输入金额，然后点按 `付款`。
6. 确认付款行显示正确。

<PosScreen file="client/cl-13-checkout-payment-methods-more.png" width={940} height={710} caption="核对总额，在右侧选择付款方式。金额旁的铅笔可填写付款备注。" />

  </TabItem>
  <TabItem value="split-amount" label="Split By Amount">
1. 点按 `按金额分单`。
2. 输入第一笔部分付款与方式。
3. 继续输入剩余付款，直到 `未付` 变成零。
4. 点按 `付款`。

<PosScreen file="client/cl-14-checkout-split-by-amount.png" width={940} height={710} caption="确认第一笔付款为 20，尚欠 22，再加入下一笔付款。" />

  </TabItem>
  <TabItem value="deposit" label="Deposit">
1. 点按 `Deposit`。
2. 选择方式与金额。
3. 如果需要，填入 `订金备注`。
4. 点按 `付款`。

<PosScreen file="client/cl-15-checkout-deposit-tab.png" width={940} height={710} caption="预收款项时使用订金分页。如有需要，可在左下方加入备注。" />

  </TabItem>
  <TabItem value="split-item" label="Split By Item">
1. 点按 `按项目分单`。
2. 用 `>` 或 `全部` 移动物品。
3. 点按 `下一页`。
4. 为每张分拆订单完成付款。

<PosScreen file="client/cl-16-checkout-split-by-item.png" width={940} height={710} caption="选择左侧餐点，用箭头移动。继续前先核对右侧清单。" />

  </TabItem>
</Tabs>

:::tip[有未送出品项时也可使用 Split By Item]
即使订单里还有尚未送出的行项目，你仍然可以开始 `按项目分单` 结账。
:::

:::note[仅现金四舍五入行为]
启用 `Round For Cash Only` 时，只有当前付款包含现金才会套用四舍五入。
:::

## 需要备注时

1. 选择你要用的付款方式。
2. 点按 `已付` 旁边的编辑按钮输入 `付款备注`。
3. 输入备注后，先确认，再完成付款。
4. 对于 `Deposit`，请在点按 `付款` 前先输入 `订金备注`。
5. 完成结账前，确认备注已经保存。

## 你应该会看到

- 当你在结账时更改折扣或其他项目，`四舍五入` 与总额会同步更新
- `已付` 汇总区会显示编辑按钮，可输入 `付款备注`

## 如果出现问题

:::warning[付款看起来卡住了]
在付款处理期间，不要强制关闭应用。
:::

:::tip[付款失败]
如付款结果不明，请停止操作。切勿重试、改用其他付款方式或另开新单。请经理[核对付款](../client/payment-errors-and-retry.md)。

只有在付款失败或已取消、确认没有扣款，而且店铺允许时，才可重试一次。
:::

:::note[离开结账后桌台仍锁定]
先离开结账，再重新打开订单一次。如果桌台还是锁定，请带着桌号与时间戳向经理/管理员回报。
:::

## 什么时候要找经理／管理员

- 付款结果不清楚，可能有重复扣款风险
- 需要修改第三方连结付款，但系统不允许
- 必要的付款方式因设定而被阻挡
