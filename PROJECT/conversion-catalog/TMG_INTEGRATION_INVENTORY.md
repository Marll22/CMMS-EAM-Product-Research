# TMG Integration Inventory — Java Classes Needing Conversion

> Auto-generated from `TMGMaximo/businessobjects/tmg/iface/`
> Cross-referenced with class declarations and method signatures
> **Date**: 2026-02-24

## Summary

| Metric | Count |
|--------|-------|
| **Total integration Java files** | **62** |
| Total lines of code (non-comment) | 9,321 |
| UserExit | 24 |
| InProcess | 13 |
| OutProcess | 5 |
| EventFilter | 4 |
| CronTask | 6 |
| Other | 5 |
| Utility | 5 |

## Conversion Target Mapping

| Java Class Type | Extends | Converts To | Script Name Convention |
|----------------|---------|-------------|----------------------|
| UserExit (outbound) | `UserExit` | Publish Channel User Exit | `PUBLISH.[CHANNEL].USEREXIT.OUT.BEFORE` |
| UserExit (inbound) | `UserExit` | Enterprise Service User Exit | `SYNC.[SERVICE].USEREXIT.IN.BEFORE` |
| InProcess | `MicSetIn`, `StatefulMicSetIn`, `MaxPersonProcess` | Enterprise Service External Exit | `SYNC.[SERVICE].EXTEXIT.IN` |
| OutProcess | `MicSetOut`, `MoutRCVProcess` | Publish Channel External Exit | `PUBLISH.[CHANNEL].EXTEXIT.OUT` |
| EventFilter | `TMG_CommonEventFilter` | Publish Channel Event Filter | Wizard-generated (Event Filter Class) |
| CronTask | `SimpleCronTask`, `JMSQueueCronTask` | Cron Task Script | `TMG_[NAME].CRON.ACTION` via SCRIPTCRONTASK |
| Other (MBO) | `MaxIntMsgTrk`, `DBMsgTracker`, etc. | Object Script or Java 17 migration | Case-by-case |
| Utility | (no extends) | Shared Jython module | Import as `tmg_iface_util` |

> **Note on EventFilters**: Maximo MAS 9 supports scripted event filters via the Publish Channel
> wizard. These 4 classes may not need direct script conversion — they can be replaced by
> configuring the Event Filter Class in the Publish Channel definition.

---

## Classes by Module

### app/common (9 files, ~923 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SPORTtoMXMtr_XMETERInProcess` | InProcess | `StatefulMicSetIn` | 173 | 1.If the meter is Continuous, compares the Last reading of the |
| 2 | `TMG_SndMeterData_XMETERInProcess` | InProcess | `StatefulMicSetIn` | 173 | 1.If the meter is Continuous, compares the Last reading of the |
| 3 | `TMG_POSTServiceResourceProcessor` | Other | `DefaultResourceProcessor` | 49 | TMG_POSTServiceResourceProcessor is the custom TMG_POSTServiceResourcePr... |
| 4 | `TMG_NtfyWO_CommonOutProcess` | OutProcess | `MicSetOut` | 58 | Allow WAPPR status to be processed if status was ever APPR. |
| 5 | `TMG_CommonUserExit` | UserExit | `UserExit` | 46 | Sets the TMG_EVENTTYPE depending on the conditions |
| 6 | `TMG_TrimAttrUserExit` | UserExit | `UserExit` | 28 | It is a user exit class for character trimming. It has the common |
| 7 | `TMG_ExternalService` | Utility | `—` | 288 | TMG_ExternalService is the custom ExternalService class used by |
| 8 | `TMG_InvUtil` | Utility | `—` | 73 | Util class to |
| 9 | `TMG_WOUtil` | Utility | `—` | 35 | This is a common utility class for Workorder integrations. |

### app/compmaster (1 files, ~86 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndComp_CompmasterUserExit` | UserExit | `UserExit` | 86 | Add companies child objects and set status to inactive |

### app/contract (2 files, ~293 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_ImpLabRates_ContractInProcess` | InProcess | `MicSetIn` | 206 | This class is doing following: |
| 2 | `TMG_ContractXmit_ContractUserExit` | UserExit | `UserExit` | 87 | Populate TMG_STATUSHISTORY, TMG_CONTRACTACTIVITYLIST fields |

### app/crontaskdef (1 files, ~55 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_MOD_CronTaskDefUserExit` | UserExit | `UserExit` | 55 | Duplicates the CRONTAKSDEF node in the xml |

### app/intmsgtrk (1 files, ~84 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_MaxIntMsgTrk` | Other | `MaxIntMsgTrk` | 84 | This class extends the base message tracking MBO class. |

### app/invbalances (1 files, ~63 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndInvBal_InvbalancesUserExit` | UserExit | `UserExit` | 63 | Does the following: |

### app/inventory (4 files, ~516 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_ImpMM_InventoryInProcess` | InProcess | `MicSetIn` | 203 | Verifies the transaction code. If it is "A" then it grabs the |
| 2 | `TMG_ItmInv_InvCostInProcess` | InProcess | `MicSetIn` | 120 | This class has a logic to add transaction details to TMG_INVENTORY_ACK |
| 3 | `TMG_SndIssXfers_MatrectransInProcess` | InProcess | `MicSetIn` | 115 | Custom Method to retrieve the POLINE.TOSITEID for the |
| 4 | `TMG_SndIssXfers_MatrectransUserExit` | UserExit | `UserExit` | 78 | The code will do following: |

### app/invusage (1 files, ~141 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndInvUsg_MaxInvUseProcess` | Other | `MaxInvUseProcess` | 141 | This class extends the base Processing class MaxInvUseProcess. |

### app/item (1 files, ~30 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_ItmInv_ItemOrgInfoUserExit` | UserExit | `UserExit` | 30 | This user exit class captures the event from one publish channel |

### app/labor (1 files, ~161 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndLab_LaborInProcess` | InProcess | `MicSetIn` | 161 | This class deletes the PERSON record if the PERSONID in the |

