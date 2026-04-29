# TMG Object Inventory — Java Files Needing Conversion

> Auto-generated from `maxobjectcfg.csv` and `maxattributecfg.csv`
> Cross-referenced with Java files in `TMGMaximo/`
> Includes all four class variants per object: **MBO**, **Remote**, **Set**, **SetRemote**
> **Date**: 2026-02-24

## Summary

| Metric | Count |
|--------|-------|
| TMG objects (custom MboSet registered) | 112 |
| Standard objects with TMG field validators | 54 |
| Total objects needing TMG work | 166 |
| TMG field validator bindings | 377 |
| Unique field validator classes with .java | 51 |
| **Total actionable Java files on disk** | **191** |

### MBO Class Family Breakdown (112 TMG objects)

| Variant | Files Found | DB Registration Only |
|---------|-------------|---------------------|
| **MBO** (base class) | 65 | 47 |
| **Remote** (EJB interface) | 25 | 87 |
| **Set** (collection class) | 30 | 82 |
| **SetRemote** (remote set interface) | 20 | 92 |
| **Total MBO family files on disk** | **140** | |

> **Note**: Remote and SetRemote interfaces are EJB artifacts. In MAS 9, these are
> typically **not converted** to automation scripts — they are either retained as-is
> for Java 17 compilation or eliminated if the MBO converts to a script.

**Legend**: `[FILE]` = Java file exists on disk | `[REG]` = Registered in DB but no .java | `[N/A]` = No registration found

---

## Per-Object Inventory

### ASSET
*The ASSET Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusAsset` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_PlusAsset.java` |
| **Remote** | `TMG_PlusAssetRemote` | [N/A] | — |
| **Set** | `TMG_PlusAssetSet` | [REG] | — |
| **SetRemote** | `TMG_PlusAssetSetRemote` | [N/A] | — |

### ASSOCCONTINPUT
*Non-Persistent object to show the contract detail.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_AssocContInput` | [REG] | — |
| **Remote** | `TMG_AssocContInputRemote` | [N/A] | — |
| **Set** | `TMG_AssocContInputSet` | [REG] | — |
| **SetRemote** | `TMG_AssocContInputSetRemote` | [N/A] | — |

### CHANGECAPSTATUS
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CAPITALACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### COMMLOG
*The Communication Log Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_CommLog` | [REG] | — |
| **Remote** | `TMG_CommLogRemote` | [N/A] | — |
| **Set** | `TMG_CommLogSet` | [REG] | — |
| **SetRemote** | `TMG_CommLogSetRemote` | [N/A] | — |

