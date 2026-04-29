# WPMATERIAL (Work Plan Material) Module

## Overview

The WPMATERIAL module handles work order material planning business logic, including issue logic integration and material status determination for work orders.

## Business Purpose

Work Plan Materials (WPMATERIAL) represent materials planned for work orders. This module ensures:
- Issue logic status is calculated when materials are added/saved
- Integration with TMG_IssueLogicAlgo for inventory approval
- Support for regular work orders, permit work orders, and Primavera activities
- Proper handling of direct requisitions and storeroom locations

## Scripts

### 1. wpmaterial.obj.add.py
**Purpose**: Trigger issue logic recalculation when material added to work order

**Launch Point**: Object (ADD event)

**Business Rules** (TR17927, TR20002):
- Get owning work order (handles nested ownership for tasks)
- Set TMG_UPDATEISLOGIC flag on work order
- Skip if work order already being saved
- Skip for new records (not yet saved)
- Support WORKORDER and PLUSPERMIT objects

**Usage**:
- Executes automatically when new material added to work order
- Triggers issue logic during subsequent work order save

**TR/ALM References**:
- TR17927: Trigger issue logic calculations
- TR20002: Run issue logic after WO save

**Dependencies**: WO, PlusPermit objects

---

### 2. wpmaterial.obj.save.py
**Purpose**: Execute issue logic and trigger work order save when material saved

**Launch Point**: Object (SAVE event)

**Business Rules** (SC-4/5.1 Issue Logic with 2nd Amendment):

#### Organization Check:
- Only ORG1 organization processes issue logic
- Site must have TMG_ISLOGICSTATE flag enabled
- Part of controlled rollout

#### Issue Logic Execution:
- Process only WAPPR (waiting approval) status work orders
- Skip if TMG_ISSUELOGIC already set (2nd amendment)
- Handle direct requisitions without location:
  - Find primary storeroom
  - Check if item stocked
  - Evaluate based on evaluation code
- Check for ONE-TIME or REJECT status (skip re-run)
- Set to REVIEW if no evaluation code (TR21179)
- Auto-approve for evaluation codes T, J, G (PPM33237)
- Support work orders without assets (PPM37442)

#### Work Order Integration:
- Call save on TMG_PlusWO to trigger issue logic
- Support PlusPermit work orders (ALM3269)
- Support Primavera activities
- Skip for PRLINE owners (Clarify 4646007-1)

**Error Messages**: None specific (logs only)

**TR/CC/PPM References**:
- TR17927: Trigger issue logic on save
- TR20710: Issue logic for permit work orders
- TR21179: Set REVIEW if no evaluation code
- ALM3269: Support for permit work orders
- PPM33237: T, J, G evaluation codes for auto-approval
- PPM37442: Issue logic for WOs without assets
- Clarify 4646007-1: Skip PRLINE to avoid attribute errors

**Dependencies**: 
- TMG_IssueLogicAlgo utility
- WO, PlusPermit objects
- TMG_PlusWO, TMG_PSSPVWOActivity
- INVENTORY, LOCATIONS
- SITE (for TMG_ISLOGICSTATE flag)

---

## Issue Logic Algorithm

The Issue Logic algorithm (SC-4/5.1 with 2nd Amendment) evaluates material requests against inventory status:

### Evaluation Codes (PPM33237):
- **T, J, G**: Auto-approve (new items, job-specific, good condition)
- **No Code**: Route to REVIEW status
- **Other Codes**: Run full Issue Logic evaluation

### States:
- **WAPPR**: Waiting for approval (requires evaluation)
- **APPR**: Approved (can proceed with material issue)
- **REVIEW**: Requires manual review
- **ONE-TIME**: One-time approval (no re-evaluation)
- **REJECT**: Rejected (no re-evaluation)

### Organization Scope:
- Currently ORG1 organization only
- Site-level enablement via TMG_ISLOGICSTATE flag
- Controlled rollout approach

### Direct Requisition Handling:
When DIRECTREQ is true and no location specified:
1. Find primary storeroom (isdefault=1, type='STOREROOM')
2. Check if item stocked in primary storeroom
3. Get evaluation code from inventory
4. Apply auto-approve logic or set to REVIEW

---

## Configuration Requirements

### Database Changes:
- WPMATERIAL.TMG_ISSUELOGIC (VARCHAR 20)
- LOCATIONS.TMG_ISLOGICSTATE (SMALLINT) - Site flag
- INVENTORY.TMG_EVALUATIONCODE (VARCHAR 10)
- WORKORDER.TMG_UPDATEISLOGIC (SMALLINT) - Trigger flag

### Related Objects:
- WORKORDER (WO)
- PLUSPERMIT (Permit work orders)
- TMG_PlusWO (TMG custom work order)
- TMG_PSSPVWOActivity (Primavera activities)
- INVENTORY
- LOCATIONS (Storerooms)
- SITE

---

## Testing Scenarios

