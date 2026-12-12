---
sidebar_position: 1
title: 快速上手（15 分钟）
---

import PosScreen from '@site/src/components/PosScreen';

适用于使用已启用收银机的收银员。请备妥自己的 PIN，并确认需要授权时有经理在场。[首次设置](./first-time-initialization.md)需另预留时间。

**请在纸上或培训环境练习。** 正式营业的收银机只可输入真实订单。送单可能通知厨房备餐，收款可能会向顾客扣款。

## 1. 检查收银机

1. 核对登录画面上的店名。如不正确，先停止操作。

   <PosScreen file="getting-started/gs-10-login-quick-language-switch.png" width={1050} height={745} caption="输入 PIN 前，先核对右上方的店铺名称。" />

2. 如需打卡，打开考勤选单，点按 `上班打卡`。按提示取得授权后输入员工代码，核对姓名和时间。
3. 输入自己的 PIN，点按 `登录`。
4. 打开 `设备` → `打印机`，在准备使用的打印机上执行 `测试打印`。

**准备就绪的标准**是指定打印机印出清晰的单据。没有出纸时，[检查打印队列和连接](../functions/manage-printers.md)。无法登录时，[检查登录方式](./access-and-navigation.md)。

## 2. 接受订单

假设 A02 的顾客点了一杯单价 42 的饮品，要求去冰。

1. 打开 `点餐`，选择 `堂食` 和 A02。外卖订单则选 `外卖`。若收银机自动开单，加入商品前先核对订单类型和编号。
2. 选择饮品。如有冰量选项，选择去冰，并完成其他必选项目。
3. 与顾客核对商品、数量、特别要求和总额。如价格有差异，先检查商品和加配项目，再请经理协助。
4. 如需厨房立即备餐，点按 `发送`。即时收款可打开 `结账`。稍后才收款时，请先[找回原订单](../client/orders-overview.md)。

[查看点餐画面](../client/sales-flow.md) · [更正餐台](../functions/change-table.md)

<PosScreen file="client/cl-41-order-item-name-language-mapping.png" width={1120} height={655} caption="在 A02 餐台结账前，核对左侧饮品及去冰备注。" />

## 3. 收取款项

1. 核对画面上调整后的应付总额。此例的总额为 42。
2. 一人付款时使用 `金额`，选择顾客指定的付款方式。如未显示，点按 `更多`。
3. 输入实收金额。此例若刚好收足，输入 42。
4. 点按一次 `付款`。按照付款终端的提示操作，等待 POS 完成处理。
5. 确认订单已完成且没有未付余额，再核对收据编号和金额。

**没有收据？** 如交易已完成，可[重印收据](../functions/reprint-receipt.md)。若结果不明，请先[核对付款](../client/payment-errors-and-retry.md)，切勿再次收款。

<PosScreen file="getting-started/gs-13-first-payment.png" width={940} height={710} caption="A02 合计 42。在右方选择付款方式，核对金额后再点击绿色按钮。" />

## 4. 找回这笔交易

打开 `订单总览` → `已结账`，核对交易编号、时间和总额。找不到时，使用 `搜索` 并检查日期范围。清单没有显示交易，并不足以判断付款失败。

<PosScreen file="getting-started/gs-14-first-sale-closed.png" width={1190} height={370} caption="在已结账清单找到 A02 和交易 T1002。核对总额与实收的 42 是否相符。" />

接下来可查看[分单及订金](../client/checkout-and-payments.md)，或使用[当班工作清单](../client/daily-operations.md)。
