---
sidebar_position: 7
title: 日结
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[仅限经理]
日结无法撤销。更换收银员时，请按[交班清单](../client/daily-operations.md)交接。只要有一笔付款结果不明，请暂停日结。
:::

## 日结前核对

1. 打开 `订单总览` → `未结账`，与收银员逐单核对。先处理未结订单和[结果不明的付款](./payment-errors-and-retry.md)。
2. 核对[现金存入和支出](../functions/pay-in-pay-out.md)。以备用金加上现金销售及其他存入款项，减去现金退款及支出，与钱箱实际金额比较。有差额时先查明原因。
3. 将电子付款与付款服务商同一时段的总额比较。如有差额，记录差额并逐笔核对。
4. 检查[打印机](../functions/manage-printers.md)及 `设置` → `报表` → `日报表打印部分`。需要时使用 `显示进阶部分`。

<PosScreen file="client/cl-49-settings-report-day-end-sections.png" width={1240} height={565} caption="日结前先确认报表包含所需的区段。" />

## 结算正确的营业日

打开 `更多工具` → `日结`。

<PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="按需要选择工具。可用的功能视收银机设置而定。" />

- `当前日结` 会结算画面显示的待结营业时段。请按[店铺营业时间](../hq/store-settings/workday-schedule.md)核对开始和结束时间。凌晨打烊时，可能仍属前一个营业日。
- `选定日期日结` 会结算所选营业日。只在确认哪一天尚未日结后才选用，营业额会记入该日。

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="先核对左方待结时段，再决定是否需要使用右方的日期选择器。" />

<PosScreen file="client/cl-25-day-end-warning.png" width={920} height={400} caption="这是最后取消机会。核对营业时段后才确认。" />

阅读警告。确认时段正确且已完成所有检查，才确认一次。等候画面显示 `日结完成`。日结成功后，POS 会自动登出。

## 核对日结结果

重新登录，打开 `报表` → `销售报表`，查看同一营业时段。核对日期和总额，将报表与现金盘点记录和付款终端总额一同保存。

- **未结订单阻止日结。** 在[订单总览](./orders-overview.md)找到订单，先向收银员查证。切勿为了消除警告而作废真实交易。
- **没有待结营业日或该日已日结。** 核对原有报表和营业时间。系统会阻止重复日结，切勿改选其他日期来略过提示。
- **没有出纸。** 检查[打印队列](../functions/manage-printers.md)。如要打印销售报表，在[报表](./reports.md)使用 `打印`。切勿为了打印而重做日结。如有缺少的报表区段，在下次日结前调整设置。
- **日期或金额有误，或无法确认日结结果。** 停止操作，向管理员提供店铺、收银机、营业时段、完整提示、预期及实际金额。

日结后，系统可能按 `设置` → `操作` → `结算` 的设置清除较旧的本机记录。[清理范围](../reference/data-retention-and-storage.md)不包括未结的营业日和订单。
