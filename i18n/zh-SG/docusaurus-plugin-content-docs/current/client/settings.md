---
title: 设置
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
维护终端配置的经理／管理员级使用者。
:::

## 开始前

- 你已经使用设定权限登录
- 你了解门市对配置变更的政策

## 这个画面的用途

使用 `Settings` 维护终端行为、服务模式、语言／POS Code、打印、整合与营运规则。

## 调整点单布局

在店员使用的终端上，你可以加宽按钮，让较长的商品名称更容易阅读，也可以让每页显示更多商品。布局仅适用于当前终端的 POS 代码，不会更改菜单或其他收银机的设置。

1. 打开 `设置` → `常规`。
2. 点击 `点单布局` 旁的 `自定义`。

<PosScreen file="client/cl-56-ordering-layout.png" width={1440} height={780} caption="“自定义”右侧显示“自动”时，终端会根据可用空间调整按钮大小。" />

3. 选择 `分类`、`商品` 或 `配料`。蓝框标出正在调整的区域。预览不会把商品加入订单。
4. 将 `按钮宽度` 滑向 `宽`，方便阅读较长的名称。滑向 `窄` 可显示更多列。
5. 将 `按钮高度` 滑向 `矮` 可显示更多行，滑向 `高` 可加高按钮。
6. 拖动蓝色分隔线，调整各区域的空间。例如，向上拖动下方的分隔线，可为配料腾出更多空间。

<PosScreen file="client/cl-57-ordering-layout-editor.png" width={1440} height={780} caption="滑块每移动一格，按钮就会增减一列或一行。图中的商品区域有六列、四行。" />

7. 核对保存按钮上的 POS 代码。
8. 点击对应本机的按钮，例如 `保存到 POS01`。状态会变为 `自定义`。X1 会备份原有的终端设置，并将布局保存到云端。其他尚未保存的更改不会一起应用。
9. 打开 `点餐`，确认店员能看清名称并轻松点击按钮。

点击 `撤销` 可撤回上一步调整。点击 `取消` 可保留原先保存的布局。如需恢复自动调整大小，请点击 `恢复自动`，再保存到本机。如果无法打开 `设置`，请联系有设置权限的主管。

## 语言配置

在 `General` 的语言区块里，可以管理：

- 这台终端的默认 UI 语言
- 各语言的品项名称显示来源（`Main` 或 `Alt`）
- 登录画面的快速切换语言功能

:::tip[如何理解 `Main` / `Alt`]
`Main` 与 `Alt` 是菜单设定里的两组品项名称来源。  
如果某个品项其中一个来源为空，POS 会改用另一个可用名称。
:::

<PosScreen file="client/cl-40-settings-language-configuration-grid.png" width={1240} height={460} caption="逐行设置各语言使用的商品名称，以及登录时可切换的语言。" />

## 主要区块

<Tabs>
  <TabItem value="general" label="General">
包含语言配置（`Item Mapping`、`Login Quick Switch`）与必要代码（`POS Code`、`Cash Register Code`）。
  </TabItem>
  <TabItem value="operation" label="Operation">
包含 `Terminal` 模式，以及订单／付款行为开关与服务流程控制。

<PosScreen file="client/cl-50-settings-operation-clearing-local-transaction-retention.png" width={1240} height={565} caption="保存前先核对本机交易保留天数。日后增加天数无法恢复已删除的本机记录。" />

  </TabItem>
  <TabItem value="system" label="System">
包含 `Number` 控制，例如 `Rounding Method`、`Decimal Places` 与 `Round For Cash Only`。
  </TabItem>
  <TabItem value="printing" label="打印">
使用 `映射`、`设置` 和 `模板` 指定打印机和打印内容。如果 `设置` 选项卡中有 `打印提醒`，启用 `在此 POS 接收打印提醒` 后，这台收银机会显示其他收银机的打印问题。
  </TabItem>
  <TabItem value="platforms" label="Third Party Platform + ODO">
包含已启用的第三方整合与 ODO 控制，例如 `Channel Mapping`。
  </TabItem>
  <TabItem value="report" label="Report">
包含报表输出设定，例如 `Print Qty` 与 `Daily Report Sections`。
  </TabItem>
</Tabs>

## 常见语言任务

<Tabs>
  <TabItem value="set-ui-language" label="设定默认 UI 语言">
1. 点按 `Settings` -> `General`。
2. 在语言配置中，选择你要设成默认的语言列。
3. 确认 UI 文字已切换到该语言。
4. 点按 `Save`。
  </TabItem>
  <TabItem value="item-mapping" label="设定品项名称映射">