### app/locations (6 files, ~501 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndLoc_LocationsEventFilter` | EventFilter | `TMG_CommonEventFilter` | 54 | This class allows outbound Locations transactions to be |
| 2 | `TMG_ImpConstrDsgns_LocationsInProcess` | InProcess | `MicSetIn` | 101 | Perform validation and capture errors |
| 3 | `TMG_SndLoc_LocationsInProcess` | InProcess | `MicSetIn` | 50 | When EB sends an update to an existing location, stop the MIF |
| 4 | `TMG_ImpClrncs_LocationsUserExit` | UserExit | `UserExit` | 111 | Does the following: |
| 5 | `TMG_SndAsset_LocationsUserExit` | UserExit | `UserExit` | 138 | This class will be used to trigger an event |
| 6 | `TMG_SndLoc_LocationsUserExit` | UserExit | `UserExit` | 47 | This class sets some values in the outbound Locations |

### app/mr (1 files, ~730 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_MR_MRInProcess` | InProcess | `StatefulMicSetIn` | 730 | Integration processing class to set MR status to "APPR" when |

### app/person (1 files, ~196 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndEmp_PersonInProcess` | InProcess | `MaxPersonProcess` | 196 | Custom inbound processing class for SendEmployee integration. |

### app/po (1 files, ~140 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_POXmit_POUserExit` | UserExit | `UserExit` | 140 | When the poline type is ITEM and manufacturer & manufacturer |

### app/pr (2 files, ~113 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_BuyerQuest_PRUserExit` | UserExit | `UserExit` | 63 | Set the cool security token and and other properties in |
| 2 | `TMG_SndPR_PRUserExit` | UserExit | `UserExit` | 50 | UserExit class for P2P-I01. |

### app/rcv (1 files, ~30 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_MXReceiptOutProcess` | OutProcess | `MoutRCVProcess` | 30 | Integration processing class to allow MIF AutoExport to work |

### app/rfq (1 files, ~219 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SendRFQ_RFQUserExit` | UserExit | `UserExit` | 219 |  |

### app/tmg_caswapps (1 files, ~33 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_SndAsset_SCCaswappsUserExit` | UserExit | `UserExit` | 33 | This class will be used to trigger an event |

### app/tmg_clearance (1 files, ~58 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_ImpClrncs_SCClearanceUserExit` | UserExit | `UserExit` | 58 | Class is used to set the value of TMG_WONUM |

### app/tmg_support (2 files, ~176 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_ExpWO_SCSupportOutProcess` | OutProcess | `MicSetOut` | 88 |  |
| 2 | `TMG_SndWO_SCSupportOutProcess` | OutProcess | `MicSetOut` | 88 |  |

### app/tmg_ts (1 files, ~332 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_ImpTS_SCTSInProcess` | InProcess | `MicSetIn` | 332 | Integration processing class to validate the timesheet |

### app/sr (1 files, ~88 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_Services_SRUserExit` | UserExit | `ScriptUserExit` | 88 |  |

### app/workorder (8 files, ~1149 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_IKS_WorkorderEventFilter` | EventFilter | `TMG_CommonEventFilter` | 51 | This class allows outbound IKS Workorder transactions to be |
| 2 | `TMG_NtfyWO_WorkorderEventFilter` | EventFilter | `TMG_CommonEventFilter` | 64 | This class allows outbound Workorder transactions to be |
| 3 | `TMG_SndWO_WorkorderEventFilter` | EventFilter | `TMG_CommonEventFilter` | 61 | This class allows outbound Workorder transactions to be |
| 4 | `TMG_SndWO_WorkorderInProcess` | InProcess | `StatefulMicSetIn` | 266 | This class is merging of 3 WO inbound interfaces. |
| 5 | `TMG_NtfyWO_WorkorderOutProcess` | OutProcess | `MicSetOut` | 88 | Allow WAPPR status to be processed if status was ever APPR. |
| 6 | `TMG_BuyerQuest_WorkorderUserExit` | UserExit | `UserExit` | 63 | Set the cool security token and and other properties in |
| 7 | `TMG_NtfyWO_WorkorderUserExit` | UserExit | `UserExit` | 455 | UserExit class for WorkorderSync Integration between Maximo and |
| 8 | `TMG_SndWO_WorkorderUserExit` | UserExit | `UserExit` | 101 |  |

### jms (1 files, ~186 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_JMSQueueCronTask` | CronTask | `JMSQueueCronTask` | 186 |  |

### mic (1 files, ~72 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_DBMsgTracker` | Other | `DBMsgTracker` | 72 | This class extends the base message tracking functionality. |

### router (1 files, ~255 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_DefaultHttpExit` | Other | `DefaultHTTPExit` | 255 | This is a custom class used for getting a Cool Security token |

### util (10 files, ~2691 LOC)

| # | Class | Type | Extends | LOC | Description |
|---|-------|------|---------|-----|-------------|
| 1 | `TMG_MIFAutoExportDataCron` | CronTask | `SimpleCronTask` | 299 | This cron task is used for processing the messages from |
| 2 | `TMG_MIFAutoImportDataCronTask` | CronTask | `SimpleCronTask` | 301 | This cron task is used to import the XML files from |
| 3 | `TMG_MIFMaximoIntMonCronTask` | CronTask | `SimpleCronTask` | 426 | This crontask class triggers the intergation monitor |
| 4 | `TMG_MIFScheduledExportCronTask` | CronTask | `SimpleCronTask` | 126 | Crontask to export the data from a given where clause. |
| 5 | `TMG_QueueMonitorConfigCron` | CronTask | `SimpleCronTask` | 28 | This crontask sets the description for the Queue monitor |
| 6 | `TMG_MXObjectDeployer_AttributeUserExit` | UserExit | `UserExit` | 68 |  |
| 7 | `TMG_MXObjectDeployer_CommonUserExit` | UserExit | `UserExit` | 89 |  |
| 8 | `TMG_TriggerUserExit` | UserExit | `UserExit` | 43 | This is a generic class to export the transaction to a primary |
| 9 | `TMG_CoolSecurityUtil` | Utility | `—` | 355 |  |
| 10 | `TMG_IfaceUtil` | Utility | `—` | 956 | Custom integration utility class for all the common methods |

