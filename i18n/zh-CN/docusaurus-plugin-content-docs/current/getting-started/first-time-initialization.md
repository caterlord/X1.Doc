---
sidebar_position: 1
title: 首次初始化
---

import PosScreen from '@site/src/components/PosScreen';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
为终端进行首次设置的店长或设置负责人。
:::

## 开始前

- 稳定的网络连接
- HQ 登录信息，或从[我的订阅](../hq/marketplace/my-subscriptions.md)获取的设备配对码
- HQ 中已正确分配品牌和门店
- 选定产品类型有有效订阅
- 在选择其他语言前，默认语言为 `English`

## 步骤

1. 在 `选择语言` 中选择 `English`、`繁體中文` 或 `简体中文`，然后点击 `下一页`。

   ![步骤 1 - 选择语言](/img/manual/en/getting-started/miss_0_select_language.png)

   **使用配对码时**，如果看到 `使用配对码配对`，请点按该选项并按照[平板配对指南](../hq/marketplace/my-subscriptions.md)操作。配对码会指定品牌和门店，配对后请继续第 4 步。

2. 在 `登录 HQ` 中输入凭据，然后点击 `下一页`。

   ![步骤 2 - 登录 HQ](/img/manual/en/getting-started/initialize-step1-hq-login.png)

3. 在 `选择品牌和店铺` 中选择品牌和门店，然后点击 `下一页`。

   ![步骤 3 - 选择品牌和门店](/img/manual/en/getting-started/gs-02-initialize-step2-brand-shop.png)

4. 在“`选择产品类型`”中点选这台设备对应的卡片。设置收银机时，请选择 `POS`。

   确认卡片出现蓝框和对勾后，点击 `下一页`。

   <PosScreen file="getting-started/gs-03-initialize-step3-product-type.png" width={1024} height={768} caption="POS 卡片上的平板显示菜单和订单。" />

5. 只有选择 `POS` 才会看到“`选择模式`”。门店的主要收银机请保留默认的 `主机`。如果这台平板要连接现有主机，请选择 `分机`。

   点击 `下一页`。其他产品类型会直接进入“`检查你的设置`”。

   <PosScreen file="getting-started/gs-step5-select-mode.png" width={1024} height={768} caption="默认已选中主机。图中较亮的平板代表这台设备的角色。" />

6. 在 `检查你的设置` 中确认详情，然后点击 `Activate`。

   ![员工 POS 设置画面显示建议的收银机代码（英文界面）。](/img/manual/en/getting-started/initialize-staff-pos-code.png)

   ![显示设备设置画面显示建议的设备名称（英文界面）。](/img/manual/en/getting-started/initialize-device-name.png)

7. 在 `正在下载设置` 中等待所有设置项目完成。

   ![步骤 7 - 下载设置](/img/manual/en/getting-started/gs-05-initialize-step6-downloading.png)

### 检查终端或设备名称

- 员工 POS 需检查`收银机代码`。新收银机可使用建议的代码，也可输入专用代码。之后可在`设置` → `常规`中更改。代码会显示在附近设备列表，并用于新的日志和部分交易记录。
- 显示设备或其他配套设备需检查`设备名称`。可保留建议名称，也可输入员工在配对时容易识别的名称。

需要配对或更改显示设备名称时，请参阅[配置 X1 产品](../functions/configure-x1-products)。

:::tip[设置期间的语言行为]
您选择的设置语言会立即应用到向导中，包括步骤标题和按钮文字。
:::

## 设置完成后

新的 Android 收银机必须完成首次同步，员工才能登录。如果下载中断，请重新连接网络，然后再次点击 `同步` 以继续设置。如有提示，请选择要下载过去几天的订单数据。

<Tabs>
  <TabItem value="no-sync" label="没有同步提示">
1. 终端会返回正常登录流程。
2. 员工可以登录并开班。
  </TabItem>
  <TabItem value="sync-required" label="出现同步提示">
1. 选择同步天数（`1`、`3`、`5` 或 `7`）。
2. 点击 `同步`。
3. 点击 `完成。点击登录`。

![订单数据同步提示](/img/manual/en/getting-started/miss_2_sales_data_sync.png)
![订单数据同步完成](/img/manual/en/getting-started/miss_1_sales_data_sync_complete.png)
  </TabItem>
</Tabs>

## 如果出现问题

:::warning[`没有可用订阅`]
停止设置。请经理或管理员先在 HQ 中确认门店订阅状态，然后再继续。他们应检查该门店是否有可用的 X1 POS 席位、旧终端是否仍占用席位，以及最近删除的 POS 门店配置是否已正确释放席位。上报问题时，请一并提供此画面，方便对方查看当前设置状态。
:::

<PosScreen file="getting-started/gs-10-initialize-no-available-subscription.png" width={1024} height={768} caption="出现“没有可用订阅”时，无法点击“下一页”。" />

:::warning[无法继续 `登录 HQ`]
请检查 HQ 凭据和网络连接，然后重试。
:::

:::note[设置语言看起来不对]
返回 `选择语言`，重新选择语言后继续。
:::

:::note[下载步骤卡住]
只有在某个设置项失败时才使用 `Retry`。只有在需要完全重新开始时才使用 `Reset`。
:::

## 何时需要找经理／管理员

- HQ 账号或门店分配不正确
- 出现 `没有可用订阅`
- 在干净重试后仍无法完成设置