1. 点按 `Settings` -> `General`。
2. 在目标语言列，把 `Item Mapping` 设成 `Main` 或 `Alt`。
3. 点按 `Save`。
4. 打开 `Ordering`，确认品项名称显示正确。
  </TabItem>
  <TabItem value="quick-switch" label="配置登录快速切换">
1. 点按 `Settings` -> `General`。
2. 把员工可在登录画面切换的语言打开 `Login Quick Switch`。
3. 点按 `Save`。
4. 回到登录画面，确认语言快速切换按钮有出现。
  </TabItem>
</Tabs>

## 切换终端模式

<PosScreen file="client/cl-46-settings-operation-terminal-mode.png" width={1240} height={565} caption="核对终端模式及“付款后保留餐台”的设置。" />

<Tabs>
  <TabItem value="restaurant" label="Restaurant">
1. 点按 `Settings` -> `Operation`。
2. 在 `Terminal` 把 `Mode` 设成 `Restaurant`。
3. 点按 `Settings` -> `General`。
4. 关闭 `Enable Dine In Auto Open Order`。
5. 关闭 `Enable Takeaway Auto Open Order`。
6. 如果门市使用楼面图，请打开 `Enable Floor Plan Mode`。
7. 点按 `Save`。
8. 返回 `Ordering`，确认员工必须先选桌台或外带订单，才能加品项。
  </TabItem>
  <TabItem value="quick-order" label="Quick Order">
1. 点按 `Settings` -> `Operation`。
2. 在 `Terminal` 把 `Mode` 设成 `Quick Order`。
3. 点按 `Settings` -> `General`。
4. 打开 `Enable Dine In Auto Open Order`。
5. 打开 `Enable Takeaway Auto Open Order`。
6. 如果外带应该先开单，就打开 `Enable Default Takeaway Mode`；如果堂食应该先开单，就保持关闭。
7. 如果你想让 POS 自动轮换新快速订单的柜台编号，就打开 `Enable Dine In Auto Assign Table Code` 与 `Enable Takeaway Auto Assign Table Code`。
8. 点按 `Save`。
9. 返回 `Ordering`，确认 POS 会直接开新订单，而不是先要求员工选桌台。

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="核对收银机代码，以及堂食和外卖各自的设置。" />

  </TabItem>
</Tabs>

:::note[相关设定]
`Enable Dine In Auto Assign Table Code` 与 `Enable Takeaway Auto Assign Table Code` 只有在对应的自动开单设定打开后才会出现。
:::

:::tip[快速订单工具]
`More Tools` 里的 `Reset Table Counters` 会配合 Quick Order 模式一起使用，适用于门市有轮换快速订单柜台的情况。
:::

## 付款后保留堂食餐台

当顾客付款后仍要继续使用餐台时，启用此选项。

1. 点按 `设置` -> `操作`。
2. 找到 `餐台` 区块。
3. 开启 `付款后保留餐台`。
4. 点按 `保存`。
5. 完成一张已全额付款的堂食订单，确认餐台仍为占用状态。
6. 打开已付款订单查看。如需修改，先确认警告信息。
7. 修改订单后，先结清任何新增的未结余额。
8. 顾客离开时，点按 `释放餐台`。

只有订单余额已完全结清时，才可使用 `释放餐台`。如果全额付款后应立即释放餐台，请关闭此设置。

<PosScreen file="client/cl-54-settings-keep-table-active-after-payment.png" width={1120} height={655} caption="顾客离座后，点按总额下方的“释放餐台”。" />

## 常见四舍五入任务

1. 点按 `Settings` -> `System`。
2. 在 `Number` 选择 `Rounding Method`（`None`、`Round Up`、`Round Down` 或 `Round to Nearest 5 cents`）。
3. 在显示该栏位时设定 `Decimal Places`。
4. 当四舍五入只应套用在现金付款时，打开 `Round For Cash Only`。
5. 点按 `Save`。
6. 打开 `Checkout`，确认现金与非现金方式的总额行为正确。

如果 `Rounding Method` 是 `Round to Nearest 5 cents`，`Decimal Places` 会隐藏。

## 从备份还原设定

还原备份会替换所有终端设置，包括点单布局。如果备份中没有布局，系统会使用`自动`模式。更换终端时，请使用相同的账户、门店和 POS 代码加载最新保存的布局。

1. 点按 `Settings`。
2. 点按底部动作列的 `Restore`。
3. 选择你要套用的备份项目。
4. 确认还原完成。
5. 检查关键设定并点按 `Save`。

目前版本的还原会涵盖更多配置区块，所以还原后要重新检查关键项目：

- 打印机路线与打印设定
- 客显与终端行为设定
- 整合相关设定

## 常见列印语言覆盖任务

1. 点按 `Settings` -> `Printing`。
2. 打开 `Template`。
3. 选择目标列印模板。
4. 把 `Language` 设成需要的列印语言，或保持 `Follow System`。
5. 点按 `Save`。
6. 列印测试收据／单据，并确认输出语言。

