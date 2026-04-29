# TMG_TS (Timesheet) Object Scripts

**Object:** TMG_TS  
**Module:** CLR / Timesheet  
**Status:** ✅ Converted  
**Conversion Date:** 2025-12-01

## Overview

TMG_TS is the main timesheet object for CLR (Contractor Labor Reporting) module. It manages timesheet records including labor lines, extra charges, PO references, financial validation (POET), and cost calculations.

## Converted Scripts

### 1. ts.obj.save.py

**Launch Point Type:** Object  
**Event:** SAVE (beforeSave)  
**Purpose:** Track changes to timesheet records

**Business Logic:**
- Update tmg_changedate with current server date
- Update tmg_changeby with current user name
- Only for existing modified records (not new adds)

**TR/CC References:**
- CC5366303-1: Change tracking implementation
- CC5044982-11: Performance optimization (cost calcs moved to actions)

---

### 2. ts.obj.appvalidate.py

**Launch Point Type:** Object  
**Event:** SAVE (beforeSave - validation)  
**Purpose:** Validate POET combinations for timesheet lines

**Business Logic:**
- Validate Project-Organization-Expenditure Type-Task combinations
- Check labor lines (TMG_TSLINELAB) for modified financial fields
- Check extra lines (TMG_TSLINE) for modified financial fields
- Call TMG_POETValidation utility for Oracle Fusion validation
- Only validate for NEW or EDIT status timesheets

**Financial Fields:**
- tmg_gldebitacct: GL debit account
- tmg_debito: Project code
- tmg_debite: Expenditure type
- tmg_refwo: Reference work order (task)

---

### 3. ts.action.calculatetotalcost.py

**Launch Point Type:** Action  
**Action:** CALCULATETOTALCOST  
**Purpose:** Calculate total cost from line items

**Business Logic:**
- Sum TMG_LINECOST from all TMG_TSLINELAB (labor lines)
- Sum TMG_LINECOST from all TMG_TSLINE (extra lines)
- Add TMG_VENDOR_ASSESSED_TAX
- Set TMG_TOTALCOST field
- Skip deleted lines

**Formula:**
```
TOTALCOST = SUM(labor line costs) + SUM(extra line costs) + vendor assessed tax
```

**TR/CC References:**
- CC5044982-11: Moved from save() to action for performance

---

### 4. ts.action.calculateporemcost.py

**Launch Point Type:** Action  
**Action:** CALCULATEPOREMCOST  
**Purpose:** Calculate remaining PO cost after timesheet charges

**Business Logic:**
- Get PO total cost (exclude cancelled POs)
- Sum timesheet costs for same PO in APPR/CLOSE/INVOICED status
- Exclude current timesheet from calculation
- Return PO Total - Sum(Approved TS Costs)

**Formula:**
```
PO Remaining Cost = PO.TOTALCOST - SUM(TMG_TS.TMG_TOTALCOST)
Where: TMG_STATUS IN ('APPR', 'CLOSE', 'INVOICED') and TMG_PONUM = current PO
```

**TR/CC References:**
- EMR 163903-48536: PO cost calculation optimization

---

### 5. ts.action.gettspolinecostinfo.py

**Launch Point Type:** Action  
**Action:** GETTSPOLINECOSTINFO  
**Purpose:** Get cost information for each PO line used by timesheet

**Parameters:**
- None (returns ArrayList of HashMaps)

**Business Logic:**
- Return cost details for each PO line
- Calculate approved TS charges (APPR, CLOSE, INVOICED status)
- Calculate pending TS charges (NEW, SUBMIT status)
- Order by PO line number ascending

**Returns:**
```python
ArrayList of HashMap with keys:
- polinenum: PO line number (Integer)
- polinetype: PO line type (String)
- polinedesc: PO line description (String)
- polinecost: PO line cost (Double)
- tscharges: Approved timesheet charges (Double)
- pendingtscharges: Pending timesheet charges (Double)
```

**TR/CC References:**
- EMR 163903-48536: PO line cost information dialog

---

### 6. ts.action.duplicate.py

**Launch Point Type:** Action  
**Action:** DUPLICATE  
**Purpose:** Duplicate timesheet with all lines