---

## Detailed Class Reference

Full detail for each class including methods, dependencies, and conversion notes.

### TMG_SPORTtoMXMtr_XMETERInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_SPORTtoMXMtr_XMETERInProcess.java`
- **Module**: `app/common`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `StatefulMicSetIn`
- **LOC**: 173
- **Description**: 1.If the meter is Continuous, compares the Last reading of the
- **Key Methods**: `checkBusinessRules`, `checkAdditionalRules`
- **References**: `TMG_METERREESTDATE`, `TMG_METERRESETDATE`

### TMG_SndMeterData_XMETERInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_SndMeterData_XMETERInProcess.java`
- **Module**: `app/common`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `StatefulMicSetIn`
- **LOC**: 173
- **Description**: 1.If the meter is Continuous, compares the Last reading of the
- **Key Methods**: `checkBusinessRules`, `checkAdditionalRules`
- **References**: `TMG_METERREESTDATE`, `TMG_METERRESETDATE`

### TMG_POSTServiceResourceProcessor
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_POSTServiceResourceProcessor.java`
- **Module**: `app/common`
- **Type**: Other → MBO Extension / Custom Processing
- **Extends**: `DefaultResourceProcessor`
- **LOC**: 49
- **Description**: TMG_POSTServiceResourceProcessor is the custom TMG_POSTServiceResourceProcessor class used by
- **Key Methods**: `processResource`

### TMG_NtfyWO_CommonOutProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_NtfyWO_CommonOutProcess.java`
- **Module**: `app/common`
- **Type**: OutProcess → Publish Channel — Outbound Processing
- **Extends**: `MicSetOut`
- **LOC**: 58
- **Description**: Allow WAPPR status to be processed if status was ever APPR.
- **Key Methods**: `checkBusinessRules`

### TMG_CommonUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_CommonUserExit.java`
- **Module**: `app/common`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 46
- **Description**: Sets the TMG_EVENTTYPE depending on the conditions
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_EVENTTYPE`, `TMG_ROUTING`, `TMG_VIPSETEVTTYPE`

### TMG_TrimAttrUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_TrimAttrUserExit.java`
- **Module**: `app/common`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **Implements**: `MboConstants`
- **LOC**: 28
- **Description**: It is a user exit class for character trimming. It has the common
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_IfaceUtil`

### TMG_ExternalService
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_ExternalService.java`
- **Module**: `app/common`
- **Type**: Utility → Shared Utility (import as module)
- **Extends**: `—`
- **LOC**: 288
- **Description**: TMG_ExternalService is the custom ExternalService class used by
- **Key Methods**: `enablePOETValidation`
- **References**: `TMG_POETSVCPOET`, `TMG_POETSVCPT`, `TMG_POMATCHEDINVCSVC`

### TMG_InvUtil
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_InvUtil.java`
- **Module**: `app/common`
- **Type**: Utility → Shared Utility (import as module)
- **Extends**: `—`
- **LOC**: 73
- **Description**: Util class to

### TMG_WOUtil
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/common/TMG_WOUtil.java`
- **Module**: `app/common`
- **Type**: Utility → Shared Utility (import as module)
- **Extends**: `—`
- **LOC**: 35
- **Description**: This is a common utility class for Workorder integrations.
- **Key Methods**: `determineSchedType`
- **References**: `TMG_OUTAGEID`, `TMG_OUTAGEREQD`, `TMG_PROJID`, `TMG_PVDAILY`, `TMG_UNITCOND`

### TMG_SndComp_CompmasterUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/compmaster/TMG_SndComp_CompmasterUserExit.java`
- **Module**: `app/compmaster`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 86
- **Description**: Add companies child objects and set status to inactive
- **Key Methods**: `setUserValueIn`
- **References**: `TMG_PAYSITE_FLG`, `TMG_PURCHSITE_FLG`, `TMG_STATUS`

### TMG_ImpLabRates_ContractInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/contract/TMG_ImpLabRates_ContractInProcess.java`
- **Module**: `app/contract`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **LOC**: 206
- **Description**: This class is doing following:
- **Key Methods**: `checkBusinessRules`
- **References**: `TMG_CONTLABORADDR`, `TMG_CONTLABORADDRID`, `TMG_CONTRACTNUM`, `TMG_CRAFT`, `TMG_EMAIL`, `TMG_HIGHFIXEDAMT`

### TMG_ContractXmit_ContractUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/contract/TMG_ContractXmit_ContractUserExit.java`
- **Module**: `app/contract`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 87
- **Description**: Populate TMG_STATUSHISTORY, TMG_CONTRACTACTIVITYLIST fields
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_CONACTIVITY`, `TMG_CONTACTIVITY`, `TMG_CONTRACTACTIVITYLIST`, `TMG_CONTRACTNUM`, `TMG_IfaceUtil`, `TMG_PC_MXCONTRACTPURCH`

### TMG_MOD_CronTaskDefUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/crontaskdef/TMG_MOD_CronTaskDefUserExit.java`
- **Module**: `app/crontaskdef`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 55
- **Description**: Duplicates the CRONTAKSDEF node in the xml
- **Key Methods**: `setUserValueIn`
- **References**: `TMG_MODCRONTASKDEFSet`

### TMG_MaxIntMsgTrk
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/intmsgtrk/TMG_MaxIntMsgTrk.java`
- **Module**: `app/intmsgtrk`
- **Type**: Other → MBO Extension / Custom Processing
- **Extends**: `MaxIntMsgTrk`
- **LOC**: 84
- **Description**: This class extends the base message tracking MBO class.
- **Key Methods**: `displayMsg`

### TMG_SndInvBal_InvbalancesUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/invbalances/TMG_SndInvBal_InvbalancesUserExit.java`
- **Module**: `app/invbalances`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 63
- **Description**: Does the following:
- **Key Methods**: `setUserValueIn`