## 常见打印模板字体设置任务

1. 点按 `设置` -> `打印`。
2. 打开 `模板`。
3. 选择目标打印模板。
4. 调整该模板的字体大小列。
5. 使用 `即时预览` 确认输出容易阅读。
6. 点按 `Save`。
7. 列印测试收据／单据，并确认打印结果按已保存的字体设定输出。

当前模板字体设定包含 `收据 / 清单 / 发票`、`厨房单`、`标签`、`取餐单`、`部门单`、`点单号单`、`ODO 二维码单据`、`八达通增值单` 和 `入账 / 出账单`。

<PosScreen file="client/cl-53-settings-template-font-profiles.png" width={1240} height={950} caption="先选择单据，再对照实时预览调整字体大小。" />

## 设置标签纸尺寸与自动换行

仅限管理员。请先准备标签纸尺寸与打印机的网络地址。

1. 打开 `设置` -> `打印` -> `模板`。
2. 将 `模板` 设为 `标签`。
3. 按照标签纸设置 `纸张宽度（毫米）` 和 `纸张高度（毫米）`。新设置默认为 40 × 30 毫米；已有设置保留已保存的宽度。
4. 将 `标签间距（毫米）` 设为两张标签之间的空隙。默认为 3 毫米；连续纸请设为 0。

   <PosScreen file="client/cl-51-settings-template-label-adaptive-text-size.png" width={1240} height={950} caption="核对标签纸是否为 40 × 30 毫米、间距是否为 3 毫米，再预览文字换行效果。" />

5. 点击 `保存`。
6. 打开 `设备`，编辑网络标签打印机。
7. TSC DA210 或兼容的 203 dpi TSPL/TSPL2 打印机请选择 `TSPL 标签（203 dpi）`，确认 IP 地址与端口后保存。

   <PosScreen file="functions/fn-printer-label-offset-settings.png" width={940} height={760} caption="核对 TSPL 驱动程序，按需调整水平或垂直偏移。" />

8. 使用 `测试打印`，打印一张带边框的标签。确认边框位于纸张内，下一张标签从间隙后开始。

文字会按纸张宽度自动换行，每个商品的纸张尺寸保持一致。如果文字超出高度，请在同一模板中开启 `启用自适应文字大小` 并保存。系统会先换行，再根据高度缩小文字。如果仍有内容被裁切，请使用较大的标签或减小正文字体。

此驱动程序使用网络打印连接，也可搭配兼容的网络打印服务器。不支持 300 dpi 打印机或直接 USB／蓝牙连接。如果标签跳纸或位置偏移，请确认纸张尺寸与间距，再请管理员校准打印机的间隙传感器。预览不能确认实际对位。

<PosScreen file="client/cl-label-paper-size-and-tspl.png" width={320} height={240} caption="对照测试样张，确认四边框线都印在同一张标签内。" />

## 常见自动重印标签设置任务

1. 点按 `设置` -> `打印`。
2. 打开 `模板`。
3. 选择需要恢复标签的打印模板，例如 `厨房单`、`部门单` 或 `点单号单`。
4. 如果厨房或取餐柜台员工需要识别由打印队列自动重试打印的输出，请打开 `自动重印时显示「自动重印」标签`。
5. 如果是顾客可见输出，而门市不希望打印恢复标签，请保持关闭。
6. 点按 `Save`。
7. 如正在测试打印机恢复情况，请确认自动重试输出显示预期的 `自动重印` 标签。

## 常见收据自动列印任务

1. 点按 `设置` -> `打印`。
2. 打开 `设置`。
3. 在 `收据` 中，如果收据应在成功结账后自动列印，就打开 `自动打印收据`；如果要由员工手动决定，就关闭。
4. 点按 `保存`。
5. 完成一次正常结账，确认收据列印符合门市政策。

`自动打印收据` 只控制收据是否自动列印。如果付款方式已设置为开钱箱，即使 `自动打印收据` 关闭，结账后钱箱仍会打开。

<PosScreen file="client/cl-48-settings-print-auto-print-receipt.png" width={1240} height={950} caption="核对是否自动打印收据，以及收据是否显示订单联络资料。" />

## 自动打印完整收据副本

当顾客及餐厅各需要一张包含餐点明细的相同收据时，使用此设置。

1. 打开 `设置` -> `打印` -> `设置`。
2. 在 `收据` 中打开 `自动打印收据`。
3. 将 `额外打印份数` 设为 `1`，即共打印两张收据。
4. 点击 `保存`。
5. 完成一次正常结账，确认打印两张包含完整餐点明细的相同收据。

