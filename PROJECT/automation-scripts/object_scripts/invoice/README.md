# INVOICE Object Automation Scripts

## Overview

This folder contains automation scripts converted from the Java MBO customization `TMG_Invoice`. These scripts implement object-level logic for the INVOICE Maximo object, which extends the base Invoice functionality.

**Converted From**: 
- Java Package: `tmg.app.invoice`
- Java Classes: 
  - `TMG_Invoice.java` (MBO)
  - `TMG_InvoiceSet.java` (MBOSet)
  - `TMG_InvoiceRemote.java` (Remote Interface)
  - `TMG_InvoiceSetRemote.java` (Remote Interface - MBOSet)

**Primary Functionality**: CLR (Contractor Labor Reporting) invoice processing with receipt transaction creation

**PWC Review Assessment**:
- **Convert to AutoScript**: Yes
- **Complexity**: Complex
- **Status**: High Priority
- **Business Area**: Invoice Processing, CLR Timesheet Integration
- **Code Metrics**: 418 lines (Java), Multiple TRs/PPMs

---

## Scripts

### 1. invoice.obj.save.py

**Launch Point Type**: Object Launch Point (SAVE)  
**Event**: Save  
**Object**: INVOICE

**Purpose**: 
- Override save() method to add debug logging for invoice save operations
- Provides audit trail for invoice modifications

**Business Logic**:
- Logs entry and exit of save operations
- Parent save() functionality handled automatically by Maximo

**Launch Point Configuration**:
```
Launch Point Name: INVOICE_OBJ_SAVE
Launch Point Type: OBJECT
Active: Yes
Object: INVOICE
Event: SAVE
Script: invoice.obj.save
```

---

### 2. invoice.action.doclrprocess.py

**Launch Point Type**: Action Launch Point (Custom Method)  
**Event**: Custom Action  
**Object**: INVOICE

**Purpose**: 
- Create receipt transactions for CLR (Contractor Labor Reporting) invoices
- Process invoices where PO lines don't require receipts but are tied to LABOR contracts
- Generate MATRECTRANS and SERVRECTRANS records based on line types
- Update work order costs for service receipts
- Create INVOICEMATCH records for invoice reconciliation

**Business Logic**:
1. **Validation Phase**:
   - Check if receipts exist for invoice lines when RECEIPTREQD=true
   - Exit early if no receipts and status is APPR/PAID
   - Identify non-CAMP labor contracts

2. **Material Receipt Processing** (ITEM/MATERIAL line types):
   - Create MATRECTRANS records
   - Set ISSUETYPE to "INVOICE" first (TR 17935)
   - Copy PO, quantity, site, and cost information
   - Handle negative quantities for WAPPR/CANCEL statuses
   - Set work order references
   - Set GL debit/credit accounts
   - Copy all 5 tax codes
   - Calculate loaded cost including taxes (TR 18690)
   - Create INVOICEMATCH lines (PPM 31656)

3. **Service Receipt Processing** (SERVICE/STDSERVICE line types, non-LABOR):
   - Create SERVRECTRANS records
   - Set change tracking (date/user)
   - Set ISSUETYPE to "INVOICE" first (TR 17935)
   - Copy PO, quantity, and cost information
   - Set work order references
   - Increment work order actual service cost (CC4459110-12, CC5044982-12)
   - Set GL accounts, exchange rates, and tax codes
   - Calculate loaded cost including taxes (TR 18692)
   - Create INVOICEMATCH lines (PPM 31656)

4. **Special Handling**:
   - Non-CAMP labor contracts checked via tmg_concamp=0
   - Labor type invoices (invoicelin1='LABOR') excluded from service receipt creation (CC5044982-12)
   - Work order cost updates use reference objects to avoid refetch errors (TR 21317)
   - All MboSets properly closed to prevent memory leaks (TR 17022, TR 21685)

**Input Parameters**:
- `desiredStatus` (String): Target status (APPR, PAID, WAPPR, CANCEL)

**TR/PPM References**:
- TR007595, TR011833 - Initial CLR processing
- TR 14971 - Receipt quantity handling (resolved via PMR)
- TR 16924 - Hash map initialization
- TR 17022 - MboSet closure to prevent memory leaks
- TR 17935 - ISSUETYPE setting order
- TR 18690 - Material loaded cost calculation
- TR 18692 - Service loaded cost calculation
- TR 19795 - Relationship refactoring
- TR 21317 - Work order reference handling
- TR 21555 - Invoice cancellation
- TR 21685 - MboSet save and close
- TR 022263 - Project merge
- CC4459110-12 - Work order service cost updates
- CC5044982-12 - Labor receipt inhibition, refetch error fix
- CC4778243-1 - Change tracking for LR Invoice Cron
- Defect 2493 - getAllUninvoicedServReceipts parameter
- ALM 4062 - Method argument corrections
- ALM 4567 - Invoice update restrictions
- PPM 31656 - INVOICEMATCH record creation
- PPM 41344 - MIF removal

**Converted From**: `TMG_Invoice.doCLRProcess()` method

**Launch Point Configuration**:
```
Launch Point Name: INVOICE_ACT_DOCLRPROCESS
Launch Point Type: ACTION
Active: Yes
Object: INVOICE
Action: DOCLRPROCESS
Script: invoice.action.doclrprocess
Script Language: python

Script Variables:
- desiredStatus (String) - Target invoice status
```