### TMG_ImpMM_InventoryInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/inventory/TMG_ImpMM_InventoryInProcess.java`
- **Module**: `app/inventory`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **Implements**: `MboConstants`
- **LOC**: 203
- **Description**: Verifies the transaction code. If it is "A" then it grabs the
- **Key Methods**: `checkBusinessRules`, `checkAdditionalRules`
- **References**: `TMG_BT_ImportMM`, `TMG_MatRecTrans`, `TMG_MatRecTransSet`, `TMG_TRANSCODE`, `TMG_TransferCurItem`

### TMG_ItmInv_InvCostInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/inventory/TMG_ItmInv_InvCostInProcess.java`
- **Module**: `app/inventory`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **Implements**: `MboConstants`
- **LOC**: 120
- **Description**: This class has a logic to add transaction details to TMG_INVENTORY_ACK
- **References**: `TMG_BIZTALKMESSAGEID`, `TMG_EMAIL`, `TMG_INVENTORY`, `TMG_INVENTORY_ACK`, `TMG_MESSAGEDATETIME`, `TMG_SRCFILELINECNT`

### TMG_SndIssXfers_MatrectransInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/inventory/TMG_SndIssXfers_MatrectransInProcess.java`
- **Module**: `app/inventory`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **Implements**: `MboConstants`
- **LOC**: 115
- **Description**: Custom Method to retrieve the POLINE.TOSITEID for the
- **Key Methods**: `createMboSet`

### TMG_SndIssXfers_MatrectransUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/inventory/TMG_SndIssXfers_MatrectransUserExit.java`
- **Module**: `app/inventory`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 78
- **Description**: The code will do following:
- **Key Methods**: `setUserValueIn`

### TMG_SndInvUsg_MaxInvUseProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/invusage/TMG_SndInvUsg_MaxInvUseProcess.java`
- **Module**: `app/invusage`
- **Type**: Other → MBO Extension / Custom Processing
- **Extends**: `MaxInvUseProcess`
- **LOC**: 141
- **Description**: This class extends the base Processing class MaxInvUseProcess.
- **Key Methods**: `checkBusinessRules`, `checkAdditionalRules`
- **References**: `TMG_BT_SndInvUsg`, `TMG_ISSUETO`, `TMG_LSTPSYSDUPETXN`, `TMG_SENDERTXNID`, `TMG_SENDERTXNIDs`, `TMG_TRIGGERSYSID`

### TMG_ItmInv_ItemOrgInfoUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/item/TMG_ItmInv_ItemOrgInfoUserExit.java`
- **Module**: `app/item`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 30
- **Description**: This user exit class captures the event from one publish channel
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_BT_ItmInv`, `TMG_PC_MXITEM`, `TMG_PC_MXITEMORGINFOTRG`

### TMG_SndLab_LaborInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/labor/TMG_SndLab_LaborInProcess.java`
- **Module**: `app/labor`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **Implements**: `MboConstants`
- **LOC**: 161
- **Description**: This class deletes the PERSON record if the PERSONID in the
- **Key Methods**: `checkBusinessRules`
- **References**: `TMG_BIZTALKMESSAGEID`, `TMG_EMAIL`, `TMG_LABOR_ACK`, `TMG_MESSAGEDATETIME`, `TMG_SRCFILELINECNT`, `TMG_SRCFILELINENUM`

### TMG_SndLoc_LocationsEventFilter
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/locations/TMG_SndLoc_LocationsEventFilter.java`
- **Module**: `app/locations`
- **Type**: EventFilter → Publish Channel — Event Filter
- **Extends**: `TMG_CommonEventFilter`
- **LOC**: 54
- **Description**: This class allows outbound Locations transactions to be
- **Key Methods**: `stopRecurrence`
- **References**: `TMG_BT_SndLoc`, `TMG_CommonEventFilter`, `TMG_LSNDRCRTRGRSYSID`, `TMG_RCRTRIGGERSYSID`, `TMG_TRIGGERSYSID`

### TMG_ImpConstrDsgns_LocationsInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/locations/TMG_ImpConstrDsgns_LocationsInProcess.java`
- **Module**: `app/locations`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **LOC**: 101
- **Description**: Perform validation and capture errors
- **Key Methods**: `checkValidateErrors`, `finalize`
- **References**: `TMG_BTRETLOCERROR`, `TMG_EMAIL`, `TMG_LINENUM`, `TMG_MESSAGE`, `TMG_MESSAGEDATETIME`, `TMG_MESSAGEID`

### TMG_SndLoc_LocationsInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/locations/TMG_SndLoc_LocationsInProcess.java`
- **Module**: `app/locations`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **LOC**: 50
- **Description**: When EB sends an update to an existing location, stop the MIF
- **Key Methods**: `afterReplace`
- **References**: `TMG_BT_SndLoc`, `TMG_LIPSILNORPLFORSYS`, `TMG_SPECIALINDLOCS`, `TMG_SpecIndLocsListControl`, `TMG_TRIGGERSYSID`

### TMG_ImpClrncs_LocationsUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/locations/TMG_ImpClrncs_LocationsUserExit.java`
- **Module**: `app/locations`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 111
- **Description**: Does the following:
- **Key Methods**: `setUserValueIn`
- **References**: `TMG_LEGACYWONUM`, `TMG_WONUM`