### COMPANIES
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (6 bindings, 5 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `APCONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `APSUSPENSEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `DISABLED` | `TMG_FldCompanyDisabled` | [FILE] | `TMGMaximo/businessobjects/tmg/app/company/TMG_FldCompanyDisabled.java` |
| `RBNIACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_STATUS` | `TMG_FldCompanyStatus` | [FILE] | `TMGMaximo/businessobjects/tmg/app/company/TMG_FldCompanyStatus.java` |
| `TYPE` | `TMG_FldCompanyType` | [REG] | — |

### COMPANYACCDEF
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (4 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `APCONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `APSUSPENSEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `RBNIACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_STKINVRBNIACCT` | `TMG_FldCompanyAccDefStkInvRBNICAcct` | [REG] | — |

### CONTRACTAUTH
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `AUTHSITEID` | `TMG_FldContractAuthSiteID` | [REG] | — |

### CONTRACTLINE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (4 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `INSPECTIONREQUIRED` | `TMG_FldContractLineInspectionRequired` | [REG] | — |
| `ITEMNUM` | `TMG_FldContractLineItemNum` | [REG] | — |
| `LINETYPE` | `TMG_FldContractLineLineType` | [REG] | — |
| `TMG_GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### CREATERELINPUT
*Parameters for Release creation from Contracts.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_CreateRelInput` | [REG] | — |
| **Remote** | `TMG_CreateRelInputRemote` | [N/A] | — |
| **Set** | `TMG_CreateRelInputSet` | [REG] | — |
| **SetRemote** | `TMG_CreateRelInputSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `SITEID` | `TMG_FldCreateRelInputSiteID` | [REG] | — |

### GROUPUSER
*Defines a user's membership in one or more Groups*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_GroupUser` | [REG] | — |
| **Remote** | `TMG_GroupUserRemote` | [N/A] | — |
| **Set** | `TMG_GroupUserSet` | [REG] | — |
| **SetRemote** | `TMG_GroupUserSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GROUPNAME` | `TMG_FldGroupUserGroupName` | [REG] | — |

### INCIDENT
*The incident view*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Incident` | [FILE] | `TMGMaximo/businessobjects/tmg/app/ticket/TMG_Incident.java` |
| **Remote** | `TMG_IncidentRemote` | [N/A] | — |
| **Set** | `TMG_IncidentSet` | [REG] | — |
| **SetRemote** | `TMG_IncidentSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `LOCATION` | `TMG_FldTKLoc` | [REG] | — |

### INVADJUSTMENT
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (3 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INVCOSTADJACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `SHRINKAGEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### INVBALANCES
*The Inventory Balances Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvBalances` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvBalances.java` |
| **Remote** | `TMG_InvBalancesRemote` | [N/A] | — |
| **Set** | `TMG_InvBalancesSet` | [REG] | — |
| **SetRemote** | `TMG_InvBalancesSetRemote` | [N/A] | — |

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTROLACC` | `TMG_FldInvBalancesFullGLAccount` | [REG] | — |
| `SHRINKAGEACC` | `TMG_FldInvBalancesFullGLAccount` | [REG] | — |

### INVCOST
*Inventory Cost*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvCost` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvCost.java` |
| **Remote** | `TMG_InvCostRemote` | [N/A] | — |
| **Set** | `TMG_InvCostSet` | [REG] | — |
| **SetRemote** | `TMG_InvCostSetRemote` | [N/A] | — |

**Field Validators** (3 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `CONTROLACCOUNT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INVCOSTADJACCOUNT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### INVENTORY
*The Inventory Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusInventory` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusInventory.java` |
| **Remote** | `TMG_PlusInventoryRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusInventoryRemote.java` |
| **Set** | `TMG_PlusInventorySet` | [REG] | — |
| **SetRemote** | `TMG_PlusInventorySetRemote` | [N/A] | — |

**Field Validators** (5 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `MINLEVEL` | `TMG_PlusFldMinLevel` | [REG] | — |
| `ORDERQTY` | `TMG_PlusFldOrderQty` | [REG] | — |
| `TMG_ONORDERQTY` | `TMG_PlusFldInventorySCOnOrderQty` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusFldInventorySCOnOrderQty.java` |
| `VENDOR` | `TMG_FldInventoryVendor` | [REG] | — |

### INVOICE
*The Invoice Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Invoice` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_Invoice.java` |
| **Remote** | `TMG_InvoiceRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoiceRemote.java` |
| **Set** | `TMG_InvoiceSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoiceSet.java` |
| **SetRemote** | `TMG_InvoiceSetRemote` | [N/A] | — |

**Field Validators** (10 bindings, 9 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `APCONTROLACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `APSUSPENSEACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `CONTRACTREFNUM` | `TMG_FldInvoiceContractRefNum` | [REG] | — |
| `PONUM` | `TMG_FldInvoicePONum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_FldInvoicePONum.java` |
| `TAX1GL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TAX2GL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TAX3GL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TAX4GL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TAX5GL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `VENDOR` | `TMG_FldInvoiceVendor` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_FldInvoiceVendor.java` |

### INVOICECOST
*The Invoice Cost Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvoiceCost` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoiceCost.java` |
| **Remote** | `TMG_InvoiceCostRemote` | [N/A] | — |
| **Set** | `TMG_InvoiceCostSet` | [REG] | — |
| **SetRemote** | `TMG_InvoiceCostSetRemote` | [N/A] | — |

### INVOICELINE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTREFNUM` | `TMG_FldInvoiceLineContractRefNum` | [REG] | — |
| `PONUM` | `TMG_FldInvoiceLinePONum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_FldInvoiceLinePONum.java` |

### INVRESERVE
*The Inventory Reserve Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvReserve` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvReserve.java` |
| **Remote** | `TMG_InvReserveRemote` | [N/A] | — |
| **Set** | `TMG_InvReserveSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvReserveSet.java` |
| **SetRemote** | `TMG_InvReserveSetRemote` | [N/A] | — |

### INVTRANS
*The INVTRANS Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvTrans` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvTrans.java` |
| **Remote** | `TMG_InvTransRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvTransRemote.java` |
| **Set** | `TMG_InvTransSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvTransSet.java` |
| **SetRemote** | `TMG_InvTransSetRemote` | [N/A] | — |

### INVUSECHANGESTATUS
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `STATUS` | `TMG_FldInvUseChangeStatusStatus` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/virtual/TMG_FldInvUseChangeStatusStatus.java` |

### INVUSELINE
*Inventory Usage Lines*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvUseLine` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLine.java` |
| **Remote** | `TMG_InvUseLineRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLineRemote.java` |
| **Set** | `TMG_InvUseLineSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLineSet.java` |
| **SetRemote** | `TMG_InvUseLineSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLineSetRemote.java` |

**Field Validators** (2 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_ROTASSETRFND` | `TMG_FldMatUseTransSCRotAssetRfnd` | [REG] | — |

### INVVENDOR
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `VENDOR` | `TMG_FldInvVendorVendor` | [REG] | — |

### ISSUECURRENTITEM
*Non-persistent table for "Issue Current Item" page*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_IssueCurrentItem` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/virtual/TMG_IssueCurrentItem.java` |
| **Remote** | `TMG_IssueCurrentItemRemote` | [N/A] | — |
| **Set** | `TMG_IssueCurrentItemSet` | [REG] | — |
| **SetRemote** | `TMG_IssueCurrentItemSetRemote` | [N/A] | — |

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ISSUETYPE` | `TMG_FldIssueCurrentItemIssueType` | [REG] | — |
| `STORELOC` | `TMG_FldIssueCurrentItemStoreloc` | [REG] | — |

### ITEM
*The ITEM Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusItem` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusItem.java` |
| **Remote** | `TMG_PlusItemRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusItemRemote.java` |
| **Set** | `TMG_PlusItemSet` | [REG] | — |
| **SetRemote** | `TMG_PlusItemSetRemote` | [N/A] | — |

**Field Validators** (4 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVBLBALANCE` | `FldSC_AvblBalanceItem` | [REG] | — |
| `TMG_AVGCOST` | `FldSC_AvgCostItem` | [REG] | — |
| `TMG_CURBALTOTAL` | `FldSC_CurBalanceTotalItem` | [REG] | — |
| `TMG_RESERVEDQTY` | `FldSC_ReservedQtyItem` | [REG] | — |

### ITEMORGINFO
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (6 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVBLBALANCE` | `FldSC_AvblBalanceItemOrgInfo` | [REG] | — |
| `TMG_AVGCOST` | `FldSC_AvgCostItemOrgInfo` | [FILE] | `TMGMaximo/businessobjects/tmg/app/item/FldSC_AvgCostItemOrgInfo.java` |
| `TMG_CAPITALACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_CAPITALIZED` | `TMG_PlusFldSCCapitalized` | [REG] | — |
| `TMG_CURBALTOTAL` | `FldSC_CurBalanceTotalItemOrgInfo` | [REG] | — |
| `TMG_RESERVEDQTY` | `FldSC_ReservedQtyItemOrgInfo` | [REG] | — |

### ITEMSTRUCT
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ROTSUSPACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### JOBMATERIAL
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldJobMaterialItemNum` | [REG] | — |

### JOBPLAN
*The JOBPLAN Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusVJobPlan` | [REG] | — |
| **Remote** | `TMG_PlusVJobPlanRemote` | [N/A] | — |
| **Set** | `TMG_PlusVJobPlanSet` | [REG] | — |
| **SetRemote** | `TMG_PlusVJobPlanSetRemote` | [N/A] | — |

### JOBSERVICE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldJobServicesItemnum` | [REG] | — |

### JOBTASK
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (6 bindings, 6 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |

### JOBTOOL
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldJobToolToolNum` | [REG] | — |

### JPASSETSPLINK
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldJpAssetSpLinkItemnum` | [REG] | — |

### LABORVIEW
*View for Labor Rate Contracts.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_LaborView` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/labor/TMG_LaborView.java` |
| **Remote** | `TMG_LaborViewRemote` | [N/A] | — |
| **Set** | `TMG_LaborViewSet` | [REG] | — |
| **SetRemote** | `TMG_LaborViewSetRemote` | [N/A] | — |

### LABTRANS
*The LABTRANS Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusVLabTrans` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTrans.java` |
| **Remote** | `TMG_PlusVLabTransRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTransRemote.java` |
| **Set** | `TMG_PlusVLabTransSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTransSet.java` |
| **SetRemote** | `TMG_PlusVLabTransSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTransSetRemote.java` |

### LEASEVIEW
*View that combines the CONTRACT and CONTRACTLEASE*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_LeaseView` | [REG] | — |
| **Remote** | `TMG_LeaseViewRemote` | [N/A] | — |
| **Set** | `TMG_LeaseViewSet` | [REG] | — |
| **SetRemote** | `TMG_LeaseViewSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `LEASESUSPACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### LEASEVIEWLINE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldLeaseViewLineItemNum` | [REG] | — |

### LOCATIONS
*The Locations Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusLocation` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/location/TMG_PlusLocation.java` |
| **Remote** | `TMG_PlusLocationRemote` | [N/A] | — |
| **Set** | `TMG_PlusLocationSet` | [REG] | — |
| **SetRemote** | `TMG_PlusLocationSetRemote` | [N/A] | — |

**Field Validators** (16 bindings, 13 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `CURVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INTLABREC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INVCOSTADJACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INVOICEVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `OLDCONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `OLDINVCOSTADJACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `OLDSHRINKAGEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `PLUSCRITICAL` | `TMG_FldPlusCriticality` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/location/TMG_FldPlusCriticality.java` |
| `PURCHVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `RECEIPTVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_MSTRATEGYNUM` | `TMG_FldLocMStrategyNum` | [REG] | — |
| `SHRINKAGEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `STATUS` | `TMG_FldStatus` | [REG] | — |
| `TOOLCONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TYPE` | `TMG_FldLocType` | [REG] | — |

### LOCATIONUSERCUST
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_ISPRIMARYENG` | `TMG_FldIsPrimaryEng` | [REG] | — |

### LOCOPER
*The Functional Location Information Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_LocOper` | [REG] | — |
| **Remote** | `TMG_LocOperRemote` | [N/A] | — |
| **Set** | `TMG_LocOperSet` | [REG] | — |
| **SetRemote** | `TMG_LocOperSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_TRAIN` | `TMG_FldSCTrain` | [REG] | — |

### MASTERPM
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldMasterPMItemnum` | [REG] | — |

### MASTERVIEW
*View that combines CONTRACT and CONTRACTMASTER*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MasterView` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/master/TMG_MasterView.java` |
| **Remote** | `TMG_MasterViewRemote` | [N/A] | — |
| **Set** | `TMG_MasterViewSet` | [REG] | — |
| **SetRemote** | `TMG_MasterViewSetRemote` | [N/A] | — |

### MATRECTRANS
*The Material Receipt Transaction Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MatRecTrans` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTrans.java` |
| **Remote** | `TMG_MatRecTransRemote` | [N/A] | — |
| **Set** | `TMG_MatRecTransSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransSet.java` |
| **SetRemote** | `TMG_MatRecTransSetRemote` | [N/A] | — |

**Field Validators** (8 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ACCEPTEDQTY` | `TMG_FldMatRecTransAcceptedQty` | [REG] | — |
| `FROMSTORELOC` | `TMG_FldMatRecTransFromStoreLoc` | [REG] | — |
| `ITEMNUM` | `TMG_FldMatRecTransItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_FldMatRecTransItemNum.java` |
| `POLINENUM` | `TMG_FldMatRecTransPoLineNum` | [REG] | — |
| `QUANTITY` | `TMG_FldMatServQuantity` | [REG] | — |
| `RECEIPTQUANTITY` | `TMG_FldMatRecTransReceiptQuantity` | [REG] | — |
| `TMG_SHFGLACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TOSTORELOC` | `TMG_FldMatRecTransToStoreloc` | [REG] | — |

### MATUSETRANS
*The Material Usage Transaction Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MatUseTrans` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatUseTrans.java` |
| **Remote** | `TMG_MatUseTransRemote` | [N/A] | — |
| **Set** | `TMG_MatUseTransSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatUseTransSet.java` |
| **SetRemote** | `TMG_MatUseTransSetRemote` | [N/A] | — |

**Field Validators** (11 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLDEBITACCT` | `TMG_PlusFldMatUseTransGLAcct` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusFldMatUseTransGLAcct.java` |
| `ISSUETYPE` | `TMG_FldMatUseTransIssueType` | [REG] | — |
| `ITEMNUM` | `TMG_FldMatUseTransItemNum` | [REG] | — |
| `MRNUM` | `TMG_FldMatUseTransMRNum` | [REG] | — |
| `POSITIVEQUANTITY` | `TMG_FldMatUseTransPositiveQuantity` | [REG] | — |
| `ROTASSETNUM` | `TMG_FldMatUseTransRotAssetnum` | [REG] | — |
| `TMG_ROTASSETRFND` | `TMG_FldMatUseTransSCRotAssetRfnd` | [REG] | — |
| `TMG_SHF` | `Sc_ShfFld` | [REG] | — |
| `TMG_SHFGLACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_TAXLIABILITY` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `WONUM` | `TMG_FldMatUseTransWoNum` | [REG] | — |

### MAXINTMSGTRK
*Integration Message Tracking*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MaxIntMsgTrk` | [FILE] | `TMGMaximo/businessobjects/tmg/iface/app/intmsgtrk/TMG_MaxIntMsgTrk.java` |
| **Remote** | `TMG_MaxIntMsgTrkRemote` | [N/A] | — |
| **Set** | `TMG_MaxIntMsgTrkSet` | [REG] | — |
| **SetRemote** | `TMG_MaxIntMsgTrkSetRemote` | [N/A] | — |

### MAXUSER
*Users of the system*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MaxUser` | [REG] | — |
| **Remote** | `TMG_MaxUserRemote` | [N/A] | — |
| **Set** | `TMG_MaxUserSet` | [REG] | — |
| **SetRemote** | `TMG_MaxUserSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `USERID` | `TMG_FldMaxUserUserID` | [REG] | — |

### MEASUREPOINT
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `LLJPNUM` | `TMG_FldMeasurePointJPNum` | [REG] | — |
| `ULJPNUM` | `TMG_FldMeasurePointJPNum` | [REG] | — |

### MR
*Material Request*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MR` | [FILE] | `TMGMaximo/businessobjects/tmg/app/mr/TMG_MR.java` |
| **Remote** | `TMG_MRRemote` | [N/A] | — |
| **Set** | `TMG_MRSet` | [REG] | — |
| **SetRemote** | `TMG_MRSetRemote` | [N/A] | — |

**Field Validators** (3 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLDEBITACCT` | `TMG_FldMRGLDebitAcct` | [FILE] | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRGLDebitAcct.java` |
| `LOCATION` | `TMG_FldMRLocation` | [REG] | — |
| `WONUM` | `TMG_FldMRWonum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRWonum.java` |

### MRLINE
*Material Request Line items*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MRLine` | [REG] | — |
| **Remote** | `TMG_MRLineRemote` | [N/A] | — |
| **Set** | `TMG_MRLineSet` | [REG] | — |
| **SetRemote** | `TMG_MRLineSetRemote` | [N/A] | — |

**Field Validators** (7 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTREFNUM` | `TMG_FldContractRefNum` | [REG] | — |
| `GLDEBITACCT` | `TMG_FldMRLineGlDebitAcct` | [FILE] | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRLineGlDebitAcct.java` |
| `ITEMNUM` | `TMG_FldMRLineItemnum` | [REG] | — |
| `LINETYPE` | `TMG_FldMRLineLineType` | [REG] | — |
| `LOCATION` | `TMG_FldMRLineLocation` | [REG] | — |
| `QTY` | `TMG_FldMRLineQty` | [REG] | — |
| `STORELOC` | `TMG_FldMRLineStoreloc` | [FILE] | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRLineStoreloc.java` |

### MXRECEIPT
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_SHFGLACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### ORGANIZATION
*List of Organizational Constraints*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Organization` | [REG] | — |
| **Remote** | `TMG_OrganizationRemote` | [N/A] | — |
| **Set** | `TMG_OrganizationSet` | [REG] | — |
| **SetRemote** | `TMG_OrganizationSetRemote` | [N/A] | — |

**Field Validators** (7 bindings, 5 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVMMAPCODE` | `TMG_FldOrganizationScavmmapcode` | [REG] | — |
| `TMG_DFLTITEMSTATUS` | `TMG_FldDfltItemStatus` | [REG] | — |
| `TMG_SHFGLACCOUNT1` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_SHFGLACCOUNT2` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_SHFGLACCOUNT3` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_SHFGLACCOUNT4` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_TAXLIABILITY` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### PERSON
*The Person Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusVPerson` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPerson.java` |
| **Remote** | `TMG_PlusVPersonRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPersonRemote.java` |
| **Set** | `TMG_PlusVPersonSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPersonSet.java` |
| **SetRemote** | `TMG_PlusVPersonSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPersonSetRemote.java` |

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `DELEGATE` | `TMG_FldPersonDelegate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/person/TMG_FldPersonDelegate.java` |

### PLUSCOMPITEM
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_PlusFldItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusFldItemNum.java` |

### PLUSITEMTERM
*Vendor Qualifications Item Terms and Conditions*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusItemTerm` | [REG] | — |
| **Remote** | `TMG_PlusItemTermRemote` | [N/A] | — |
| **Set** | `TMG_PlusItemTermSet` | [REG] | — |
| **SetRemote** | `TMG_PlusItemTermSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TERMID` | `TMG_PlusFldTermID` | [REG] | — |

### PLUSPERMIT
*View that fetches the Permits*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPermit` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermit.java` |
| **Remote** | `TMG_PlusPermitRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermitRemote.java` |
| **Set** | `TMG_PlusPermitSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermitSet.java` |
| **SetRemote** | `TMG_PlusPermitSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermitSetRemote.java` |

**Field Validators** (10 bindings, 10 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `PERSONGROUP` | `TMG_FldWOPersonGroup` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOPersonGroup.java` |
| `TMG_NEWFNLCONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_NEWSNECONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ZENVIRONMENTAL` | `TMG_FldCommonSC_ZEnvironmental` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |

### PLUSWODUEDATE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `NEWPMDUEDATE` | `TMG_PlusFldNewPMDueDate` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/pm/virtual/TMG_PlusFldNewPMDueDate.java` |

### PM
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (13 bindings, 9 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `PARENT` | `TMG_FldPMParent` | [REG] | — |
| `PLUSNEWNEXTDATE` | `TMG_PlusFldPMPlusNewNextDate` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/pm/virtual/TMG_PlusFldPMPlusNewNextDate.java` |
| `PLUSNEWPMDUEDATE` | `TMG_PlusFldNewPMDueDate` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/pm/virtual/TMG_PlusFldNewPMDueDate.java` |
| `PMNUM` | `TMG_FldPMChild` | [REG] | — |
| `TMG_COMMODITY` | `TMG_FldTkCommodity` | [REG] | — |
| `TMG_COMMODITYGROUP` | `TMG_FldTkCommodityGroup` | [REG] | — |
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ZENVIRONMENTAL` | `TMG_FldCommonSC_ZEnvironmental` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |

### PO
*The PO Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPO` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusPO.java` |
| **Remote** | `TMG_PlusPORemote` | [N/A] | — |
| **Set** | `TMG_PlusPOSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPOSetRemote` | [N/A] | — |

**Field Validators** (5 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTREFNUM` | `TMG_FldPurContractRefNum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurContractRefNum.java` |
| `ORGID` | `TMG_FldPOOrgID` | [REG] | — |
| `PO1` | `TMG_FldPersonID` | [FILE] | `TMGMaximo/businessobjects/tmg/app/person/TMG_FldPersonID.java` |
| `SITEID` | `TMG_FldPOSiteID` | [REG] | — |
| `VENDOR` | `TMG_PlusFldVendor` | [REG] | — |

### POCOST
*Table to hold the distributed cost records*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_POCost` | [REG] | — |
| **Remote** | `TMG_POCostRemote` | [N/A] | — |
| **Set** | `TMG_POCostSet` | [REG] | — |
| **SetRemote** | `TMG_POCostSetRemote` | [N/A] | — |

### POFROMPRINPUT
*Non-persistent table for creating PO from PR*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPOFromPRInput` | [REG] | — |
| **Remote** | `TMG_PlusPOFromPRInputRemote` | [N/A] | — |
| **Set** | `TMG_PlusPOFromPRInputSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPOFromPRInputSetRemote` | [N/A] | — |

### POFROMRFQINPUT
*Non-persistent table for creating PO from RFQ*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPOFromRFQInput` | [REG] | — |
| **Remote** | `TMG_PlusPOFromRFQInputRemote` | [N/A] | — |
| **Set** | `TMG_PlusPOFromRFQInputSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPOFromRFQInputSetRemote` | [N/A] | — |

### POLINE
*The POLINE Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPOLine` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusPOLine.java` |
| **Remote** | `TMG_PlusPOLineRemote` | [N/A] | — |
| **Set** | `TMG_PlusPOLineSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusPOLineSet.java` |
| **SetRemote** | `TMG_PlusPOLineSetRemote` | [N/A] | — |

**Field Validators** (7 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldPurGLCreditAcct` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurGLCreditAcct.java` |
| `ITEMNUM` | `TMG_PlusFldItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusFldItemNum.java` |
| `LINETYPE` | `TMG_FldPurLineType` | [REG] | — |
| `ORDERQTY` | `TMG_FldPurOrderQty` | [REG] | — |
| `ORDERUNIT` | `TMG_FldPurOrderUnit` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurOrderUnit.java` |
| `REQDELIVERYDATE` | `TMG_FldPurDeliveryDate` | [REG] | — |
| `STORELOC` | `TMG_PlusFldPurStoreLoc` | [REG] | — |

### POTERM
*PO Terms and Conditions*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPOTerm` | [REG] | — |
| **Remote** | `TMG_PlusPOTermRemote` | [N/A] | — |
| **Set** | `TMG_PlusPOTermSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPOTermSetRemote` | [N/A] | — |

**Field Validators** (3 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `DESCRIPTION` | `TMG_FldPOTermDescription` | [REG] | — |
| `PLUSITEMNUM` | `TMG_PlusFldPOTermPlusItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusFldPOTermPlusItemNum.java` |
| `TERMID` | `TMG_PlusFldTermId` | [REG] | — |

### PR
*The PR Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPR` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/pr/TMG_PlusPR.java` |
| **Remote** | `TMG_PlusPRRemote` | [N/A] | — |
| **Set** | `TMG_PlusPRSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPRSetRemote` | [N/A] | — |

**Field Validators** (9 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CHANGEBY` | `TMG_FldPersonID` | [FILE] | `TMGMaximo/businessobjects/tmg/app/person/TMG_FldPersonID.java` |
| `CONTRACTREFNUM` | `TMG_FldPurContractRefNum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurContractRefNum.java` |
| `PR1` | `TMG_FldPersonID` | [FILE] | `TMGMaximo/businessobjects/tmg/app/person/TMG_FldPersonID.java` |
| `PRETAXTOTAL` | `TMG_FldPurPreTaxTotal` | [REG] | — |
| `TMG_CONTRACTNUM` | `TMG_FldCPRContractnum` | [REG] | — |
| `TMG_ORIGPRNUM` | `TMG_FldCPROrigPRNum` | [REG] | — |
| `TMG_PONUM` | `TMG_FldCPRPonum` | [REG] | — |
| `TMG_SOLESOURCE` | `TMG_FldSoleSource` | [REG] | — |
| `TOTALCOST` | `TMG_FldPurTotalCostPR` | [REG] | — |

### PRCOST
*Table to hold the distributed cost records*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PRCost` | [REG] | — |
| **Remote** | `TMG_PRCostRemote` | [N/A] | — |
| **Set** | `TMG_PRCostSet` | [REG] | — |
| **SetRemote** | `TMG_PRCostSetRemote` | [N/A] | — |

### PRLINE
*The PRLINE Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPRLine` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/pr/TMG_PlusPRLine.java` |
| **Remote** | `TMG_PlusPRLineRemote` | [N/A] | — |
| **Set** | `TMG_PlusPRLineSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPRLineSetRemote` | [N/A] | — |

**Field Validators** (11 bindings, 5 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTLINENUM` | `TMG_FldPRLineSCContractlinenum` | [REG] | — |
| `GLCREDITACCT` | `TMG_FldPurGLCreditAcct` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurGLCreditAcct.java` |
| `ITEMNUM` | `TMG_PlusFldItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusFldItemNum.java` |
| `LINETYPE` | `TMG_FldPurLineType` | [REG] | — |
| `ORDERUNIT` | `TMG_FldPurOrderUnit` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurOrderUnit.java` |
| `PRNUM` | `TMG_FldPRLinePRNum` | [REG] | — |
| `REFWO` | `TMG_FldPurRefWO` | [REG] | — |
| `TMG_CONTRACTLINENUM` | `TMG_FldPRLineSCContractlinenum` | [REG] | — |
| `TMG_CPRLINETYPE` | `TMG_FldCPRLineType` | [REG] | — |
| `TMG_POLINENUM` | `TMG_FldPRLineSCPOLinenum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/cpr/TMG_FldPRLineSCPOLinenum.java` |
| `WONUM` | `TMG_FldPurWonum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurWonum.java` |

### PROBLEM
*The problem view*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Problem` | [FILE] | `TMGMaximo/businessobjects/tmg/app/ticket/TMG_Problem.java` |
| **Remote** | `TMG_ProblemRemote` | [N/A] | — |
| **Set** | `TMG_ProblemSet` | [REG] | — |
| **SetRemote** | `TMG_ProblemSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `LOCATION` | `TMG_FldTKLoc` | [REG] | — |

### PURCHVIEW
*View that combines the CONTRACT and CONTRACTPURCH*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PurchView` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/purch/TMG_PurchView.java` |
| **Remote** | `TMG_PurchViewRemote` | [N/A] | — |
| **Set** | `TMG_PurchViewSet` | [REG] | — |
| **SetRemote** | `TMG_PurchViewSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTTYPE` | `TMG_FldPurchViewContractType` | [REG] | — |

### QUOTATIONLINE
*Vendor's Quotation Line Item Detail*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusQuotationLine` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLine.java` |
| **Remote** | `TMG_PlusQuotationLineRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLineRemote.java` |
| **Set** | `TMG_PlusQuotationLineSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLineSet.java` |
| **SetRemote** | `TMG_PlusQuotationLineSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLineSetRemote.java` |

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### RECEIPTINPUT
*Information gethering for creating receipt*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ReceiptInput` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInput.java` |
| **Remote** | `TMG_ReceiptInputRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputRemote.java` |
| **Set** | `TMG_ReceiptInputSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputSet.java` |
| **SetRemote** | `TMG_ReceiptInputSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputSetRemote.java` |

### RECEIPTINPUTFIND
*Non-persistent table which has the filter-by col*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ReceiptInputFind` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFind.java` |
| **Remote** | `TMG_ReceiptInputFindRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFindRemote.java` |
| **Set** | `TMG_ReceiptInputFindSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFindSet.java` |
| **SetRemote** | `TMG_ReceiptInputFindSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFindSetRemote.java` |

### RELATEDRECORD
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `RELATEDRECWONUM` | `TMG_PlusFldRelatedRecWonum` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusFldRelatedRecWonum.java` |

### REORDERITEMS
*Non-persistent table for "Reorder Items" page.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusReorderItems` | [REG] | — |
| **Remote** | `TMG_PlusReorderItemsRemote` | [N/A] | — |
| **Set** | `TMG_PlusReorderItemsSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/virtual/TMG_PlusReorderItemsSet.java` |
| **SetRemote** | `TMG_PlusReorderItemsSetRemote` | [N/A] | — |

### REORDERPAD
*Reorder information storage and worksheet*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusReorder` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusReorder.java` |
| **Remote** | `TMG_PlusReorderRemote` | [N/A] | — |
| **Set** | `TMG_PlusReorderSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusReorderSet.java` |
| **SetRemote** | `TMG_PlusReorderSetRemote` | [N/A] | — |

### REVINVINPUT
*Non-persistent table for creating reverse invce.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_RevInvoiceInput` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInput.java` |
| **Remote** | `TMG_RevInvoiceInputRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInputRemote.java` |
| **Set** | `TMG_RevInvoiceInputSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInputSet.java` |
| **SetRemote** | `TMG_RevInvoiceInputSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInputSetRemote.java` |

### RFQ
*Request for Quotation (RFQ)*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusRFQ` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusRFQ.java` |
| **Remote** | `TMG_PlusRFQRemote` | [N/A] | — |
| **Set** | `TMG_PlusRFQSet` | [REG] | — |
| **SetRemote** | `TMG_PlusRFQSetRemote` | [N/A] | — |

### RFQLINE
*Request for Quotation (RFQ) Line Item Detail*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusRFQLine` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusRFQLine.java` |
| **Remote** | `TMG_PlusRFQLineRemote` | [N/A] | — |
| **Set** | `TMG_PlusRFQLineSet` | [REG] | — |
| **SetRemote** | `TMG_PlusRFQLineSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_PlusFldRFQLineItemNum` | [REG] | — |

### RFQVENDOR
*Vendor Targeted to Receive Request for Quotation*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusRFQVendor` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusRFQVendor.java` |
| **Remote** | `TMG_PlusRFQVendorRemote` | [N/A] | — |
| **Set** | `TMG_PlusRFQVendorSet` | [REG] | — |
| **SetRemote** | `TMG_PlusRFQVendorSetRemote` | [N/A] | — |

### ROUTES
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_COMMODITY` | `TMG_FldTkCommodity` | [REG] | — |
| `TMG_COMMODITYGROUP` | `TMG_FldTkCommodityGroup` | [REG] | — |

### SCHEDULELINE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### SCHLEASEVIEW
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### SCHWARRANTYVIEW
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### TMG_COMPNUCQA
*Nuclear Supplier Quality Assurance*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusSC_CompNucQA` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/company/TMG_PlusSC_CompNucQA.java` |
| **Remote** | `TMG_PlusSC_CompNucQARemote` | [N/A] | — |
| **Set** | `TMG_PlusSC_CompNucQASet` | [REG] | — |
| **SetRemote** | `TMG_PlusSC_CompNucQASetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_STATUS` | `TMG_PlusFldSC_CompNucQASC_Status` | [REG] | — |

### TMG_CONSIGNXREF
*Consignment Cross-reference Details*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Consignxref` | [REG] | — |
| **Remote** | `TMG_ConsignxrefRemote` | [N/A] | — |
| **Set** | `TMG_ConsignxrefSet` | [REG] | — |
| **SetRemote** | `TMG_ConsignxrefSetRemote` | [N/A] | — |

### TMG_CONTACTIVITY
*Contract Activity*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ContActivity` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivity.java` |
| **Remote** | `TMG_ContActivityRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivityRemote.java` |
| **Set** | `TMG_ContActivitySet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivitySet.java` |
| **SetRemote** | `TMG_ContActivitySetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivitySetRemote.java` |

### TMG_CONTLABORADDR
*Labor Rate Adders*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ContLaborAddr` | [REG] | — |
| **Remote** | `TMG_ContLaborAddrRemote` | [N/A] | — |
| **Set** | `TMG_ContLaborAddrSet` | [REG] | — |
| **SetRemote** | `TMG_ContLaborAddrSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_SKILLLEVEL` | `TMG_FldContLaborAddrSkillLevel` | [REG] | — |

### TMG_CONTLABOROTR
*Non-Labor Related Charges*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ContLaborOtr` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/labor/TMG_ContLaborOtr.java` |
| **Remote** | `TMG_ContLaborOtrRemote` | [N/A] | — |
| **Set** | `TMG_ContLaborOtrSet` | [REG] | — |
| **SetRemote** | `TMG_ContLaborOtrSetRemote` | [N/A] | — |

### TMG_CONTLABOTRADDR
*Labor Rate Other Types of Adders*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ContLabOtrAddr` | [REG] | — |
| **Remote** | `TMG_ContLabOtrAddrRemote` | [N/A] | — |
| **Set** | `TMG_ContLabOtrAddrSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/contract/labor/TMG_ContLabOtrAddrSet.java` |
| **SetRemote** | `TMG_ContLabOtrAddrSetRemote` | [N/A] | — |

### TMG_CREATECPRINPUT
*Parameters for Creating CPR*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_CreateCPRInput` | [REG] | — |
| **Remote** | `TMG_CreateCPRInputRemote` | [N/A] | — |
| **Set** | `TMG_CreateCPRInputSet` | [REG] | — |
| **SetRemote** | `TMG_CreateCPRInputSetRemote` | [N/A] | — |

### TMG_FEEDBKLOG
*ORG1 WO Feedback Log*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_FeedBackLog` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLog.java` |
| **Remote** | `TMG_FeedBackLogRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLogRemote.java` |
| **Set** | `TMG_FeedBackLogSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLogSet.java` |
| **SetRemote** | `TMG_FeedBackLogSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLogSetRemote.java` |

### TMG_FEGLOCATIONS
*FEGS Location Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_FegLocations` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocations.java` |
| **Remote** | `TMG_FegLocationsRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocationsRemote.java` |
| **Set** | `TMG_FegLocationsSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocationsSet.java` |
| **SetRemote** | `TMG_FegLocationsSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocationsSetRemote.java` |

### TMG_FEGRELATE
*Related or Child Equipment Groups*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_FegRelate` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelate.java` |
| **Remote** | `TMG_FegRelateRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelateRemote.java` |
| **Set** | `TMG_FegRelateSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelateSet.java` |
| **SetRemote** | `TMG_FegRelateSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelateSetRemote.java` |

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_FEGID` | `TMG_FldChildFegId` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FldChildFegId.java` |

### TMG_FEGREV
*FEG Revision*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Revlog` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_Revlog.java` |
| **Remote** | `TMG_RevlogRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_RevlogRemote.java` |
| **Set** | `TMG_RevlogSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_RevlogSet.java` |
| **SetRemote** | `TMG_RevlogSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_RevlogSetRemote.java` |

### TMG_FEGS
*FEGS table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Fegs` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_Fegs.java` |
| **Remote** | `TMG_FegsRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegsRemote.java` |
| **Set** | `TMG_FegsSet` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegsSet.java` |
| **SetRemote** | `TMG_FegsSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegsSetRemote.java` |

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_CRITICALITY` | `TMG_FldFegCriticality` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FldFegCriticality.java` |

### TMG_FUNCTEST
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_TESTRESULTS` | `TMG_FldTestResults` | [REG] | — |

### TMG_INCIDENTITAAC
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_ITAACNUM` | `TMG_FldIncidentItaacItaacNum` | [REG] | — |
| `TMG_SYSCOMP` | `TMG_FldIncidentItaacSysComp` | [REG] | — |

### TMG_INVCHANGESTAT
*Non-Persistent object to store temporary data for status change regarding an item in a storeroom*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvChangeStatus` | [REG] | — |
| **Remote** | `TMG_InvChangeStatusRemote` | [N/A] | — |
| **Set** | `TMG_InvChangeStatusSet` | [REG] | — |
| **SetRemote** | `TMG_InvChangeStatusSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `STATUS` | `TMG_FldInvChangeStatus` | [REG] | — |

### TMG_INVENTORYUPDATE
*Non persistence MboSet for Inventory record updates using select action menu.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InventoryUpdate` | [REG] | — |
| **Remote** | `TMG_InventoryUpdateRemote` | [N/A] | — |
| **Set** | `TMG_InventoryUpdateSet` | [REG] | — |
| **SetRemote** | `TMG_InventoryUpdateSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_VENDOR` | `TMG_FldInventoryVendor` | [REG] | — |

### TMG_INVOICEPAYMENT
*Invoice Payment Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvoicePayment` | [FILE] | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoicePayment.java` |
| **Remote** | `TMG_InvoicePaymentRemote` | [N/A] | — |
| **Set** | `TMG_InvoicePaymentSet` | [REG] | — |
| **SetRemote** | `TMG_InvoicePaymentSetRemote` | [N/A] | — |

### TMG_INVSUMMARY
*Summary Transaction Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_InvSummary` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvSummary.java` |
| **Remote** | `TMG_InvSummaryRemote` | [N/A] | — |
| **Set** | `TMG_InvSummarySet` | [REG] | — |
| **SetRemote** | `TMG_InvSummarySetRemote` | [N/A] | — |

### TMG_ITEMCHANGESTAT
*Non-persistant Object to hold temporary status change data for an Item at the system level*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ItemChangeStatus` | [REG] | — |
| **Remote** | `TMG_ItemChangeStatusRemote` | [N/A] | — |
| **Set** | `TMG_ItemChangeStatusSet` | [REG] | — |
| **SetRemote** | `TMG_ItemChangeStatusSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `STATUS` | `TMG_FldItemChangeStatus` | [REG] | — |

### TMG_ITORGCHANGESTAT
*Non-Persistant Object to hold temporary data for item status change at organization level*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ItemOrgChgStatus` | [REG] | — |
| **Remote** | `TMG_ItemOrgChgStatusRemote` | [N/A] | — |
| **Set** | `TMG_ItemOrgChgStatusSet` | [REG] | — |
| **SetRemote** | `TMG_ItemOrgChgStatusSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `STATUS` | `TMG_FldItemChangeStatus` | [REG] | — |

### TMG_JOBPOSTREVIEW
*Job Post Reviews*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_JobPostReview` | [REG] | — |
| **Remote** | `TMG_JobPostReviewRemote` | [N/A] | — |
| **Set** | `TMG_JobPostReviewSet` | [REG] | — |
| **SetRemote** | `TMG_JobPostReviewSetRemote` | [N/A] | — |

### TMG_JOBPREREVIEWS
*Job Pre Reviews*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_JobPreReviews` | [REG] | — |
| **Remote** | `TMG_JobPreReviewsRemote` | [N/A] | — |
| **Set** | `TMG_JobPreReviewsSet` | [REG] | — |
| **SetRemote** | `TMG_JobPreReviewsSetRemote` | [N/A] | — |

### TMG_JOBSCAFINSUL
*Scaffold/Insulation*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_JobScafInsul` | [REG] | — |
| **Remote** | `TMG_JobScafInsulRemote` | [N/A] | — |
| **Set** | `TMG_JobScafInsulSet` | [REG] | — |
| **SetRemote** | `TMG_JobScafInsulSetRemote` | [N/A] | — |

### TMG_JOBSUPPORT
*Job Support*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_JobSupport` | [REG] | — |
| **Remote** | `TMG_JobSupportRemote` | [N/A] | — |
| **Set** | `TMG_JobSupportSet` | [REG] | — |
| **SetRemote** | `TMG_JobSupportSetRemote` | [N/A] | — |

### TMG_JPFUNCTEST
*TMG_JPFUNCTEST*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_JPFuncTest` | [REG] | — |
| **Remote** | `TMG_JPFuncTestRemote` | [N/A] | — |
| **Set** | `TMG_JPFuncTestSet` | [REG] | — |
| **SetRemote** | `TMG_JPFuncTestSetRemote` | [N/A] | — |

### TMG_JSB
*Job Safety Briefing*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Jsb` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_Jsb.java` |
| **Remote** | `TMG_JsbRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_JsbRemote.java` |
| **Set** | `TMG_JsbSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_JsbSet.java` |
| **SetRemote** | `TMG_JsbSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_JsbSetRemote.java` |

### TMG_LOC_LOCOPER
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (13 bindings, 12 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `CURVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INTLABREC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INVCOSTADJACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INVOICEVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `OLDCONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `OLDINVCOSTADJACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `OLDSHRINKAGEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `PURCHVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `RECEIPTVARACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_MSTRATEGYNUM` | `TMG_FldLocMStrategyNum` | [REG] | — |
| `SHRINKAGEACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TOOLCONTROLACC` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### TMG_MATRECTRANSCOST
*View of MATRECTRANS table for POCOST records*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_MatRecTransCost` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCost.java` |
| **Remote** | `TMG_MatRecTransCostRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCostRemote.java` |
| **Set** | `TMG_MatRecTransCostSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCostSet.java` |
| **SetRemote** | `TMG_MatRecTransCostSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCostSetRemote.java` |

**Field Validators** (8 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ACCEPTEDQTY` | `TMG_FldMatRecTransAcceptedQty` | [REG] | — |
| `FROMSTORELOC` | `TMG_FldMatRecTransFromStoreLoc` | [REG] | — |
| `ITEMNUM` | `TMG_FldMatRecTransItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_FldMatRecTransItemNum.java` |
| `POLINENUM` | `TMG_FldMatRecTransPoLineNum` | [REG] | — |
| `QUANTITY` | `TMG_FldMatServQuantity` | [REG] | — |
| `RECEIPTQUANTITY` | `TMG_FldMatRecTransReceiptQuantity` | [REG] | — |
| `TMG_SHFGLACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TOSTORELOC` | `TMG_FldMatRecTransToStoreloc` | [REG] | — |

### TMG_OWNER
*TMG_OWNER*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Owner` | [REG] | — |
| **Remote** | `TMG_OwnerRemote` | [N/A] | — |
| **Set** | `TMG_OwnerSet` | [REG] | — |
| **SetRemote** | `TMG_OwnerSetRemote` | [N/A] | — |

### TMG_PMCR
*Preventive Maintenance Change Request*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Pmcr` | [FILE] | `TMGMaximo/businessobjects/tmg/app/pmcr/TMG_Pmcr.java` |
| **Remote** | `TMG_PmcrRemote` | [N/A] | — |
| **Set** | `TMG_PmcrSet` | [REG] | — |
| **SetRemote** | `TMG_PmcrSetRemote` | [N/A] | — |

### TMG_POHISTORY
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (3 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTREFNUM` | `TMG_FldPurContractRefNum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurContractRefNum.java` |
| `ORGID` | `TMG_FldPOOrgID` | [REG] | — |
| `SITEID` | `TMG_FldPOSiteID` | [REG] | — |

### TMG_POLINEHISTORY
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (4 bindings, 3 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldPurGLCreditAcct` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurGLCreditAcct.java` |
| `ITEMNUM` | `TMG_PlusFldItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusFldItemNum.java` |
| `LINETYPE` | `TMG_FldPurLineType` | [REG] | — |
| `ORDERUNIT` | `TMG_FldPurOrderUnit` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurOrderUnit.java` |

### TMG_POREVINPUT
*PO Rev Input Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusPORevInput` | [REG] | — |
| **Remote** | `TMG_PlusPORevInputRemote` | [N/A] | — |
| **Set** | `TMG_PlusPORevInputSet` | [REG] | — |
| **SetRemote** | `TMG_PlusPORevInputSetRemote` | [N/A] | — |

### TMG_POSTREVIEW
*TMG_POSTREVIEW*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PostReview` | [REG] | — |
| **Remote** | `TMG_PostReviewRemote` | [N/A] | — |
| **Set** | `TMG_PostReviewSet` | [REG] | — |
| **SetRemote** | `TMG_PostReviewSetRemote` | [N/A] | — |

### TMG_PREREVIEW
*TMG_PREREVIEW*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PreReview` | [REG] | — |
| **Remote** | `TMG_PreReviewRemote` | [N/A] | — |
| **Set** | `TMG_PreReviewSet` | [REG] | — |
| **SetRemote** | `TMG_PreReviewSetRemote` | [N/A] | — |

### TMG_RELPOFROMRFQ
*TMG_RELPOFROMRFQ*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusRelPOFromRFQInput` | [REG] | — |
| **Remote** | `TMG_PlusRelPOFromRFQInputRemote` | [N/A] | — |
| **Set** | `TMG_PlusRelPOFromRFQInputSet` | [REG] | — |
| **SetRemote** | `TMG_PlusRelPOFromRFQInputSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_CONTRACTNUM` | `TMG_PlusFldPurContractRefNum` | [REG] | — |

### TMG_REPORTINGQUEUE
*Contains record and report details needed to call the BIRT Execution Utility*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ReportingQueue` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueue.java` |
| **Remote** | `TMG_ReportingQueueRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueueRemote.java` |
| **Set** | `TMG_ReportingQueueSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueueSet.java` |
| **SetRemote** | `TMG_ReportingQueueSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueueSetRemote.java` |

### TMG_REPORTQUEUE
*Report Queue MBO*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ReportQueue` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueue.java` |
| **Remote** | `TMG_ReportQueueRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueueRemote.java` |
| **Set** | `TMG_ReportQueueSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueueSet.java` |
| **SetRemote** | `TMG_ReportQueueSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueueSetRemote.java` |

### TMG_RFQFROMPRINPUT
*Non-persistent table for creating RFQ from PR*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusRFQFromPRInput` | [REG] | — |
| **Remote** | `TMG_PlusRFQFromPRInputRemote` | [N/A] | — |
| **Set** | `TMG_PlusRFQFromPRInputSet` | [REG] | — |
| **SetRemote** | `TMG_PlusRFQFromPRInputSetRemote` | [N/A] | — |

### TMG_SERVRECTRANSCOST
*View of SERVRECTRANS table for POCOST records*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ServRecTransCost` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCost.java` |
| **Remote** | `TMG_ServRecTransCostRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCostRemote.java` |
| **Set** | `TMG_ServRecTransCostSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCostSet.java` |
| **SetRemote** | `TMG_ServRecTransCostSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCostSetRemote.java` |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `QUANTITY` | `TMG_FldMatServQuantity` | [REG] | — |

### TMG_SHFTYPE
*TMG_SHFTYPE*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Shftype` | [REG] | — |
| **Remote** | `TMG_ShftypeRemote` | [N/A] | — |
| **Set** | `TMG_ShftypeSet` | [REG] | — |
| **SetRemote** | `TMG_ShftypeSetRemote` | [N/A] | — |

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_COMMODITY` | `TMG_FldSCShfCommodityCode` | [REG] | — |
| `TMG_COMMODITYGROUP` | `TMG_FldSCShfTypeCommodityGroup` | [REG] | — |

### TMG_SOURCINGCODE
*Sourcing code for Inventory*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_SourcingCode` | [REG] | — |
| **Remote** | `TMG_SourcingCodeRemote` | [N/A] | — |
| **Set** | `TMG_SourcingCodeSet` | [REG] | — |
| **SetRemote** | `TMG_SourcingCodeSetRemote` | [N/A] | — |

### TMG_SPECIALIND
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_TECHREVWREQD` | `TMG_FldTechRevwReqd` | [REG] | — |

### TMG_SPECIALINDLOCS
*Special Indicator Locations*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_SpecialIndLocs` | [REG] | — |
| **Remote** | `TMG_SpecialIndLocsRemote` | [N/A] | — |
| **Set** | `TMG_SpecialIndLocsSet` | [REG] | — |
| **SetRemote** | `TMG_SpecialIndLocsSetRemote` | [N/A] | — |

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_EVALUATIONSTAT` | `TMG_FldEvaluationStat` | [REG] | — |
| `TMG_LOCATION` | `TMG_FldLocation` | [REG] | — |

### TMG_SYSTEMS
*TMG_SYSTEMS*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Systems` | [REG] | — |
| **Remote** | `TMG_SystemsRemote` | [N/A] | — |
| **Set** | `TMG_SystemsSet` | [REG] | — |
| **SetRemote** | `TMG_SystemsSetRemote` | [N/A] | — |

### TMG_TERM
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `PLUSTYPE` | `TMG_PlusFldTermQuality` | [REG] | — |

### TMG_TS
*Timesheet*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Ts` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_Ts.java` |
| **Remote** | `TMG_TsRemote` | [N/A] | — |
| **Set** | `TMG_TsSet` | [REG] | — |
| **SetRemote** | `TMG_TsSetRemote` | [N/A] | — |

**Field Validators** (5 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_PENDINGCOST` | `TMG_FldPendingCost` | [REG] | — |
| `TMG_PONUM` | `TMG_FldPoNum` | [REG] | — |
| `TMG_STATUS` | `TMG_FldSC_StatusSC_Ts` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldSC_StatusSC_Ts.java` |
| `TMG_TOTALCOST` | `TMG_FldTotalCost` | [REG] | — |
| `TMG_VENDOR_ASSESSED_TAX` | `TMG_FldVendorAssessedTax` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldVendorAssessedTax.java` |

### TMG_TSADDR
*Timesheet Address Line*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TsAddr` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_TsAddr.java` |
| **Remote** | `TMG_TsAddrRemote` | [N/A] | — |
| **Set** | `TMG_TsAddrSet` | [REG] | — |
| **SetRemote** | `TMG_TsAddrSetRemote` | [N/A] | — |

**Field Validators** (4 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_ADDERCOST` | `TMG_FldAdderCost` | [REG] | — |
| `TMG_ADDRTYPE` | `TMG_FldAddrTypeLab` | [REG] | — |
| `TMG_FIXEDAMT` | `TMG_FldFixedAmt` | [REG] | — |
| `TMG_MULTIPLIER` | `TMG_FldMultiplier` | [REG] | — |

### TMG_TSLINE
*Timesheet Line*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Tsline` | [REG] | — |
| **Remote** | `TMG_TslineRemote` | [N/A] | — |
| **Set** | `TMG_TslineSet` | [REG] | — |
| **SetRemote** | `TMG_TslineSetRemote` | [N/A] | — |

**Field Validators** (2 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_TSLINENUM` | `TMG_FldTslineNum` | [REG] | — |

### TMG_TSLINEEXTRA
*Timesheet Line Extra View*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TslineExtra` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_TslineExtra.java` |
| **Remote** | `TMG_TslineExtraRemote` | [N/A] | — |
| **Set** | `TMG_TslineExtraSet` | [REG] | — |
| **SetRemote** | `TMG_TslineExtraSetRemote` | [N/A] | — |

**Field Validators** (7 bindings, 6 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_CONTRACTORCODE` | `TMG_FldContractorCodeExt` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldContractorCodeExt.java` |
| `TMG_GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_LINECOST` | `TMG_FldLineCostExtra` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldLineCostExtra.java` |
| `TMG_MATERIALTYPE` | `TMG_FldMaterialTypeExt` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldMaterialTypeExt.java` |
| `TMG_POLINENUM` | `TMG_FldPolineNumExtra` | [REG] | — |
| `TMG_QTY` | `TMG_FldQtyExtra` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldQtyExtra.java` |
| `TMG_REFWO` | `TMG_FldRefWoLab` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldRefWoLab.java` |

### TMG_TSLINELAB
*TSLINE Labor View*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TslineLab` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_TslineLab.java` |
| **Remote** | `TMG_TslineLabRemote` | [N/A] | — |
| **Set** | `TMG_TslineLabSet` | [REG] | — |
| **SetRemote** | `TMG_TslineLabSetRemote` | [N/A] | — |

**Field Validators** (14 bindings, 6 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_CRAFT` | `TMG_FldCraft` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldCraft.java` |
| `TMG_GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TMG_LABORCODE` | `TMG_FldLaborCodeLab` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldLaborCodeLab.java` |
| `TMG_LINECOST` | `TMG_FldLineCostLab` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldLineCostLab.java` |
| `TMG_POLINENUM` | `TMG_FldPolineNumLab` | [REG] | — |
| `TMG_RATE` | `TMG_FldRateLab` | [REG] | — |
| `TMG_REFWO` | `TMG_FldRefWoLab` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldRefWoLab.java` |
| `TMG_REGULARHRS` | `TMG_FldRegularHrsLab` | [REG] | — |
| `TMG_SKILLLEVEL` | `TMG_FldSkillLevel` | [REG] | — |
| `TMG_STARTDATE` | `TMG_FldStartDateLab` | [REG] | — |
| `TMG_STARTTIME` | `TMG_FldStartTimeLab` | [REG] | — |
| `TMG_TASKID` | `TMG_FldTaskIdLab` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldTaskIdLab.java` |
| `TMG_TOTADDRCOST` | `TMG_FldTotAddrCostLab` | [REG] | — |
| `TMG_TSLINENUM` | `TMG_FldTslineNum` | [REG] | — |

### TMG_TSPOCOSTINFO
*PO Cost Information on Timesheet*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TSPOLineCostInfo` | [REG] | — |
| **Remote** | `TMG_TSPOLineCostInfoRemote` | [N/A] | — |
| **Set** | `TMG_TSPOLineCostInfoSet` | [REG] | — |
| **SetRemote** | `TMG_TSPOLineCostInfoSetRemote` | [N/A] | — |

### TMG_TSSTATUSCHANGE
*Non Persistent Mbo for Timesheet status change*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TSStatusChange` | [FILE] | `TMGMaximo/businessobjects/tmg/app/clr/virtual/TMG_TSStatusChange.java` |
| **Remote** | `TMG_TSStatusChangeRemote` | [N/A] | — |
| **Set** | `TMG_TSStatusChangeSet` | [REG] | — |
| **SetRemote** | `TMG_TSStatusChangeSetRemote` | [N/A] | — |

### TMG_TSXTRAADDR
*Time Sheet Extra Adder Line*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TsXtraAddr` | [REG] | — |
| **Remote** | `TMG_TsXtraAddrRemote` | [N/A] | — |
| **Set** | `TMG_TsXtraAddrSet` | [REG] | — |
| **SetRemote** | `TMG_TsXtraAddrSetRemote` | [N/A] | — |

### TMG_WORKLOG
*The Work Log table for Asset and Location Applications*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Worklog` | [REG] | — |
| **Remote** | `TMG_WorklogRemote` | [N/A] | — |
| **Set** | `TMG_WorklogSet` | [REG] | — |
| **SetRemote** | `TMG_WorklogSetRemote` | [N/A] | — |

### SEARCHDR
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldSearchDRItemnum` | [REG] | — |

### SERVICEITEMS
*Service Item Views*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusServiceItem` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/serviceitem/TMG_PlusServiceItem.java` |
| **Remote** | `TMG_PlusServiceItemRemote` | [N/A] | — |
| **Set** | `TMG_PlusServiceItemSet` | [REG] | — |
| **SetRemote** | `TMG_PlusServiceItemSetRemote` | [N/A] | — |

**Field Validators** (4 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVBLBALANCE` | `FldSC_AvblBalanceItem` | [REG] | — |
| `TMG_AVGCOST` | `FldSC_AvgCostItem` | [REG] | — |
| `TMG_CURBALTOTAL` | `FldSC_CurBalanceTotalItem` | [REG] | — |
| `TMG_RESERVEDQTY` | `FldSC_ReservedQtyItem` | [REG] | — |

### SERVRECTRANS
*The SERVRECTRANS Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_ServRecTrans` | [FILE] | `TMGMaximo/businessobjects/tmg/app/labor/TMG_ServRecTrans.java` |
| **Remote** | `TMG_ServRecTransRemote` | [N/A] | — |
| **Set** | `TMG_ServRecTransSet` | [REG] | — |
| **SetRemote** | `TMG_ServRecTransSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `QUANTITY` | `TMG_FldMatServQuantity` | [REG] | — |

### SETS
*Sets attributes.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_Sets` | [REG] | — |
| **Remote** | `TMG_SetsRemote` | [N/A] | — |
| **Set** | `TMG_SetsSet` | [REG] | — |
| **SetRemote** | `TMG_SetsSetRemote` | [N/A] | — |

**Field Validators** (2 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_DFLTITEMSTATUS` | `TMG_FldDfltItemStatus` | [REG] | — |
| `SETTYPE` | `TMG_FldSetsSetType` | [REG] | — |

### SFWVIEWLINE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### SITE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_TAXLIABILITY` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### SKDEXTRACAPTOOLVIEW
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (4 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVBLBALANCE` | `FldSC_AvblBalanceItem` | [REG] | — |
| `TMG_AVGCOST` | `FldSC_AvgCostItem` | [REG] | — |
| `TMG_CURBALTOTAL` | `FldSC_CurBalanceTotalItem` | [REG] | — |
| `TMG_RESERVEDQTY` | `FldSC_ReservedQtyItem` | [REG] | — |

### SPAREPART
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldSparePartItemnum` | [REG] | — |

### SR
*The SR view*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_SR` | [FILE] | `TMGMaximo/businessobjects/tmg/app/ticket/TMG_SR.java` |
| **Remote** | `TMG_SRRemote` | [N/A] | — |
| **Set** | `TMG_SRSet` | [REG] | — |
| **SetRemote** | `TMG_SRSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `LOCATION` | `TMG_FldTKLoc` | [REG] | — |

### TAX
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (2 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `EXCLUSIVEGL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `INCLUSIVEGL` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### TICKET
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `LOCATION` | `TMG_FldTKLoc` | [REG] | — |

### TOOLINV
*Tool Inventory View of Inventory*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusToolInv` | [REG] | — |
| **Remote** | `TMG_PlusToolInvRemote` | [N/A] | — |
| **Set** | `TMG_PlusToolInvSet` | [REG] | — |
| **SetRemote** | `TMG_PlusToolInvSetRemote` | [N/A] | — |

**Field Validators** (5 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVBLBALANCE` | `FldSC_AvblBalanceItem` | [REG] | — |
| `TMG_AVGCOST` | `FldSC_AvgCostItem` | [REG] | — |
| `TMG_CURBALTOTAL` | `FldSC_CurBalanceTotalItem` | [REG] | — |
| `TMG_ONORDERQTY` | `TMG_PlusFldInventorySCOnOrderQty` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusFldInventorySCOnOrderQty.java` |
| `TMG_RESERVEDQTY` | `FldSC_ReservedQtyItem` | [REG] | — |

### TOOLITEM
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (4 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_AVBLBALANCE` | `FldSC_AvblBalanceItem` | [REG] | — |
| `TMG_AVGCOST` | `FldSC_AvgCostItem` | [REG] | — |
| `TMG_CURBALTOTAL` | `FldSC_CurBalanceTotalItem` | [REG] | — |
| `TMG_RESERVEDQTY` | `FldSC_ReservedQtyItem` | [REG] | — |

### TRANSFERCURITEM
*Parameters for Transfer Current Item functionality*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_TransferCurItem` | [REG] | — |
| **Remote** | `TMG_TransferCurItemRemote` | [N/A] | — |
| **Set** | `TMG_TransferCurItemSet` | [REG] | — |
| **SetRemote** | `TMG_TransferCurItemSetRemote` | [N/A] | — |

**Field Validators** (3 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLCREDITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `GLDEBITACCT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |
| `TOSTORELOC` | `TMG_FldTransferCurItemToStoreloc` | [REG] | — |

### USERPURGL
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `GLACCOUNT` | `TMG_FldFullGLAccount` | [FILE] | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### WARRANTYVIEWLINE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldWarrantyViewLineItemNum` | [REG] | — |

### WFINSTANCE
*Keeps workflow instance information.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_WFInstance` | [FILE] | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstance.java` |
| **Remote** | `TMG_WFInstanceRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstanceRemote.java` |
| **Set** | `TMG_WFInstanceSet` | [FILE] | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstanceSet.java` |
| **SetRemote** | `TMG_WFInstanceSetRemote` | [FILE] | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstanceSetRemote.java` |

### WFINTERACTION
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `DIRECTIONS_LONGDESCRIPTION` | `TMG_WorkflowLongDescription` | [REG] | — |

### WOACTIVITY
*The WOACTIVITY view.*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PSSPVWOActivity` | [FILE] | `TMGMaximo/businessobjects/tmg/pssolutions/app/primavera/workorder/TMG_PSSPVWOActivity.java` |
| **Remote** | `TMG_PSSPVWOActivityRemote` | [N/A] | — |
| **Set** | `TMG_PSSPVWOActivitySet` | [REG] | — |
| **SetRemote** | `TMG_PSSPVWOActivitySetRemote` | [N/A] | — |

**Field Validators** (11 bindings, 10 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `PERSONGROUP` | `TMG_FldWOActivityPersonGroup` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOActivityPersonGroup.java` |
| `TMG_NEWFNLCONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_NEWSNECONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ZENVIRONMENTAL` | `TMG_FldCommonSC_ZEnvironmental` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |
| `VENDOR` | `TMG_FldWOVendor` | [REG] | — |

### WOASSETUSERCUST
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_ISPRIMARYENG` | `TMG_FldIsPrimaryEng` | [REG] | — |

### WOCHANGE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (9 bindings, 9 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_NEWFNLCONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_NEWSNECONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ZENVIRONMENTAL` | `TMG_FldCommonSC_ZEnvironmental` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |

### WOCHANGESTATUS
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 1 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `STATUS` | `TMG_FldWOChangeStatus` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_FldWOChangeStatus.java` |

### WOLOCUSERCUST
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_ISPRIMARYENG` | `TMG_FldIsPrimaryEng` | [REG] | — |

### WORELEASE
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (9 bindings, 9 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `TMG_NEWFNLCONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_NEWSNECONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ZENVIRONMENTAL` | `TMG_FldCommonSC_ZEnvironmental` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |

### WORKORDER
*The WORKORDER Table*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_PlusWO` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_PlusWO.java` |
| **Remote** | `TMG_PlusWORemote` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_PlusWORemote.java` |
| **Set** | `TMG_PlusWOSet` | [REG] | — |
| **SetRemote** | `TMG_PlusWOSetRemote` | [N/A] | — |

**Field Validators** (16 bindings, 12 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ASSETNUM` | `TMG_FldWOAssetnum` | [REG] | — |
| `JPNUM` | `TMG_FldWOJobPlan` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOJobPlan.java` |
| `PERSONGROUP` | `TMG_FldWOPersonGroup` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOPersonGroup.java` |
| `PLUSNEWPMDUEDATE` | `TMG_PlusFldWOPlusNewPMDuedate` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/virtual/TMG_PlusFldWOPlusNewPMDuedate.java` |
| `SCHEDSTART` | `TMG_FldWOSchedstart` | [REG] | — |
| `TMG_NEWFNLCONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_NEWSNECONSTRAINT` | `TMG_WOConstraintDate` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_ORAECONVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAENVVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORANSVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORAPSAFVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORARADVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ORASECVAL` | `TMG_FldOraValue` | [FILE] | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_ZENVIRONMENTAL` | `TMG_FldCommonSC_ZEnvironmental` | [FILE] | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |
| `VENDOR` | `TMG_FldWOVendor` | [REG] | — |
| `WONUM` | `TMG_FldWOWONum` | [REG] | — |

### WPLABOR
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (4 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `CONTRACTNUM` | `TMG_FldWPLaborContract` | [REG] | — |
| `CRAFT` | `TMG_FldWPLaborCraft` | [REG] | — |
| `SKILLLEVEL` | `TMG_FldWPLaborSkillLevel` | [REG] | — |
| `VENDOR` | `TMG_FldWpLaborVendor` | [REG] | — |

### WPMATERIAL
*The WPMATERIAL View*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_WPMaterial` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_WPMaterial.java` |
| **Remote** | `TMG_WPMaterialRemote` | [N/A] | — |
| **Set** | `TMG_WPMaterialSet` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_WPMaterialSet.java` |
| **SetRemote** | `TMG_WPMaterialSetRemote` | [N/A] | — |

**Field Validators** (3 bindings, 2 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldWpMatItemNum` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWpMatItemNum.java` |
| `LINETYPE` | `TMG_FldWpMatLineType` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWpMatLineType.java` |
| `VENDOR` | `TMG_FldWpMatVendor` | [REG] | — |

### WPSERVICE
*The WPSERVICE view*

| Variant | Class | Status | Java File |
|---------|-------|--------|-----------|
| **MBO** | `TMG_WPService` | [FILE] | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_WPService.java` |
| **Remote** | `TMG_WPServiceRemote` | [N/A] | — |
| **Set** | `TMG_WPServiceSet` | [REG] | — |
| **SetRemote** | `TMG_WPServiceSetRemote` | [N/A] | — |

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldWpSerItemNum` | [REG] | — |

### WPTOOL
**MBO Family**: Standard Maximo (no TMG override)

**Field Validators** (1 bindings, 0 with .java):

| Attribute | Class | Status | Java File |
|-----------|-------|--------|-----------|
| `ITEMNUM` | `TMG_FldWpToolNum` | [REG] | — |

---

## Shared Field Validator Classes

Classes used across multiple objects — convert once, deploy to all.

| Class | Usage Count | Objects.Attributes |
|-------|-------------|-------------------|
| `TMG_FldFullGLAccount` | 77 | MATUSETRANS.TMG_TAXLIABILITY, MATUSETRANS.TMG_SHFGLACCT, TRANSFERCURITEM.GLCREDITACCT, TRANSFERCURITEM.GLDEBITACCT, LOCATIONS.SHRINKAGEACC +72 more |
| `TMG_FldOraValue` | 42 | WORKORDER.TMG_ORAECONVAL, WORKORDER.TMG_ORARADVAL, WORKORDER.TMG_ORAPSAFVAL, WORKORDER.TMG_ORANSVAL, WORKORDER.TMG_ORAENVVAL +37 more |
| `TMG_WOConstraintDate` | 10 | WORKORDER.TMG_NEWSNECONSTRAINT, WORKORDER.TMG_NEWFNLCONSTRAINT, PLUSPERMIT.TMG_NEWSNECONSTRAINT, PLUSPERMIT.TMG_NEWFNLCONSTRAINT, WORELEASE.TMG_NEWSNECONSTRAINT +5 more |
| `TMG_FldCommonSC_ZEnvironmental` | 6 | WORKORDER.TMG_ZENVIRONMENTAL, PM.TMG_ZENVIRONMENTAL, PLUSPERMIT.TMG_ZENVIRONMENTAL, WORELEASE.TMG_ZENVIRONMENTAL, WOACTIVITY.TMG_ZENVIRONMENTAL +1 more |
| `FldSC_ReservedQtyItem` | 5 | SKDEXTRACAPTOOLVIEW.TMG_RESERVEDQTY, TOOLINV.TMG_RESERVEDQTY, TOOLITEM.TMG_RESERVEDQTY, ITEM.TMG_RESERVEDQTY, SERVICEITEMS.TMG_RESERVEDQTY |
| `FldSC_AvblBalanceItem` | 5 | SKDEXTRACAPTOOLVIEW.TMG_AVBLBALANCE, TOOLINV.TMG_AVBLBALANCE, TOOLITEM.TMG_AVBLBALANCE, ITEM.TMG_AVBLBALANCE, SERVICEITEMS.TMG_AVBLBALANCE |
| `FldSC_CurBalanceTotalItem` | 5 | SKDEXTRACAPTOOLVIEW.TMG_CURBALTOTAL, TOOLINV.TMG_CURBALTOTAL, TOOLITEM.TMG_CURBALTOTAL, ITEM.TMG_CURBALTOTAL, SERVICEITEMS.TMG_CURBALTOTAL |
| `FldSC_AvgCostItem` | 5 | SKDEXTRACAPTOOLVIEW.TMG_AVGCOST, TOOLINV.TMG_AVGCOST, TOOLITEM.TMG_AVGCOST, ITEM.TMG_AVGCOST, SERVICEITEMS.TMG_AVGCOST |
| `TMG_FldMatServQuantity` | 4 | TMG_MATRECTRANSCOST.QUANTITY, TMG_SERVRECTRANSCOST.QUANTITY, MATRECTRANS.QUANTITY, SERVRECTRANS.QUANTITY |
| `TMG_PlusFldItemNum` | 4 | PRLINE.ITEMNUM, POLINE.ITEMNUM, TMG_POLINEHISTORY.ITEMNUM, PLUSCOMPITEM.ITEMNUM |
| `TMG_FldTKLoc` | 4 | SR.LOCATION, TICKET.LOCATION, INCIDENT.LOCATION, PROBLEM.LOCATION |
| `TMG_FldPersonID` | 3 | PR.PR1, PR.CHANGEBY, PO.PO1 |
| `TMG_FldPurContractRefNum` | 3 | PR.CONTRACTREFNUM, PO.CONTRACTREFNUM, TMG_POHISTORY.CONTRACTREFNUM |
| `TMG_FldPurOrderUnit` | 3 | PRLINE.ORDERUNIT, POLINE.ORDERUNIT, TMG_POLINEHISTORY.ORDERUNIT |
| `TMG_FldPurLineType` | 3 | PRLINE.LINETYPE, POLINE.LINETYPE, TMG_POLINEHISTORY.LINETYPE |
| `TMG_FldPurGLCreditAcct` | 3 | PRLINE.GLCREDITACCT, POLINE.GLCREDITACCT, TMG_POLINEHISTORY.GLCREDITACCT |
| `TMG_FldIsPrimaryEng` | 3 | LOCATIONUSERCUST.TMG_ISPRIMARYENG, WOASSETUSERCUST.TMG_ISPRIMARYENG, WOLOCUSERCUST.TMG_ISPRIMARYENG |
| `TMG_FldMatUseTransSCRotAssetRfnd` | 2 | MATUSETRANS.TMG_ROTASSETRFND, INVUSELINE.TMG_ROTASSETRFND |
| `TMG_FldMeasurePointJPNum` | 2 | MEASUREPOINT.ULJPNUM, MEASUREPOINT.LLJPNUM |
| `TMG_FldWOVendor` | 2 | WORKORDER.VENDOR, WOACTIVITY.VENDOR |
| `TMG_FldWOPersonGroup` | 2 | WORKORDER.PERSONGROUP, PLUSPERMIT.PERSONGROUP |
| `TMG_FldLocMStrategyNum` | 2 | LOCATIONS.TMG_MSTRATEGYNUM, TMG_LOC_LOCOPER.TMG_MSTRATEGYNUM |
| `TMG_PlusFldNewPMDueDate` | 2 | PM.PLUSNEWPMDUEDATE, PLUSWODUEDATE.NEWPMDUEDATE |
| `TMG_FldTkCommodity` | 2 | PM.TMG_COMMODITY, ROUTES.TMG_COMMODITY |
| `TMG_FldTkCommodityGroup` | 2 | PM.TMG_COMMODITYGROUP, ROUTES.TMG_COMMODITYGROUP |
| `TMG_FldMatRecTransItemNum` | 2 | TMG_MATRECTRANSCOST.ITEMNUM, MATRECTRANS.ITEMNUM |
| `TMG_FldMatRecTransToStoreloc` | 2 | TMG_MATRECTRANSCOST.TOSTORELOC, MATRECTRANS.TOSTORELOC |
| `TMG_FldMatRecTransFromStoreLoc` | 2 | TMG_MATRECTRANSCOST.FROMSTORELOC, MATRECTRANS.FROMSTORELOC |
| `TMG_FldMatRecTransAcceptedQty` | 2 | TMG_MATRECTRANSCOST.ACCEPTEDQTY, MATRECTRANS.ACCEPTEDQTY |
| `TMG_FldMatRecTransReceiptQuantity` | 2 | TMG_MATRECTRANSCOST.RECEIPTQUANTITY, MATRECTRANS.RECEIPTQUANTITY |
| `TMG_FldMatRecTransPoLineNum` | 2 | TMG_MATRECTRANSCOST.POLINENUM, MATRECTRANS.POLINENUM |
| `TMG_PlusFldInventorySCOnOrderQty` | 2 | TOOLINV.TMG_ONORDERQTY, INVENTORY.TMG_ONORDERQTY |
| `TMG_FldRefWoLab` | 2 | TMG_TSLINEEXTRA.TMG_REFWO, TMG_TSLINELAB.TMG_REFWO |
| `TMG_FldPOSiteID` | 2 | PO.SITEID, TMG_POHISTORY.SITEID |
| `TMG_FldPOOrgID` | 2 | PO.ORGID, TMG_POHISTORY.ORGID |
| `TMG_FldTslineNum` | 2 | TMG_TSLINELAB.TMG_TSLINENUM, TMG_TSLINE.TMG_TSLINENUM |
| `TMG_FldInventoryVendor` | 2 | INVENTORY.VENDOR, TMG_INVENTORYUPDATE.TMG_VENDOR |
| `TMG_FldPRLineSCContractlinenum` | 2 | PRLINE.CONTRACTLINENUM, PRLINE.TMG_CONTRACTLINENUM |
| `TMG_FldDfltItemStatus` | 2 | ORGANIZATION.TMG_DFLTITEMSTATUS, SETS.TMG_DFLTITEMSTATUS |
| `TMG_FldItemChangeStatus` | 2 | TMG_ITEMCHANGESTAT.STATUS, TMG_ITORGCHANGESTAT.STATUS |
| `TMG_FldInvBalancesFullGLAccount` | 2 | INVBALANCES.SHRINKAGEACC, INVBALANCES.CONTROLACC |

---

## Actionable Java Files by Module

All files that exist on disk, grouped by source module.

### clr (16 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldContractorCodeExt` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldContractorCodeExt.java` |
| `TMG_FldCraft` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldCraft.java` |
| `TMG_FldLaborCodeLab` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldLaborCodeLab.java` |
| `TMG_FldLineCostExtra` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldLineCostExtra.java` |
| `TMG_FldLineCostLab` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldLineCostLab.java` |
| `TMG_FldMaterialTypeExt` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldMaterialTypeExt.java` |
| `TMG_FldQtyExtra` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldQtyExtra.java` |
| `TMG_FldRefWoLab` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldRefWoLab.java` |
| `TMG_FldSC_StatusSC_Ts` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldSC_StatusSC_Ts.java` |
| `TMG_FldTaskIdLab` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldTaskIdLab.java` |
| `TMG_FldVendorAssessedTax` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/clr/TMG_FldVendorAssessedTax.java` |
| `TMG_TSStatusChange` | MBO | `TMGMaximo/businessobjects/tmg/app/clr/virtual/TMG_TSStatusChange.java` |
| `TMG_Ts` | MBO | `TMGMaximo/businessobjects/tmg/app/clr/TMG_Ts.java` |
| `TMG_TsAddr` | MBO | `TMGMaximo/businessobjects/tmg/app/clr/TMG_TsAddr.java` |
| `TMG_TslineExtra` | MBO | `TMGMaximo/businessobjects/tmg/app/clr/TMG_TslineExtra.java` |
| `TMG_TslineLab` | MBO | `TMGMaximo/businessobjects/tmg/app/clr/TMG_TslineLab.java` |

### common (5 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldCommonSC_ZEnvironmental` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/common/TMG_FldCommonSC_ZEnvironmental.java` |
| `TMG_FldPurContractRefNum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurContractRefNum.java` |
| `TMG_FldPurGLCreditAcct` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurGLCreditAcct.java` |
| `TMG_FldPurOrderUnit` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurOrderUnit.java` |
| `TMG_FldPurWonum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/common/purchasing/TMG_FldPurWonum.java` |

### company (2 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldCompanyDisabled` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/company/TMG_FldCompanyDisabled.java` |
| `TMG_FldCompanyStatus` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/company/TMG_FldCompanyStatus.java` |

### contract (9 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_ContActivity` | MBO | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivity.java` |
| `TMG_ContActivityRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivityRemote.java` |
| `TMG_ContActivitySet` | Set | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivitySet.java` |
| `TMG_ContActivitySetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/contract/common/TMG_ContActivitySetRemote.java` |
| `TMG_ContLabOtrAddrSet` | Set | `TMGMaximo/businessobjects/tmg/app/contract/labor/TMG_ContLabOtrAddrSet.java` |
| `TMG_ContLaborOtr` | MBO | `TMGMaximo/businessobjects/tmg/app/contract/labor/TMG_ContLaborOtr.java` |
| `TMG_LaborView` | MBO | `TMGMaximo/businessobjects/tmg/app/contract/labor/TMG_LaborView.java` |
| `TMG_MasterView` | MBO | `TMGMaximo/businessobjects/tmg/app/contract/master/TMG_MasterView.java` |
| `TMG_PurchView` | MBO | `TMGMaximo/businessobjects/tmg/app/contract/purch/TMG_PurchView.java` |

### cpr (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldPRLineSCPOLinenum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/cpr/TMG_FldPRLineSCPOLinenum.java` |

### financial (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldFullGLAccount` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/financial/TMG_FldFullGLAccount.java` |

### iface/intmsgtrk (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_MaxIntMsgTrk` | MBO | `TMGMaximo/businessobjects/tmg/iface/app/intmsgtrk/TMG_MaxIntMsgTrk.java` |

### inventory (27 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldInvUseChangeStatusStatus` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/inventory/virtual/TMG_FldInvUseChangeStatusStatus.java` |
| `TMG_FldMatRecTransItemNum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_FldMatRecTransItemNum.java` |
| `TMG_InvBalances` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvBalances.java` |
| `TMG_InvCost` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvCost.java` |
| `TMG_InvReserve` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvReserve.java` |
| `TMG_InvReserveSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvReserveSet.java` |
| `TMG_InvSummary` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvSummary.java` |
| `TMG_InvTrans` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvTrans.java` |
| `TMG_InvTransRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvTransRemote.java` |
| `TMG_InvTransSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvTransSet.java` |
| `TMG_InvUseLine` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLine.java` |
| `TMG_InvUseLineRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLineRemote.java` |
| `TMG_InvUseLineSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLineSet.java` |
| `TMG_InvUseLineSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_InvUseLineSetRemote.java` |
| `TMG_IssueCurrentItem` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/virtual/TMG_IssueCurrentItem.java` |
| `TMG_MatRecTrans` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTrans.java` |
| `TMG_MatRecTransCost` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCost.java` |
| `TMG_MatRecTransCostRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCostRemote.java` |
| `TMG_MatRecTransCostSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCostSet.java` |
| `TMG_MatRecTransCostSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransCostSetRemote.java` |
| `TMG_MatRecTransSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatRecTransSet.java` |
| `TMG_MatUseTrans` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatUseTrans.java` |
| `TMG_MatUseTransSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_MatUseTransSet.java` |
| `TMG_ServRecTransCost` | MBO | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCost.java` |
| `TMG_ServRecTransCostRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCostRemote.java` |
| `TMG_ServRecTransCostSet` | Set | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCostSet.java` |
| `TMG_ServRecTransCostSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/inventory/TMG_ServRecTransCostSetRemote.java` |

### invoice (12 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldInvoiceLinePONum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_FldInvoiceLinePONum.java` |
| `TMG_FldInvoicePONum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_FldInvoicePONum.java` |
| `TMG_FldInvoiceVendor` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_FldInvoiceVendor.java` |
| `TMG_Invoice` | MBO | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_Invoice.java` |
| `TMG_InvoiceCost` | MBO | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoiceCost.java` |
| `TMG_InvoicePayment` | MBO | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoicePayment.java` |
| `TMG_InvoiceRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoiceRemote.java` |
| `TMG_InvoiceSet` | Set | `TMGMaximo/businessobjects/tmg/app/invoice/TMG_InvoiceSet.java` |
| `TMG_RevInvoiceInput` | MBO | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInput.java` |
| `TMG_RevInvoiceInputRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInputRemote.java` |
| `TMG_RevInvoiceInputSet` | Set | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInputSet.java` |
| `TMG_RevInvoiceInputSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/invoice/virtual/TMG_RevInvoiceInputSetRemote.java` |

### item (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `FldSC_AvgCostItemOrgInfo` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/item/FldSC_AvgCostItemOrgInfo.java` |

### labor (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_ServRecTrans` | MBO | `TMGMaximo/businessobjects/tmg/app/labor/TMG_ServRecTrans.java` |

### mr (5 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldMRGLDebitAcct` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRGLDebitAcct.java` |
| `TMG_FldMRLineGlDebitAcct` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRLineGlDebitAcct.java` |
| `TMG_FldMRLineStoreloc` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRLineStoreloc.java` |
| `TMG_FldMRWonum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/mr/TMG_FldMRWonum.java` |
| `TMG_MR` | MBO | `TMGMaximo/businessobjects/tmg/app/mr/TMG_MR.java` |

### person (2 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldPersonDelegate` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/person/TMG_FldPersonDelegate.java` |
| `TMG_FldPersonID` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/person/TMG_FldPersonID.java` |

### plus/asset (19 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FegLocations` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocations.java` |
| `TMG_FegLocationsRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocationsRemote.java` |
| `TMG_FegLocationsSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocationsSet.java` |
| `TMG_FegLocationsSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegLocationsSetRemote.java` |
| `TMG_FegRelate` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelate.java` |
| `TMG_FegRelateRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelateRemote.java` |
| `TMG_FegRelateSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelateSet.java` |
| `TMG_FegRelateSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegRelateSetRemote.java` |
| `TMG_Fegs` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_Fegs.java` |
| `TMG_FegsRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegsRemote.java` |
| `TMG_FegsSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegsSet.java` |
| `TMG_FegsSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FegsSetRemote.java` |
| `TMG_FldChildFegId` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FldChildFegId.java` |
| `TMG_FldFegCriticality` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_FldFegCriticality.java` |
| `TMG_PlusAsset` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_PlusAsset.java` |
| `TMG_Revlog` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_Revlog.java` |
| `TMG_RevlogRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_RevlogRemote.java` |
| `TMG_RevlogSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_RevlogSet.java` |
| `TMG_RevlogSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plus/app/asset/TMG_RevlogSetRemote.java` |

### plus/company (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusSC_CompNucQA` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/company/TMG_PlusSC_CompNucQA.java` |

### plus/inventory (7 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusFldInventorySCOnOrderQty` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusFldInventorySCOnOrderQty.java` |
| `TMG_PlusFldMatUseTransGLAcct` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusFldMatUseTransGLAcct.java` |
| `TMG_PlusInventory` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusInventory.java` |
| `TMG_PlusInventoryRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusInventoryRemote.java` |
| `TMG_PlusReorder` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusReorder.java` |
| `TMG_PlusReorderItemsSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/inventory/virtual/TMG_PlusReorderItemsSet.java` |
| `TMG_PlusReorderSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/inventory/TMG_PlusReorderSet.java` |

### plus/item (3 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusFldItemNum` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusFldItemNum.java` |
| `TMG_PlusItem` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusItem.java` |
| `TMG_PlusItemRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/item/TMG_PlusItemRemote.java` |

### plus/labor (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusVLabTrans` | MBO | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTrans.java` |
| `TMG_PlusVLabTransRemote` | Remote | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTransRemote.java` |
| `TMG_PlusVLabTransSet` | Set | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTransSet.java` |
| `TMG_PlusVLabTransSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plusv/app/labor/TMG_PlusVLabTransSetRemote.java` |

### plus/location (2 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldPlusCriticality` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/location/TMG_FldPlusCriticality.java` |
| `TMG_PlusLocation` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/location/TMG_PlusLocation.java` |

### plus/permit (5 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusFldRelatedRecWonum` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusFldRelatedRecWonum.java` |
| `TMG_PlusPermit` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermit.java` |
| `TMG_PlusPermitRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermitRemote.java` |
| `TMG_PlusPermitSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermitSet.java` |
| `TMG_PlusPermitSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plus/app/permit/TMG_PlusPermitSetRemote.java` |

### plus/person (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusVPerson` | MBO | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPerson.java` |
| `TMG_PlusVPersonRemote` | Remote | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPersonRemote.java` |
| `TMG_PlusVPersonSet` | Set | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPersonSet.java` |
| `TMG_PlusVPersonSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plusv/app/person/TMG_PlusVPersonSetRemote.java` |

### plus/pm (2 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusFldNewPMDueDate` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/pm/virtual/TMG_PlusFldNewPMDueDate.java` |
| `TMG_PlusFldPMPlusNewNextDate` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/pm/virtual/TMG_PlusFldPMPlusNewNextDate.java` |

### plus/po (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusFldPOTermPlusItemNum` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusFldPOTermPlusItemNum.java` |
| `TMG_PlusPO` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusPO.java` |
| `TMG_PlusPOLine` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusPOLine.java` |
| `TMG_PlusPOLineSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/po/TMG_PlusPOLineSet.java` |

### plus/pr (2 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusPR` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/pr/TMG_PlusPR.java` |
| `TMG_PlusPRLine` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/pr/TMG_PlusPRLine.java` |

### plus/rfq (7 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusQuotationLine` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLine.java` |
| `TMG_PlusQuotationLineRemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLineRemote.java` |
| `TMG_PlusQuotationLineSet` | Set | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLineSet.java` |
| `TMG_PlusQuotationLineSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusQuotationLineSetRemote.java` |
| `TMG_PlusRFQ` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusRFQ.java` |
| `TMG_PlusRFQLine` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusRFQLine.java` |
| `TMG_PlusRFQVendor` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/rfq/TMG_PlusRFQVendor.java` |

### plus/serviceitem (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PlusServiceItem` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/serviceitem/TMG_PlusServiceItem.java` |

### plus/workorder (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FldOraValue` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_FldOraValue.java` |
| `TMG_PlusFldWOPlusNewPMDuedate` | FieldValidator | `TMGMaximo/businessobjects/tmg/plus/app/workorder/virtual/TMG_PlusFldWOPlusNewPMDuedate.java` |
| `TMG_PlusWO` | MBO | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_PlusWO.java` |
| `TMG_PlusWORemote` | Remote | `TMGMaximo/businessobjects/tmg/plus/app/workorder/TMG_PlusWORemote.java` |

### pmcr (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_Pmcr` | MBO | `TMGMaximo/businessobjects/tmg/app/pmcr/TMG_Pmcr.java` |

### po (8 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_ReceiptInput` | MBO | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInput.java` |
| `TMG_ReceiptInputFind` | MBO | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFind.java` |
| `TMG_ReceiptInputFindRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFindRemote.java` |
| `TMG_ReceiptInputFindSet` | Set | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFindSet.java` |
| `TMG_ReceiptInputFindSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputFindSetRemote.java` |
| `TMG_ReceiptInputRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputRemote.java` |
| `TMG_ReceiptInputSet` | Set | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputSet.java` |
| `TMG_ReceiptInputSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/po/virtual/TMG_ReceiptInputSetRemote.java` |

### pssolutions (1 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_PSSPVWOActivity` | MBO | `TMGMaximo/businessobjects/tmg/pssolutions/app/primavera/workorder/TMG_PSSPVWOActivity.java` |

### tmg_jsb (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_Jsb` | MBO | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_Jsb.java` |
| `TMG_JsbRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_JsbRemote.java` |
| `TMG_JsbSet` | Set | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_JsbSet.java` |
| `TMG_JsbSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/tmg_jsb/TMG_JsbSetRemote.java` |

### tmg_reportingqueue (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_ReportingQueue` | MBO | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueue.java` |
| `TMG_ReportingQueueRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueueRemote.java` |
| `TMG_ReportingQueueSet` | Set | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueueSet.java` |
| `TMG_ReportingQueueSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/tmg_reportingqueue/TMG_ReportingQueueSetRemote.java` |

### tmg_reportqueue (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_ReportQueue` | MBO | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueue.java` |
| `TMG_ReportQueueRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueueRemote.java` |
| `TMG_ReportQueueSet` | Set | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueueSet.java` |
| `TMG_ReportQueueSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/tmg_reportqueue/TMG_ReportQueueSetRemote.java` |

### ticket (3 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_Incident` | MBO | `TMGMaximo/businessobjects/tmg/app/ticket/TMG_Incident.java` |
| `TMG_Problem` | MBO | `TMGMaximo/businessobjects/tmg/app/ticket/TMG_Problem.java` |
| `TMG_SR` | MBO | `TMGMaximo/businessobjects/tmg/app/ticket/TMG_SR.java` |

### workflow (4 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_WFInstance` | MBO | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstance.java` |
| `TMG_WFInstanceRemote` | Remote | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstanceRemote.java` |
| `TMG_WFInstanceSet` | Set | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstanceSet.java` |
| `TMG_WFInstanceSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/workflow/TMG_WFInstanceSetRemote.java` |

### workorder (14 files)

| Class | Type | Java File |
|-------|------|-----------|
| `TMG_FeedBackLog` | MBO | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLog.java` |
| `TMG_FeedBackLogRemote` | Remote | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLogRemote.java` |
| `TMG_FeedBackLogSet` | Set | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLogSet.java` |
| `TMG_FeedBackLogSetRemote` | SetRemote | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FeedBackLogSetRemote.java` |
| `TMG_FldWOActivityPersonGroup` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOActivityPersonGroup.java` |
| `TMG_FldWOChangeStatus` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_FldWOChangeStatus.java` |
| `TMG_FldWOJobPlan` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOJobPlan.java` |
| `TMG_FldWOPersonGroup` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWOPersonGroup.java` |
| `TMG_FldWpMatItemNum` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWpMatItemNum.java` |
| `TMG_FldWpMatLineType` | FieldValidator | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_FldWpMatLineType.java` |
| `TMG_WOConstraintDate` | MBO | `TMGMaximo/businessobjects/tmg/app/workorder/virtual/TMG_WOConstraintDate.java` |
| `TMG_WPMaterial` | MBO | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_WPMaterial.java` |
| `TMG_WPMaterialSet` | Set | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_WPMaterialSet.java` |
| `TMG_WPService` | MBO | `TMGMaximo/businessobjects/tmg/app/workorder/TMG_WPService.java` |

---

## Conversion Priority Summary

| Category | Files | Priority | Notes |
|----------|-------|----------|-------|
| MBO | 66 | High | Core business logic — convert to object scripts |
| FieldValidator | 50 | High | Convert to attribute LP scripts |
| Set | 30 | Medium | Collection classes — convert if custom logic |
| Remote | 25 | Low | EJB interfaces — Java 17 migrate only, not to scripts |
| SetRemote | 20 | Low | EJB set interfaces — Java 17 migrate only |

| Module | Files |
|--------|-------|
| clr | 16 |
| common | 5 |
| company | 2 |
| contract | 9 |
| cpr | 1 |
| financial | 1 |
| iface/intmsgtrk | 1 |
| inventory | 27 |
| invoice | 12 |
| item | 1 |
| labor | 1 |
| mr | 5 |
| person | 2 |
| plus/asset | 19 |
| plus/company | 1 |
| plus/inventory | 7 |
| plus/item | 3 |
| plus/labor | 4 |
| plus/location | 2 |
| plus/permit | 5 |
| plus/person | 4 |
| plus/pm | 2 |
| plus/po | 4 |
| plus/pr | 2 |
| plus/rfq | 7 |
| plus/serviceitem | 1 |
| plus/workorder | 4 |
| pmcr | 1 |
| po | 8 |
| pssolutions | 1 |
| tmg_jsb | 4 |
| tmg_reportingqueue | 4 |
| tmg_reportqueue | 4 |
| ticket | 3 |
| workflow | 4 |
| workorder | 14 |