### 1. Material Addition:
```python
# Test Case 1: Add material to work order
wo = mbo.getMboSet("WORKORDER").getMbo(0)
wpmaterial_set = wo.getMboSet("WPMATERIAL")
wpmaterial = wpmaterial_set.add()
wpmaterial.setValue("ITEMNUM", "ITEM123")
# Expected: TMG_UPDATEISLOGIC set on work order

# Test Case 2: Add material to task
task = mbo.getMboSet("WOACTIVITY").getMbo(0)
wpmaterial_set = task.getMboSet("WPMATERIAL")
wpmaterial = wpmaterial_set.add()
# Expected: TMG_UPDATEISLOGIC set on parent work order
```

### 2. Material Save - Issue Logic:
```python
# Test Case 1: Save material in ORG1 with site enabled
# Organization: ORG1
# Site: TMG_ISLOGICSTATE = Yes
# WO Status: WAPPR
wpmaterial.setValue("ITEMNUM", "ITEM123")
wpmaterial.save()
# Expected:
#   - Issue logic runs
#   - TMG_ISSUELOGIC set on material
#   - Work order save triggered

# Test Case 2: Auto-approve (T evaluation code)
# Item with TMG_EVALUATIONCODE = 'T'
wpmaterial.setValue("ITEMNUM", "ITEM_T")
wpmaterial.save()
# Expected:
#   - TMG_ISSUELOGIC = 'APPR'
#   - No manual review needed

# Test Case 3: Review (no evaluation code)
# Item without TMG_EVALUATIONCODE
wpmaterial.setValue("ITEMNUM", "ITEM_NOCODE")
wpmaterial.save()
# Expected:
#   - TMG_ISSUELOGIC = 'REVIEW'
#   - Manual review required

# Test Case 4: Non-ORG1 organization
# Organization: Not ORG1
wpmaterial.save()
# Expected:
#   - Issue logic skipped
#   - Normal save processing

# Test Case 5: Direct requisition
# DIRECTREQ = true, no LOCATION
wpmaterial.setValue("DIRECTREQ", True)
wpmaterial.setValue("ITEMNUM", "ITEM123")
wpmaterial.save()
# Expected:
#   - Primary storeroom located
#   - Evaluation code checked
#   - TMG_ISSUELOGIC set accordingly

# Test Case 6: WO without asset (PPM37442)
# Work order has no asset
wpmaterial.save()
# Expected:
#   - TMG_ISSUELOGIC = 'REVIEW'
```

### 3. Permit Work Orders:
```python
# Test Case 1: Permit work order material
# Work order type: PLUSPERMIT
permit_wo = mbo.getMboSet("PLUSPERMIT").getMbo(0)
wpmaterial_set = permit_wo.getMboSet("WPMATERIAL")
wpmaterial = wpmaterial_set.add()
wpmaterial.setValue("ITEMNUM", "ITEM123")
wpmaterial.save()
# Expected:
#   - Issue logic called via check_call_to_issue_logic
#   - Proper evaluation completed
```

---

## Known Issues / Limitations

1. **Issue Logic Scope**: Currently ORG1 organization only
2. **Site Enablement**: Requires TMG_ISLOGICSTATE flag on LOCATIONS
3. **Evaluation Codes**: Limited to T, J, G for auto-approval
4. **PRLINE Skip**: Cannot process materials from PR lines (attribute mismatch)
5. **Work Order Save**: May trigger multiple saves in nested scenarios

---

## Migration Notes

### Converted from Java:
- Class: `tmg.app.workorder.TMG_WPMaterial.java` (364 LOC)
- Methods converted:
  - add() → wpmaterial.obj.add.py
  - runIssueLogicAfterWOSave() → wpmaterial.obj.add.py
  - save() → wpmaterial.obj.save.py
  - customSave() → wpmaterial.obj.save.py
  - checkCallToIssueLogic() → wpmaterial.obj.save.py
  - callIssueLogic() → wpmaterial.obj.save.py
  - closeSet() → Handled by try/finally blocks

### Not Converted:
- init() - No custom logic (removed tax class code for EF project)
- modify() - Standard lifecycle method
- delete() - Standard lifecycle method
- undelete() - Standard lifecycle method
- appValidate() - No custom logic

---

## References

### TR/CC/PPM/ALM:
- **TR17927**: Trigger issue logic calculations on material save
- **TR20002**: Run issue logic after work order has been saved
- **TR20710**: Issue logic for permit work orders
- **TR21179**: Set to Review if evaluation code is null
- **ALM3269**: Support for permit work orders and regular WOs
- **PPM33237**: T, J, G evaluation codes for auto-approval
- **PPM37442**: Issue logic will be Review for WO without asset
- **ALM5787**: No Tax Classes on PM WO WPMaterial (removed)
- **Clarify 4646007-1**: Do not check PMNUM if material associated to PR

### Knowledge Base:
- `maximo_script_patterns_reference.md` - Pattern reference
- `LAUNCH_POINT_REFERENCE_EXAMPLES.md` - Launch point examples
- `NAMING_CONVENTIONS.md` - Naming standards

---

## Support

For questions or issues with this module:
1. Review LAUNCH_POINT_CONFIGURATION_GUIDE.md for setup
2. Check SCRIPT_CONFIGURATION.md for deployment steps
3. Verify database schema changes are applied
4. Test in non-production environment first
5. Check Maximo logs for issue logic execution details