### TMG_SndAsset_LocationsUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/locations/TMG_SndAsset_LocationsUserExit.java`
- **Module**: `app/locations`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 138
- **Description**: This class will be used to trigger an event
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_BT_SndAsset`, `TMG_LOC_SC_SPECIALINDLOCS`, `TMG_LSNDFIELDLIST`, `TMG_PC_MXASSET`, `TMG_SIID`, `TMG_SPECIALINDLOCS`

### TMG_SndLoc_LocationsUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/locations/TMG_SndLoc_LocationsUserExit.java`
- **Module**: `app/locations`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 47
- **Description**: This class sets some values in the outbound Locations
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_DEEPLINK`, `TMG_LOCOWNER`

### TMG_MR_MRInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/mr/TMG_MR_MRInProcess.java`
- **Module**: `app/mr`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `StatefulMicSetIn`
- **LOC**: 730
- **Description**: Integration processing class to set MR status to "APPR" when
- **Key Methods**: `sendSpecialEmail`, `checkAdditionalRules`, `getEmailAddrFromStoreloc`, `getMXItemNum`
- **References**: `TMG_ACTIONCODE`, `TMG_ITEMNUM`, `TMG_ITEMTYPE`, `TMG_JOBID`, `TMG_LEGACYITEM`, `TMG_LEGITEMNUM`

### TMG_SndEmp_PersonInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/person/TMG_SndEmp_PersonInProcess.java`
- **Module**: `app/person`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MaxPersonProcess`
- **LOC**: 196
- **Description**: Custom inbound processing class for SendEmployee integration.
- **Key Methods**: `setAdditionalData`, `checkNullSCId`, `checkDuplicateSCId`, `checkSupervisor`
- **References**: `TMG_SCID`

### TMG_POXmit_POUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/po/TMG_POXmit_POUserExit.java`
- **Module**: `app/po`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 140
- **Description**: When the poline type is ITEM and manufacturer & manufacturer
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_EQUIPNUM`, `TMG_IfaceUtil`, `TMG_MANFPARTNBR`, `TMG_MFGANDPARTNUMLST`, `TMG_MFGPARTNUM`, `TMG_MFGPARTNUMLST`

### TMG_BuyerQuest_PRUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/pr/TMG_BuyerQuest_PRUserExit.java`
- **Module**: `app/pr`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 63
- **Description**: Set the cool security token and and other properties in
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_APG_BuyerQuest`, `TMG_COOLSECTOKEN`, `TMG_CoolSecurityUtil`, `TMG_ES_MXPR_BQ`, `TMG_MKTPLCAPGPOOMURL`, `TMG_MKTPLCAPP`

### TMG_SndPR_PRUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/pr/TMG_SndPR_PRUserExit.java`
- **Module**: `app/pr`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 50
- **Description**: UserExit class for P2P-I01.
- **Key Methods**: `setUserValueIn`
- **References**: `TMG_CHARGEDEPT`, `TMG_CHARGEDEPTDESC`, `TMG_DEBITO`, `TMG_DEBITODESC`, `TMG_InvUtil`, `TMG_MXPRUser`

### TMG_MXReceiptOutProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/rcv/TMG_MXReceiptOutProcess.java`
- **Module**: `app/rcv`
- **Type**: OutProcess → Publish Channel — Outbound Processing
- **Extends**: `MoutRCVProcess`
- **LOC**: 30
- **Description**: Integration processing class to allow MIF AutoExport to work
- **Key Methods**: `checkBusinessRules`

### TMG_SendRFQ_RFQUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/rfq/TMG_SendRFQ_RFQUserExit.java`
- **Module**: `app/rfq`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 219
- **Key Methods**: `setUserValueIn`, `setUserValueOut`
- **References**: `TMG_INVVNDRMFG`, `TMG_INVVNDRMG`, `TMG_MANUFACTURERNUM`, `TMG_MFGPARTNUM`, `TMG_RFQTEMPLATE`

### TMG_SndAsset_SCCaswappsUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/tmg_caswapps/TMG_SndAsset_SCCaswappsUserExit.java`
- **Module**: `app/tmg_caswapps`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 33
- **Description**: This class will be used to trigger an event
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_ASSETNUM`, `TMG_BT_SndAsset`, `TMG_CASWAPPS`, `TMG_PC_MXASSET`, `TMG_SITEID`

### TMG_ImpClrncs_SCClearanceUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/tmg_clearance/TMG_ImpClrncs_SCClearanceUserExit.java`
- **Module**: `app/tmg_clearance`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 58
- **Description**: Class is used to set the value of TMG_WONUM
- **Key Methods**: `setUserValueIn`
- **References**: `TMG_CLEARANCENUM`, `TMG_LEGACYWONUM`, `TMG_WONUM`

### TMG_ExpWO_SCSupportOutProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/tmg_support/TMG_ExpWO_SCSupportOutProcess.java`
- **Module**: `app/tmg_support`
- **Type**: OutProcess → Publish Channel — Outbound Processing
- **Extends**: `MicSetOut`
- **LOC**: 88
- **Key Methods**: `checkBusinessRules`
- **References**: `TMG_BT_ExpWOs`, `TMG_CheckBusinessRulesForSupport`, `TMG_CheckBusinessRulesForSupportMbo`, `TMG_LSNDSPPTTYPES`, `TMG_SUPPORT`, `TMG_SUPPORTTYPE`

### TMG_SndWO_SCSupportOutProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/tmg_support/TMG_SndWO_SCSupportOutProcess.java`
- **Module**: `app/tmg_support`
- **Type**: OutProcess → Publish Channel — Outbound Processing
- **Extends**: `MicSetOut`
- **LOC**: 88
- **Key Methods**: `checkBusinessRules`
- **References**: `TMG_BT_SndWO`, `TMG_CheckBusinessRulesForSupport`, `TMG_CheckBusinessRulesForSupportMbo`, `TMG_LSNDSPPTTYPES`, `TMG_SUPPORT`, `TMG_SUPPORTTYPE`

### TMG_ImpTS_SCTSInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/tmg_ts/TMG_ImpTS_SCTSInProcess.java`
- **Module**: `app/tmg_ts`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `MicSetIn`
- **LOC**: 332
- **Description**: Integration processing class to validate the timesheet
- **Key Methods**: `checkAdditionalRules`
- **References**: `TMG_ADDRTYPE`, `TMG_BT_ImpTS`, `TMG_CONTRINVOICENUM`, `TMG_CRAFT`, `TMG_DESCRIPTION`, `TMG_EMAIL`

