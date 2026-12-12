---
title: 报表
---

import PosScreen from '@site/src/components/PosScreen';

:::info[适用对象]
查看门店绩效和审计记录的经理与店主。
:::

## 开始前

- 你已经登录，并且有报表权限
- 如果需要纸本，打印机已就绪

## 这个页面的用途

使用 `报表` 选择报表类型、设置日期 / 条件、查看结果，并在需要时打印。

## 仪表板报表

v1.8.0 仪表板将摘要卡、图表和详细资料表放在一起，让你不用只查看长篇打印清单，也能检查报表。

`Sales Dashboard` 可显示以下摘要卡：`GROSS SALES`、`NET SALES`、`TOTAL DISCOUNT`、`SERVICE CHARGE`、`DINE-IN SALES`、`TAKEAWAY SALES`、`TRANSACTIONS`、`AVG TICKET SIZE` 和 `CASHIERS ACTIVE`。

图表包括 `Hourly Sales Trend`、`Payment Mix`、`Sales by Category` 和 `Sales by Department`。将指针移到长条或圆环区段上，可查看标签和数值；在触控设备上，使用设备支持的图表操作查看数据点或区段。

仪表板下方的 `DETAILS` 表格提供逐行数值，可能包括 `Period`、`Tx Count`、`Sales`、`Category`、`Department`、`Cashier`、`Discount`、`Amount`、`Hour` 或 `Sales Amount`。

<PosScreen file="client/cl-55-reports-sales-dashboard-charts.png" width={1200} height={1450} caption="对照图表上方的总额，查看每小时销售额和付款方式分布。" />

## 步骤

1. 点击 `报表`。
2. 从报表列表中选择报表类型。
3. 选择日期以及任何需要的选项（例如钱箱代码，如有提示）。
4. 等待报表载入。
5. 如果显示仪表板，请查看摘要卡、图表和 `DETAILS` 表格；将指针移到相关长条或区段上查看数值。
6. 如果需要纸本，点击 `打印`。

## 查看整单取消记录

1. 点击 `报表`。
2. 选择 `14. 整单取消报表`。
3. 选择所需日期或报表条件。
4. 查看 `取消时间`、`交易`、`餐台`、`操作人员`、`员工编号`、`取消原因`、`项目明细` 和 `原项目总额`。
5. 如需纸本审计记录，点击 `打印`。

当你需要确认整张订单由谁取消、取消原因，以及涉及哪些项目和原始金额时，请使用此报表。

<PosScreen file="client/cl-32-reports-selector-and-print.png" width={1200} height={465} caption="打印第 14 号报表前，核对日期、操作员和取消原因。" />

## 你应该会看到

- 报表选择器、日期控制和 `打印` 按钮
- 报表内容区域会根据所选报表更新
- 如果所选报表提供仪表板，会显示摘要卡、图表和 `DETAILS` 表格
- `整单取消报表` 会显示每张整单取消订单的操作人员、原因、原项目总额和项目明细

## 出现问题时

:::warning[报表为空或加载很慢]
先确认日期 / 范围是否正确，然后再重试一次。
:::

## 何时找经理/管理员

- 缺少所需的报表类型
- 打印的报表与屏幕结果不一致