**Usage**:
This action is typically called from:
- Invoice approval workflow
- CLR Timesheet approval process
- Invoice status change handlers

Example invocation from another script:
```python
# From invoice status change or approval script
mbo.invokeAction("DOCLRPROCESS", "APPR")
```

---

## Notes on Status Handler

The original Java class also overrides `getStatusHandler()` to return `TMG_InvoiceStatusHandler`. In Maximo 7.6+, status handlers cannot be directly replaced via automation scripts. The status handler class (`TMG_InvoiceStatusHandler`) must remain as Java code.

**Status Handler Location**: `tmg.app.invoice.TMG_InvoiceStatusHandler.java`

**Status Handler Registration**: Configured via MaxVars or database registry

---

## Conversion Summary

**Converted Scripts**: 2
- invoice.obj.save.py (Simple logging override)
- invoice.action.doclrprocess.py (Complex CLR processing)

**Not Converted**: 1
- getStatusHandler() - Must remain Java (status handlers not supported in automation scripts)

**Conversion Status**: ✅ Partially Complete
- All automation-compatible methods converted
- Status handler remains as Java (expected limitation)

---

## Testing Checklist

### invoice.obj.save.py
- [ ] Verify logging appears in INVOICE logger
- [ ] Confirm save operations complete successfully
- [ ] Check no regression in standard invoice save behavior

### invoice.action.doclrprocess.py
- [ ] Test with LABOR contract invoices (non-CAMP)
- [ ] Test material line processing (ITEM/MATERIAL)
  - [ ] Verify MATRECTRANS creation
  - [ ] Verify loaded cost calculation with taxes
  - [ ] Verify INVOICEMATCH creation
  - [ ] Verify work order material cost updates
- [ ] Test service line processing (SERVICE/STDSERVICE)
  - [ ] Verify SERVRECTRANS creation
  - [ ] Verify loaded cost calculation with taxes
  - [ ] Verify INVOICEMATCH creation
  - [ ] Verify work order service cost increments
- [ ] Test status transitions
  - [ ] APPR status
  - [ ] PAID status
  - [ ] WAPPR status (negative quantities)
  - [ ] CANCEL status (negative quantities)
- [ ] Test with receipt-required PO lines
- [ ] Test with non-receipt-required PO lines
- [ ] Test CAMP vs non-CAMP contracts
- [ ] Test LABOR line type exclusion for service receipts
- [ ] Verify no memory leaks (MboSet closures)
- [ ] Verify GL account assignments
- [ ] Verify tax code propagation (all 5 codes)
- [ ] Verify exchange rate handling

---

## Dependencies

**Required Maximo Objects**:
- INVOICE
- INVOICELINE
- INVOICECOST
- MATRECTRANS
- SERVRECTRANS
- CONTRACT
- POLINE
- WORKORDER
- INVOICEMATCH

**Required Relationships**:
- INVOICE.INVOICELINE
- INVOICELINE.INVOICECOST
- INVOICELINE.POLINE
- INVOICELINE.CONTRACTREF
- INVOICE.TMG_CLRMATRECTRANS
- INVOICE.TMG_CLRSERVRECTRANS

**Required Attributes**:
- INVOICE: CONTRACTREFNUM, EXCHANGERATE2
- INVOICELINE: PONUM, POLINENUM, INVOICEQTY, LINETYPE, INVOICENUM, UNITCOST, LINECOST, PRORATECOST, CONVERSION, tax1code-tax5code, invoicelin1
- POLINE: RECEIPTREQD, LINETYPE, SITEID
- CONTRACT: CONTRACTNUM, CONTRACTTYPE, tmg_concamp
- INVOICECOST: refwo, gldebitacct, glcreditacct
- MATRECTRANS: ISSUETYPE, PONUM, POLINENUM, RECEIPTQUANTITY, POSITEID, UNITCOST, REFWO, WONUM, gldebitacct, glcreditacct, INVOICENUM, tax1code-tax5code, LINECOST, LOADEDCOST, CONVERSION
- SERVRECTRANS: ISSUETYPE, PONUM, POLINENUM, QTYTORECEIVE, POSITEID, REFWO, WONUM, gldebitacct, glcreditacct, INVOICENUM, currencyunitcost, currencylinecost, PRORATECOST, EXCHANGERATE2, tax1code-tax5code, LINECOST, LOADEDCOST, changedate, changeby

---

## Migration Notes

**Java Code Remaining**:
- `TMG_InvoiceStatusHandler.java` - Cannot be converted to automation script
- Status handler registration must be maintained in Java

**Configuration Changes Required**:
1. Create INVOICE_OBJ_SAVE launch point
2. Create INVOICE_ACT_DOCLRPROCESS action launch point
3. Deploy and activate both scripts
4. Test in development environment before production deployment
5. Verify TMG_InvoiceStatusHandler Java class remains deployed

**Performance Considerations**:
- Large invoice batches may require tuning
- MboSet closures critical for memory management
- Consider transaction size limits for bulk operations

---

## Related Documentation

- CLR Timesheet Processing Guide
- Invoice Match Reconciliation Process
- Work Order Cost Accounting Procedures
- Contract Labor Billing Procedures
