---
sidebar_position: 6
title: 日结
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[仅限经理]
日结无法撤销。更换收银员时，请按[交班清单](../client/daily-operations.md)交接。只要有一笔付款结果不明，请暂停日结。
:::

1. 完成[日结前检查](../client/end-of-day.md)，核对未结订单、现金、电子付款和报表设置。
2. 打开 `更多工具` → `日结`。选择操作前先核对营业时段。

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="先核对左方待结时段，再决定是否需要使用右方的日期选择器。" />

- `当前日结` 会结算画面显示的待结营业时段。请按[店铺营业时间](../hq/store-settings/workday-schedule.md)核对开始和结束时间。凌晨打烊时，可能仍属前一个营业日。
- `选定日期日结` 会结算所选营业日。只在确认哪一天尚未日结后才选用，营业额会记入该日。

<PosScreen file="client/cl-25-day-end-warning.png" width={920} height={400} caption="这是最后取消机会。核对营业时段后才确认。" />

阅读警告。确认时段正确且已完成所有检查，才确认一次。等候画面显示 `日结完成`。日结成功后，POS 会自动登出。

核对该营业时段的报表。如已日结、打印失败或金额不符，请先[核对结果](../client/end-of-day.md)。切勿为了补印而结算其他日期。