各区块的 `额外打印份数` 独立设置。默认 `0` 只打印原本一张；`1` 共打印两张；`2` 共打印三张，最多可额外打印 `9` 张。如需副本，请分别设置 `项目清单` 及 `外卖打印机`。原有的启用开关及项目筛选仍然适用。外卖副本同时支持收据样式及 `打印为单张厨房单`。

此份数仅适用于自动打印。手动重印收据或项目清单仍只打印一张。`打印店存联` 是独立功能：店存联按原有设计不打印餐点明细。如需完整收据副本，请使用 `收据` -> `额外打印份数`。

若看不到 `额外打印份数`，请先使用 `重印收据`，并请经理确认 POS 更新安排。若没有打印副本，请与经理检查相应的自动打印开关及打印机设置。将份数改回 `0` 即恢复只打印原本一张。

![收据额外打印份数设为 1；项目清单及外卖打印机独立设置](/img/manual/zh-CN/client/cl-print-extra-copies.png)

## 常见外带联络资料列印任务

1. 点按 `Settings` -> `Printing`。
2. 打开 `Setting`。
3. 在 `Receipt` 中，打开或关闭 `Show Order Contact On Receipt`。
4. 在 `Kitchen Slip` 中，打开或关闭 `Show Order Contact On Kitchen Output`。
5. 点按 `Save`。
6. 列印外带收据或厨房单，确认联络资料只会出现在门市需要的位置。

:::note
如果你需要调整这个区块的收据字体大小，请打开 `Template`，并检查收据字体设定里的 `Customer Contact` 那一列。
:::

<PosScreen file="client/cl-45-settings-print-order-contact-toggles.png" width={1240} height={950} caption="厨房输出和收据的联络资料开关需分别设置。" />

## 常见日结报表区块任务

1. 点按 `Settings` -> `Report`。
2. 如果门市需要多份纸本，先设定 `Print Qty`。
3. 在 `Daily Report Sections` 里，依经理收班要列印的内容，打开或关闭 `Summary`、`Cash Movement`、`Sales Breakdown` 与 `Payment Breakdown`。
4. 如果你要控制各区块内的细项，请打开 `Show advanced sections`。
5. 在 `Advanced Sections` 里，打开或关闭 `Open Amount`、`Pay In`、`Pay Out`、`Cash Difference`、`Close Amount`、`Audit`、`Cashier Summary`、`Department Sales` 或 `Payment Tips` 等细项。
6. 点按 `Save`。
7. 执行一次日结报表，确认只列印需要的区块。

:::note
进阶区块开关只有在对应的主区块保持开启时才会生效。
:::

<PosScreen file="client/cl-49-settings-report-day-end-sections.png" width={1240} height={565} caption="核对日结时的打印份数和报表内容。" />

## 整合与渠道可见性行为

- 在 `Third Party Platform` 里，只会显示已启用的整合。
- 在 `ODO` -> `Channel Mapping` 里，只会显示已映射的渠道。
- 如果终端离线，渠道映射会显示仅限线上可用的提示，而且映射列会无法操作。

## 步骤

1. 点按 `Settings`。
2. 在左侧面板选择需要的区块。
3. 修改需要的栏位／开关。
4. 点按 `Save`。
5. 确认更改已套用。

## 你应该会看到

- `Language Configuration` 网格，包含 `Item Mapping` 与 `Login Quick Switch`
- `Operation` -> `Terminal` 里有 `Mode`，可选 `Restaurant` 与 `Quick Order`
- `操作` -> `餐台` 包含 `付款后保留餐台`
- `General` 里有控制桌台优先／直接开单流程的自动开单与自动分配设定
- `System` -> `Number` 有 `Rounding Method`、`Decimal Places`（视情况显示）与 `Round For Cash Only`
- `Printing` 有 `Mapping`、`Setting` 与 `Template` 页签
- `Printing` -> `Setting` 包含 `Auto Print Receipt`
- `Printing` -> `Setting` 包含 `Show Order Contact On Receipt` 与 `Show Order Contact On Kitchen Output`
- `Printing` -> `Template` 的收据字体设定包含 `Customer Contact`
- `Printing` -> `Template` 包含 `八达通增值单` 和 `入账 / 出账单` 的字体设定
- `打印` -> `模板` 的标签设定包含 `启用自适应文字大小`
- `打印` -> `模板` 包含 `自动重印时显示「自动重印」标签`
- `Report` 包含 `Print Qty`、`Daily Report Sections` 与 `Show advanced sections`
- 设定页面底部有 `Restore` 动作

## 如果出现问题

:::warning[无法保存设定]
检查必填栏位（`POS Code` 与必要代码）后再重试。
:::

## 什么时候要找经理／管理员

- 你没有权限更改设定
- 这次变更可能影响所有终端或门市行为