**Parameters:**
- None (returns MboRemote)

**Business Logic:**
- Copy timesheet record (excluding skip fields)
- Copy all labor lines (TMG_TSLINELAB)
- Copy all extra lines (TMG_TSLINE)
- Recalculate total cost

**Skip Fields:**
- Identity: TMG_TSNUM, TMG_CREATEDBY, TMG_CREATEDDATE
- Workflow: TMG_WFAPPROVER, TMG_WFASSIGNEE, etc.
- Status: TMG_STATUS, TMG_STATUSDATE
- Calculated: TMG_TOTALCOST, TMG_PENDINGCOST, TMG_POREMCOST
- Invoice/Batch: TMG_INVOICENUM, TMG_BATCHFLAG
- Errors: TMG_TSERR, TMG_TSERRDATE

**TR/CC References:**
- CC5266303-1: Duplicate functionality

---

## Dependencies

### Maximo Objects Referenced
- **PO**: Purchase order for cost calculations
- **TMG_TSLINELAB**: Labor timesheet lines
- **TMG_TSLINE**: Extra timesheet lines (non-labor charges)
- **POLINE**: Purchase order lines for cost tracking

### Java Utilities Referenced
- **TMG_POETValidation**: Validates POET combinations against Oracle Fusion
- **SqlFormat**: SQL query formatting
- **MXServer**: Server utilities (getDate, etc.)

### Relationships
- TMG_TS_TSLINELAB: Labor lines relationship
- TMG_TS_TSLINE: Extra lines relationship
- TMG_TS_POLINE: PO lines relationship

---

## Testing Checklist

### Object Scripts
- [ ] ts.obj.save.py deploys successfully
- [ ] Change tracking updates on modify (not on add)
- [ ] ts.obj.appvalidate.py deploys successfully
- [ ] POET validation triggers for NEW/EDIT status
- [ ] POET validation calls TMG_POETValidation utility
- [ ] Validation errors display with line numbers

### Action Scripts
- [ ] ts.action.calculatetotalcost.py deploys successfully
- [ ] Total cost calculates correctly (labor + extra + tax)
- [ ] ts.action.calculateporemcost.py deploys successfully
- [ ] PO remaining cost calculates correctly
- [ ] ts.action.gettspolinecostinfo.py deploys successfully
- [ ] PO line cost info returns correct ArrayList
- [ ] ts.action.duplicate.py deploys successfully
- [ ] Duplicate creates new TS with all lines
- [ ] Duplicate skips identity/workflow/status fields

---

## Migration Notes

**Original Java Class:** `tmg.app.clr.TMG_Ts`  
**Lines of Code:** 526 Java → ~600 Python (split across 6 scripts)  
**Complexity:** Complex

**Methods Not Converted:**
- `initFieldFlagsOnMbo()`: Field-level security, kept in Java
- `skipCopyField()`: Used by duplicate, logic embedded in SKIP_FIELDS list
- `calculatePendingTotalCost()`: Private method, not exposed as action (can be added if needed)

**Known Issues:**
- TMG_POETValidation utility must exist for POET validation to work
- Cost calculations require proper timesheet line relationships

**Special Considerations:**
- Performance: Cost calculations moved from save() to action launch points (CC5044982-11)
- Financial Integration: POET validation integrates with Oracle Fusion ERP
- Change Tracking: Automatic for all modifications to existing records
- Duplication: Comprehensive field skip list maintains data integrity

**Cron Tasks Referenced (Not Converted):**
- TMG_ValClrTSCronTask: Timesheet validation cron (CC5044982-3)
- CLR Generate Invoice Cron: Uses TMG_calledFromCron flag

---

## See Also

- [SCRIPT_CONFIGURATION.md](SCRIPT_CONFIGURATION.md) - Deployment instructions
- [OBJECT_INVENTORY.md](../OBJECT_INVENTORY.md) - Full conversion tracking
- Knowledge-base/LAUNCH_POINT_REFERENCE_PATTERNS.md - Launch point patterns
- Knowledge-base/maximo_script_patterns_reference.md - Maximo scripting patterns
