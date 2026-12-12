---
sidebar_position: 4
title: 结账与付款
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
负责收款的收银员，以及处理特殊付款情况的经理。
:::

## 开始前

- 订单已经可以付款
- 顾客已确认付款方式
- 你已经在结账画面
- 你知道 `设置` -> `System` 是否启用了 `Round For Cash Only`

## 选择合适的付款模式

<Tabs>
  <TabItem value="amount" label="金额（单笔／一般）">
1. 保持在 `金额`。
2. 选择付款方式。
3. 如果看不到该方式，点击 `更多`，再到 `付款方式` 里选择。
4. 如果 `付款方式` 里选项很多，点击 `上一页` 或 `下一页` 翻页。
5. 输入金额，然后点击 `付款`。
6. 确认付款行显示正确。
  </TabItem>
  <TabItem value="split-amount" label="按金额分单">
1. 点击 `按金额分单`。
2. 输入第一笔部分付款与方式。
3. 继续输入剩余付款，直到 `未付` 变成 0。
4. 点击 `付款`。
  </TabItem>
  <TabItem value="deposit" label="订金">
1. 点击 `Deposit`。
2. 选择付款方式与金额。
3. 如有需要，填写 `订金备注`。
4. 点击 `付款`。
  </TabItem>
  <TabItem value="split-item" label="按品项分单">
1. 点击 `按项目分单`。
2. 使用 `>` 或 `全部` 移动物品。
3. 点击 `下一页`。
4. 为每张分拆订单完成付款。
  </TabItem>
</Tabs>

:::tip[按品项分单时可包含未送出品项]
即使订单中仍有尚未送出的行项目，你也可以开始 `按项目分单` 结账。
:::

:::note[仅现金四舍五入行为]
启用 `Round For Cash Only` 时，只有当前付款包含现金，系统才会套用四舍五入。
:::

## 需要备注时

1. 选择你要使用的付款方式。
2. 点击 `已付` 旁边的编辑按钮输入 `付款备注`。
3. 输入备注后，先确认，再完成付款。
4. 对于 `Deposit`，请在点击 `付款` 前先填写 `订金备注`。
5. 完成结账前，确认备注已经保存。

<PosScreen file="client/cl-13-checkout-payment-methods-more.png" width={940} height={710} caption="点按“更多”查看其他付款方式。点按已付金额旁的铅笔可输入付款备注。" />

## 你应该会看到

![Checkout Split By Amount](/img/manual/en/client/cl-14-checkout-split-by-amount.png)
![Checkout Deposit tab](/img/manual/en/client/cl-15-checkout-deposit-tab.png)
![Checkout Split By Item](/img/manual/en/client/cl-16-checkout-split-by-item.png)
- 结账期间如果你更改了折扣或其他项目，`四舍五入` 与总额会同步更新
- `已付` 汇总区会显示可编辑 `付款备注` 的按钮

## 如果出现问题

:::warning[付款似乎卡住]
付款处理期间，不要强制关闭应用。
:::

:::tip[付款失败]
只有在状态明确显示失败或已取消时，才重试一次。如果仍然失败，请按门店政策改用其他方式。
:::

:::note[离开结账后桌台仍被锁定]
先离开结账，再重新打开订单一次。如果桌台仍然锁定，请附上桌号和时间戳，交由经理/管理员处理。
:::

## 何时需要找经理／管理员

- 付款结果不明确，可能有重复扣款风险
- 第三方连结付款无法修改
- 必要付款方式被设定阻挡
