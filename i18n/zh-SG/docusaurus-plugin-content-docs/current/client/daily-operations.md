---
sidebar_position: 2
title: 日常作业 SOP
---

import PosScreen from '@site/src/components/PosScreen';

适用于收银员和当班经理。请在[已启用](../getting-started/first-time-initialization.md)的收银机使用此清单。新员工可先看[第一笔交易范例](../getting-started/quick-start-15-mins.md)。

## 开店检查

1. 核对店名和营业日期。如有错误，先停止操作，请经理检查[营业时段](../hq/store-settings/workday-schedule.md)和收银机所属门店。
2. [按需要打卡，再用自己的 PIN 登录](./start-shift.md)。
3. 查看[设备警示](./devices.md)。试印后确认是哪台打印机出纸，并检查准备使用的付款终端。
4. 打开 `点餐`。核对餐台或订单类型，再找一件熟悉的商品确认价格。缺少商品时先向经理反映。

**开始接单前**，确认员工能找到正确菜单并使用所需设备。无需建立真实交易来测试收银机。

<PosScreen file="client/cl-52-devices-alert-badges.png" width={1160} height={940} caption="红色标记表示有设备需要处理。营业前先开启有标记的分页。" />

## 营业期间

- [接受订单](./sales-flow.md)，送单前向顾客覆述特别要求。
- 按编号[跟进取餐订单](./online-orders.md)，或核对客人和时间后[在 X1 Floor 安排订位入座](./reservations.md)。
- 商品用完时[更新供应状态](./inventory.md)。先确认是全部售罄还是只剩少量。
- [收取款项](./checkout-and-payments.md)。如结果不明，指定一人[核对付款](./payment-errors-and-retry.md)，并通知其他收银员暂停处理该订单。

## 交班时保留营业日

1. 暂停在本机建立新交易，等待处理中的付款结束。
2. 与接班同事打开 `订单总览` → `未结账`。逐一核对未完成订单的餐台或取餐信息，确认由谁跟进。

   <PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="交接未结订单前，核对餐台、交易编号和总额。" />

3. 交代待授权事项、打印机问题和仍在核对的付款。记下下一步和负责人。
4. 确认本机没有处理中的结账后[登出](../getting-started/access-and-navigation.md)。接班同事须用自己的 PIN 登录。

**交班范例** — A02，交易 1042，18:10，金额 42。付款终端已批准，POS 结果未明。由 Sam 跟进，请勿再次收款。

## 结束营业日

**仅限经理。** 核对同一营业日的付款、[钱箱收支](../functions/pay-in-pay-out.md)和[报表](./reports.md)。查清差额后才[执行日结](./end-of-day.md)。若下一班继续营业，完成交班即可。

[按问题查找解决方法](../reference/troubleshooting.md) · [POS 画面指南](./overview.md)
