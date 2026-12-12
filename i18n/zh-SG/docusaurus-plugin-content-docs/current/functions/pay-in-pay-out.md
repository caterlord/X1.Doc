---
sidebar_position: 7
title: 收支记录
---

import PosScreen from '@site/src/components/PosScreen';

:::info[适用对象]
在营业期间记录现金抽屉进出金额的收银员与班次经理。
`Manager only`：有些门市会按角色与权限限制 `代收 / 代支`。
:::

## 开始前

- 你已经登录
- 目前有营业日
- 门市已经设好收支原因

## 步骤

1. 点按 `更多工具`。

   <PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="按需要选择工具。可用的功能视收银机设置而定。" />

2. 点按 `代收 / 代支`。

   <PosScreen file="functions/fn-pay-in-out-dialog.png" width={990} height={710} caption="记录代收或代支前，先查看钱箱记录。" />

3. 点按 `代收` 或 `代支`。
4. 在 `请选择代收原因` 或 `请选择代支原因` 选择原因。
5. 在提示 `请输入金额` 时输入金额。

   <PosScreen file="functions/fn-pay-in-out-confirm-record.png" width={920} height={345} caption="确认前先核对是代收还是代支，以及金额是否正确。" />

6. 检查 `确认保存此记录？`，然后点按 `确定`。

## 你应该会看到

- `代收 / 代支` 列表会出现一笔新记录，包含更新后的 `Reason`、`Amount`、`User` 与 `Time`
- 如果门市有启用单据列印，会列印收支单

## 如果出现问题

- 如果看到 `当前没有营业时段，请稍后再试。`，请先确认日结状态。
- 如果看到 `没有可用的代收原因` 或 `没有可用的代支原因`，表示原因设定还没完成。
- 如果看到 `金额必须大于 0`，请输入大于零的金额。
- 如果看到 `无法保存代收 / 代支记录`，先检查网络再重试一次。

## 什么时候要找经理／管理员

- 因权限限制，无法进入 `代收 / 代支`
- 原因列表缺失或不正确
- 保存一直失败，或列印单与记录金额不一致