### TMG_Services_SRUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/sr/TMG_Services_SRUserExit.java`
- **Module**: `app/sr`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `ScriptUserExit`
- **LOC**: 88
- **Key Methods**: `setUserValueIn`
- **References**: `TMG_CRTYPE`, `TMG_RESPMGR`, `TMG_SRRemote`, `TMG_SRSetRemote`

### TMG_IKS_WorkorderEventFilter
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_IKS_WorkorderEventFilter.java`
- **Module**: `app/workorder`
- **Type**: EventFilter → Publish Channel — Event Filter
- **Extends**: `TMG_CommonEventFilter`
- **LOC**: 51
- **Description**: This class allows outbound IKS Workorder transactions to be
- **Key Methods**: `stopRecurrence`
- **References**: `TMG_CommonEventFilter`, `TMG_LSNDRCRTRGRSYSID`, `TMG_TBL_IKS`, `TMG_TRIGGERSYSID`

### TMG_NtfyWO_WorkorderEventFilter
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_NtfyWO_WorkorderEventFilter.java`
- **Module**: `app/workorder`
- **Type**: EventFilter → Publish Channel — Event Filter
- **Extends**: `TMG_CommonEventFilter`
- **LOC**: 64
- **Description**: This class allows outbound Workorder transactions to be
- **Key Methods**: `stopRecurrence`
- **References**: `TMG_BT_NtfyWO`, `TMG_CommonEventFilter`, `TMG_LSNDRCRSNDRSYSID`, `TMG_LSNDRCRTRGRSYSID`, `TMG_TRIGGERSYSID`

### TMG_SndWO_WorkorderEventFilter
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_SndWO_WorkorderEventFilter.java`
- **Module**: `app/workorder`
- **Type**: EventFilter → Publish Channel — Event Filter
- **Extends**: `TMG_CommonEventFilter`
- **LOC**: 61
- **Description**: This class allows outbound Workorder transactions to be
- **Key Methods**: `stopRecurrence`
- **References**: `TMG_BT_SndWO`, `TMG_CommonEventFilter`, `TMG_LSNDRCRSNDRSYSID`, `TMG_LSNDRCRTRGRSYSID`, `TMG_TRIGGERSYSID`

### TMG_SndWO_WorkorderInProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_SndWO_WorkorderInProcess.java`
- **Module**: `app/workorder`
- **Type**: InProcess → Enterprise Service — Inbound Processing
- **Extends**: `StatefulMicSetIn`
- **LOC**: 266
- **Description**: This class is merging of 3 WO inbound interfaces.
- **References**: `TMG_BT_SndWO`, `TMG_DAILYSCHEDTOOL`, `TMG_FORCEDOUTAGE`, `TMG_LIPRMVUNSCHDFLDPV`, `TMG_MESSAGEDATETIME`, `TMG_OUTAGEID`

### TMG_NtfyWO_WorkorderOutProcess
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_NtfyWO_WorkorderOutProcess.java`
- **Module**: `app/workorder`
- **Type**: OutProcess → Publish Channel — Outbound Processing
- **Extends**: `MicSetOut`
- **LOC**: 88
- **Description**: Allow WAPPR status to be processed if status was ever APPR.
- **Key Methods**: `checkBusinessRules`
- **References**: `TMG_BT_NtfyWO`, `TMG_LSNDGTSTATUS`

### TMG_BuyerQuest_WorkorderUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_BuyerQuest_WorkorderUserExit.java`
- **Module**: `app/workorder`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 63
- **Description**: Set the cool security token and and other properties in
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_APG_BuyerQuest`, `TMG_COOLSECTOKEN`, `TMG_CoolSecurityUtil`, `TMG_ES_MXWORKORDER_BQ`, `TMG_MKTPLCAPGPOOMURL`, `TMG_MKTPLCAPP`

### TMG_NtfyWO_WorkorderUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_NtfyWO_WorkorderUserExit.java`
- **Module**: `app/workorder`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 455
- **Description**: UserExit class for WorkorderSync Integration between Maximo and
- **Key Methods**: `setUserValueOut`, `setImplicitRelationShips`, `setExplicitRelationShips`, `getWorkOrderSpec`, `setRelatedWonums`, `setSpecialIndLocationSiids`
- **References**: `TMG_BUILDING`, `TMG_ELEVATION`, `TMG_EOOSLIST`, `TMG_EVALUATIONSTAT`, `TMG_FILLWOVALEUS`, `TMG_IfaceUtil`

### TMG_SndWO_WorkorderUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/app/workorder/TMG_SndWO_WorkorderUserExit.java`
- **Module**: `app/workorder`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 101
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_APPROVALDATE`, `TMG_APPROVEDWOSTATUS`, `TMG_DEEPLINK`, `TMG_IfaceUtil`, `TMG_STATUSHISTORY`, `TMG_SUPPORTTYPE`

### TMG_JMSQueueCronTask
- **File**: `TMGMaximo/businessobjects/tmg/iface/jms/TMG_JMSQueueCronTask.java`
- **Module**: `jms`
- **Type**: CronTask → Cron Task (SCRIPTCRONTASK)
- **Extends**: `JMSQueueCronTask`
- **LOC**: 186
- **Key Methods**: `killConsumer`, `cronAction`

### TMG_DBMsgTracker
- **File**: `TMGMaximo/businessobjects/tmg/iface/mic/TMG_DBMsgTracker.java`
- **Module**: `mic`
- **Type**: Other → MBO Extension / Custom Processing
- **Extends**: `DBMsgTracker`
- **LOC**: 72
- **Description**: This class extends the base message tracking functionality.
- **Key Methods**: `trackMessage`

### TMG_DefaultHttpExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/router/TMG_DefaultHttpExit.java`
- **Module**: `router`
- **Type**: Other → MBO Extension / Custom Processing
- **Extends**: `DefaultHTTPExit`
- **LOC**: 255
- **Description**: This is a custom class used for getting a Cool Security token
- **Key Methods**: `getMxEnvironment`
- **References**: `TMG_CoolSecurityUtil`

