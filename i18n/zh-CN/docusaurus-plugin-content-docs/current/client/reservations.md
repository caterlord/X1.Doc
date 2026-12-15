---
title: 在 X1 Floor 安排订位入座
---

:::info[适用对象]
负责带位的前场员工和核对账单的收银员。请按门店已启用的功能操作。
:::

## 开始前

- 在 [HQ 订位管理](../hq/store-settings/reservations.md) 或 X1 Floor 处理订位。在 POS 处理堂食订单和收款。
- 用已获授权的邮箱地址登录 X1 Floor。核对门店、营业日期、姓名、时间和人数。
- 向当班经理确认是否已开启 `连接 X1 POS`。如果已关闭，请直接在 POS 处理账单。
- 如已有账单，请先与收银员核对，避免重复开单。

## 安排订位客人入座

1. 在 `The Book` 打开订位。如申请仍待处理，先确认有足够座位再点 `Confirm`。
2. 客人到店后点 `Seat`。如已标记 `Arrived`，请点 `Seat party`。
3. 选择座位足够的空桌。
4. 在 `Confirm seating` 核对客人和桌号，然后点一次 `Seat party`。
5. 确认餐桌已显示该组客人。如客人在等候名单，请在 `Waitlist` 选择客人和餐桌，再点 `Confirm seating`。

![为两位客人标出可用餐桌](/img/manual/en/client/booking-select.png)

*地图上方显示客人姓名和人数。请选择座位足够的高亮餐桌。*

![确认两位客人入座 T4](/img/manual/en/client/booking-seat.png)

*点 `Seat party` 前，核对客人姓名、人数和桌号。*

## 完成后应看到什么

| 情况 | 处理方法 |
|---|---|
| 未连接 POS 或使用拼桌 | 确认 Floor 已显示入座。在 POS 的 `堂食订单` 核对餐桌，有需要再在 POS 开单。 |
| `Waiting for POS…` | 保留原来的请求。开单或换桌前，请收银员核对餐桌。 |
| `POS linked` | 在 POS 核对桌号和客人的账单，继续使用同一张账单下单。 |

入座和开单会分别显示结果。订位如未关联账单，请先向收银员确认没有已开的账单或较早的开单请求。只有页面提供 `Request POS bill` 时才使用此选项。

## 如果出现问题

1. 出现 `POS not synced` 时，请保留客人的入座记录。与收银员核对收银机、连接、门店和桌号。
2. 如看到 `Check POS status`，请点此按钮查询原来的请求。
3. 如确认没有账单，且看到 `Check & retry`，请在**同一条请求**重试。看到 `POS linked` 后再继续。
4. 如已有账单，请停止操作。先请经理核对，避免再开一张账单。

![收银机离线时的入座记录](/img/manual/en/client/booking-pos-offline.png)

*收银员检查收银机期间，餐桌仍显示已入座。*

![POS 确认关联后的订位](/img/manual/en/client/booking-pos-recovered.png)

*POS 确认后，请再次核对桌号。*

## 为已入座客人换桌

1. 如门店允许换桌，点 `Move table` 并选择空桌。
2. 核对新旧桌号，点 `Confirm table move`。
3. 等待确认。如已关联账单，请在 POS 核对账单是否已移至新桌。未收到确认前，请经理检查两桌，避免重复转单。

![确认从 T4 换到 T6](/img/manual/en/client/booking-move.png)

*点 `Confirm table move` 前，核对原桌号和新桌号。*

## 什么时候应找经理

- 如看到 `POS needs review` 或 `Earlier POS request needs attention`，请经理核对实际账单和订位。请勿再次发送请求。
- **仅限经理。** 核对账单和订位后再点 `Mark reviewed`。此操作会记录复核结果，并保留当前的账单和餐桌安排。如看到 `Dismiss request`，必须先确认该请求没有开单、同事也已停止重试，才可忽略。
- 如找不到门店、无法登录或座位数不符，请找经理协助。

## 相关指南

- [订位规则和 X1 Floor 权限](../hq/store-settings/reservations.md)
- [在 POS 换桌](../functions/change-table.md)
- [POS 概览](./overview.md)
