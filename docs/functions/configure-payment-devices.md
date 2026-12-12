---
title: Configure Payment Devices
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Manager or authorized staff configuring payment terminals in `Devices` -> `Payments`.
:::

## Before you start

- You are signed in with device-setting permission
- `POS Code` is set
- Relevant payment method/gateway is enabled in store setup

## Steps

1. Open `Devices`.
2. Open `Payments` tab.
3. Select target device row.
4. Tap `Info` to check status, or tap edit icon to configure.
5. Save changes and re-check status.

## What you should see

- Payment device list with status indicator
- `Info` and edit actions per row
- Unavailable state marker (`!`) on devices not currently available

<PosScreen file="client/cl-34-devices-payments-tab-list.png" width={1056} height={360} caption="Choose the row for the payment terminal you need to configure." />

## Common edit dialogs

<Tabs>
  <TabItem value="linkly-eftpos" label="Linkly EFTPOS Terminal">
Typical fields and actions:

- `Environment` (`Production` / `Sandbox`)
- `Username`
- `Password`
- `Pair Code`
- `Pair` / `Unpair`
- `POS Name`, `POS Version`, `POS ID`, `POS Vendor ID`

After successful pairing, save the settings and confirm the device remains available in the `Payments` tab.

<PosScreen file="functions/fn-payment-linkly-terminal-dialog.png" width={1000} height={710} caption="Check the Linkly environment before entering pairing details." />

  </TabItem>
  <TabItem value="octopus-v3" label="Octopus V3 Reader">
Typical fields include `IP Address`, `Port`, `Device ID`, `API ID`, `API Token`, and Octopus toggles.

1. Enter the reader network details in `IP Address` and `Port`.
2. Enter the Octopus reader identifier in `Device ID`.
3. Enter `API ID` and `API Token`.
4. Review the Octopus toggles.
5. Save the settings.

:::warning[`Device ID` is required]
The Octopus V3 reader settings cannot be saved until `Device ID`, `API ID`, and `API Token` are filled.
:::

<PosScreen file="functions/fn-payment-octopus-v3-reader-dialog.png" width={820} height={700} caption="Match the reader and API identifiers with the details supplied for this terminal." />

  </TabItem>
  <TabItem value="other-ecr" label="Other payment terminals">
Generic dialogs usually include connection settings such as `Connection`, `IP Address`, and `Port`.

<PosScreen file="functions/fn-payment-generic-device-dialog.png" width={650} height={450} caption="Match the IP address and port to the payment terminal." />

  </TabItem>
</Tabs>

## If something goes wrong

:::warning[Device not shown in Payments tab]
Payment-device visibility can depend on enabled linked gateways.
:::

## When to ask manager/admin

- Required payment terminal type is missing
- Settings save succeeds but device remains unavailable