### TMG_MIFAutoExportDataCron
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_MIFAutoExportDataCron.java`
- **Module**: `util`
- **Type**: CronTask → Cron Task (SCRIPTCRONTASK)
- **Extends**: `SimpleCronTask`
- **Implements**: `MboConstants`
- **LOC**: 299
- **Description**: This cron task is used for processing the messages from
- **Key Methods**: `cronAction`, `getCurrentParameterValue`
- **References**: `TMG_ExportData`, `TMG_ROUTING`, `TMG_TMGUtil`

### TMG_MIFAutoImportDataCronTask
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_MIFAutoImportDataCronTask.java`
- **Module**: `util`
- **Type**: CronTask → Cron Task (SCRIPTCRONTASK)
- **Extends**: `SimpleCronTask`
- **LOC**: 301
- **Description**: This cron task is used to import the XML files from
- **Key Methods**: `start`, `stop`, `setCrontaskInstance`, `cronAction`, `processData`

### TMG_MIFMaximoIntMonCronTask
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_MIFMaximoIntMonCronTask.java`
- **Module**: `util`
- **Type**: CronTask → Cron Task (SCRIPTCRONTASK)
- **Extends**: `SimpleCronTask`
- **LOC**: 426
- **Description**: This crontask class triggers the intergation monitor
- **Key Methods**: `cronAction`
- **References**: `TMG_BT_MIM_SO`, `TMG_BT_MIM_SOE`, `TMG_BT_MIM_SOI`, `TMG_BT_MIM_SOM`, `TMG_BT_MIM_SOP`, `TMG_BT_MIM_SOWM`

### TMG_MIFScheduledExportCronTask
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_MIFScheduledExportCronTask.java`
- **Module**: `util`
- **Type**: CronTask → Cron Task (SCRIPTCRONTASK)
- **Extends**: `SimpleCronTask`
- **LOC**: 126
- **Description**: Crontask to export the data from a given where clause.
- **Key Methods**: `cronAction`
- **References**: `TMG_IfaceUtil`, `TMG_TMGUtil`

### TMG_QueueMonitorConfigCron
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_QueueMonitorConfigCron.java`
- **Module**: `util`
- **Type**: CronTask → Cron Task (SCRIPTCRONTASK)
- **Extends**: `SimpleCronTask`
- **LOC**: 28
- **Description**: This crontask sets the description for the Queue monitor
- **Key Methods**: `cronAction`

### TMG_MXObjectDeployer_AttributeUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_MXObjectDeployer_AttributeUserExit.java`
- **Module**: `util`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 68
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_MODMAXATTRCFG`, `TMG_MODMAXATTRCFGSet`, `TMG_MODMAXOBJATTRCFG`, `TMG_MODMAXOBJECTCFG`

### TMG_MXObjectDeployer_CommonUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_MXObjectDeployer_CommonUserExit.java`
- **Module**: `util`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 89
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_LIPPCACTNOVRDLST`, `TMG_LipPCActnOvrdListControl`, `TMG_VIPPCACTNDFLT`

### TMG_TriggerUserExit
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_TriggerUserExit.java`
- **Module**: `util`
- **Type**: UserExit → Publish/Enterprise Service — User Exit
- **Extends**: `UserExit`
- **LOC**: 43
- **Description**: This is a generic class to export the transaction to a primary
- **Key Methods**: `setUserValueOut`
- **References**: `TMG_IfaceUtil`

