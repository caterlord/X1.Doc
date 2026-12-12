---
sidebar_position: 8
title: 会员登录
---

import PosScreen from '@site/src/components/PosScreen';

:::info[适用对象]
把顾客会员绑定到当前订单的收银员。
:::

## 开始前

- 你已经在 `点餐` 中打开有效订单。
- 顾客的会员 ID／QR／条码已准备好。
- 会员供应商可用性已确认（依门市设定）。

## 步骤

1. 在 `点餐` 打开目标订单。
2. 点按功能菜单（三点）。
3. 在 `选择功能` 点按 `会员登录`。

   <PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="找不到所需功能时，点按右下角的箭头查看下一页。" />

4. 如果 `会员登录` 在另一页，点按 `上一页` 或 `下一页`。
5. 如果出现 `选择会员平台`，选择正确的会员供应商。

   <PosScreen file="functions/fn-member-login-select-provider.png" width={780} height={520} caption="如有多个会员平台，请选择顾客所用的平台。" />

6. 扫描会员 QR／条码，或在对话框里输入会员 ID。
7. 如果你是手动输入 ID，请点按 `确认`。
8. 检查画面上显示的 `会员详情`。
9. 点按 `确定` 回到订单。

## 你应该会看到

- 会员资料会绑定到订单。
- 视门市设定而定，订单画面可能会显示会员标签。

<PosScreen file="functions/fn-member-login-member-details.png" width={700} height={320} caption="返回订单前，核对会员编号和姓名。" />

## 如果出现问题

- 如果没有 `会员登录`，可能是门市还没启用会员整合。
- 如果看到 `Member details unavailable`，请检查顾客 ID 后再重试一次。
- 如果看到 `Invalid input`，请按要求格式重新输入会员 ID。

## 什么时候要找经理／管理员

- 顾客说会员有效，但系统一直查不到
- `选择会员平台` 没有需要的供应商
- 你需要移除或替换订单上已经绑定的会员