### TMG_CoolSecurityUtil
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_CoolSecurityUtil.java`
- **Module**: `util`
- **Type**: Utility → Shared Utility (import as module)
- **Extends**: `—`
- **LOC**: 355
- **Key Methods**: `authenticateToken`, `getCachedTokenForMaximo`, `getCachedTokenForBuyerQuest`, `getToken`
- **References**: `TMG_IfaceUtil`

### TMG_IfaceUtil
- **File**: `TMGMaximo/businessobjects/tmg/iface/util/TMG_IfaceUtil.java`
- **Module**: `util`
- **Type**: Utility → Shared Utility (import as module)
- **Extends**: `—`
- **LOC**: 956
- **Description**: Custom integration utility class for all the common methods
- **Key Methods**: `buildDeepLink`, `createCommaDelimited`, `checkClientTrusted`, `checkServerTrusted`, `evaluateTrimmingOfAttrValues`, `exportData`, `getMxSystemPropertyValue`, `triggerExportToPrimaryPubCh`
- **References**: `TMG_CoolSecurityUtil`, `TMG_LIPTRGPUBCHWHERE`, `TMG_LIPTRIMATTR`, `TMG_LchgattrListControl`, `TMG_PC_MXSUPPORTTRG`, `TMG_TRIGGERACTION`

---

## Utility Dependencies

Which integration classes depend on the shared utility classes. Convert utilities first.

**`TMG_IfaceUtil`** — used by 8 classes:
  - `TMG_ContractXmit_ContractUserExit`
  - `TMG_CoolSecurityUtil`
  - `TMG_MIFScheduledExportCronTask`
  - `TMG_NtfyWO_WorkorderUserExit`
  - `TMG_POXmit_POUserExit`
  - `TMG_SndWO_WorkorderUserExit`
  - `TMG_TriggerUserExit`
  - `TMG_TrimAttrUserExit`

**`TMG_InvUtil`** — used by 1 classes:
  - `TMG_SndPR_PRUserExit`

**`TMG_CoolSecurityUtil`** — used by 4 classes:
  - `TMG_BuyerQuest_PRUserExit`
  - `TMG_BuyerQuest_WorkorderUserExit`
  - `TMG_DefaultHttpExit`
  - `TMG_IfaceUtil`

---

## Suggested Conversion Order


### Wave 1 — Foundation (convert first)
Shared utilities that other integration scripts depend on.

| # | Class | Type | Why First |
|---|-------|------|-----------|
| 1 | `TMG_ExternalService` | Utility | Shared dependency for other integration scripts |
| 2 | `TMG_InvUtil` | Utility | Shared dependency for other integration scripts |
| 3 | `TMG_WOUtil` | Utility | Shared dependency for other integration scripts |
| 4 | `TMG_CoolSecurityUtil` | Utility | Shared dependency for other integration scripts |
| 5 | `TMG_IfaceUtil` | Utility | Shared dependency for other integration scripts |

### Wave 2 — Common Integration (shared across modules)
Classes in `app/common/` used by multiple integration channels.

| # | Class | Type | Why |
|---|-------|------|-----|
| 1 | `TMG_CommonUserExit` | UserExit | Common integration logic |
| 2 | `TMG_NtfyWO_CommonOutProcess` | OutProcess | Common integration logic |
| 3 | `TMG_POSTServiceResourceProcessor` | Other | Common integration logic |
| 4 | `TMG_SPORTtoMXMtr_XMETERInProcess` | InProcess | Common integration logic |
| 5 | `TMG_SndMeterData_XMETERInProcess` | InProcess | Common integration logic |
| 6 | `TMG_TrimAttrUserExit` | UserExit | Common integration logic |

### Wave 3 — Workorder Integration (highest volume)
Workorder is the most complex integration module.

| # | Class | Type |
|---|-------|------|
| 1 | `TMG_BuyerQuest_WorkorderUserExit` | UserExit |
| 2 | `TMG_IKS_WorkorderEventFilter` | EventFilter |
| 3 | `TMG_NtfyWO_WorkorderEventFilter` | EventFilter |
| 4 | `TMG_NtfyWO_WorkorderOutProcess` | OutProcess |
| 5 | `TMG_NtfyWO_WorkorderUserExit` | UserExit |
| 6 | `TMG_SndWO_WorkorderEventFilter` | EventFilter |
| 7 | `TMG_SndWO_WorkorderInProcess` | InProcess |
| 8 | `TMG_SndWO_WorkorderUserExit` | UserExit |

### Wave 4 — Remaining Modules
All other integration modules in priority order.

| # | Module | Files | Classes |
|---|--------|-------|---------|
| 1 | `app/compmaster` | 1 | `TMG_SndComp_CompmasterUserExit` |
| 2 | `app/contract` | 2 | `TMG_ContractXmit_ContractUserExit`, `TMG_ImpLabRates_ContractInProcess` |
| 3 | `app/crontaskdef` | 1 | `TMG_MOD_CronTaskDefUserExit` |
| 4 | `app/intmsgtrk` | 1 | `TMG_MaxIntMsgTrk` |
| 5 | `app/invbalances` | 1 | `TMG_SndInvBal_InvbalancesUserExit` |
| 6 | `app/inventory` | 4 | `TMG_ImpMM_InventoryInProcess`, `TMG_ItmInv_InvCostInProcess`, `TMG_SndIssXfers_MatrectransInProcess`, `TMG_SndIssXfers_MatrectransUserExit` |
| 7 | `app/invusage` | 1 | `TMG_SndInvUsg_MaxInvUseProcess` |
| 8 | `app/item` | 1 | `TMG_ItmInv_ItemOrgInfoUserExit` |
| 9 | `app/labor` | 1 | `TMG_SndLab_LaborInProcess` |
| 10 | `app/locations` | 6 | `TMG_ImpClrncs_LocationsUserExit`, `TMG_ImpConstrDsgns_LocationsInProcess`, `TMG_SndAsset_LocationsUserExit`, `TMG_SndLoc_LocationsEventFilter`, `TMG_SndLoc_LocationsInProcess`, `TMG_SndLoc_LocationsUserExit` |
| 11 | `app/mr` | 1 | `TMG_MR_MRInProcess` |
| 12 | `app/person` | 1 | `TMG_SndEmp_PersonInProcess` |
| 13 | `app/po` | 1 | `TMG_POXmit_POUserExit` |
| 14 | `app/pr` | 2 | `TMG_BuyerQuest_PRUserExit`, `TMG_SndPR_PRUserExit` |
| 15 | `app/rcv` | 1 | `TMG_MXReceiptOutProcess` |
| 16 | `app/rfq` | 1 | `TMG_SendRFQ_RFQUserExit` |
| 17 | `app/tmg_caswapps` | 1 | `TMG_SndAsset_SCCaswappsUserExit` |
| 18 | `app/tmg_clearance` | 1 | `TMG_ImpClrncs_SCClearanceUserExit` |
| 19 | `app/tmg_support` | 2 | `TMG_ExpWO_SCSupportOutProcess`, `TMG_SndWO_SCSupportOutProcess` |
| 20 | `app/tmg_ts` | 1 | `TMG_ImpTS_SCTSInProcess` |
| 21 | `app/sr` | 1 | `TMG_Services_SRUserExit` |
| 22 | `jms` | 1 | `TMG_JMSQueueCronTask` |
| 23 | `mic` | 1 | `TMG_DBMsgTracker` |
| 24 | `router` | 1 | `TMG_DefaultHttpExit` |

### Wave 5 — Integration Cron Tasks & Infrastructure
Cron tasks and infrastructure classes in `util/` and `jms/`.

| # | Class | Type | Description |
|---|-------|------|-------------|
| 1 | `TMG_MIFAutoExportDataCron` | CronTask | This cron task is used for processing the messages from |
| 2 | `TMG_MIFAutoImportDataCronTask` | CronTask | This cron task is used to import the XML files from |
| 3 | `TMG_MIFMaximoIntMonCronTask` | CronTask | This crontask class triggers the intergation monitor |
| 4 | `TMG_MIFScheduledExportCronTask` | CronTask | Crontask to export the data from a given where clause. |
| 5 | `TMG_QueueMonitorConfigCron` | CronTask | This crontask sets the description for the Queue monitor |
| 6 | `TMG_JMSQueueCronTask` | CronTask |  |
