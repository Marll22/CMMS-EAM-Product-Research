# TMG_JPFuncTest - Job Plan Functional Test Module

## Overview
This module manages functional test records associated with job plans in IBM Maximo. Functional tests define test procedures that must be completed during job plan execution. The module ensures proper initialization of functional test records and maintains parent-child relationships with job plans.

## Business Requirements
- **ALM 2086**: Job plan functional test setup and management
- Initialize functional tests with parent job plan context
- Maintain referential integrity between job plans and functional tests
- Prevent key field duplication during job plan copy operations

## Module Components

### 1. jpfunctest.obj.add.py
**Purpose**: Initialize functional test record when added to a job plan

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_JPFUNCTEST
- **Event**: afterSave
- **Conditions**: add: True, update: False

**Business Logic**:
- Copies job plan number (`jpnum`) to `tmg_jpnum`
- Copies job plan revision number (`pluscrevnum`) to `pluscjprevnum`
- Copies organization (`orgid`) from parent job plan
- Copies site (`siteid`) from parent job plan
- Notifies parent job plan that a component was added

**Error Handling**:
- Throws `MXApplicationException` if parent job plan is not found
- Validates all field values before setting

### 2. jpfunctest.obj.duplicate.py
**Purpose**: Control field copying during job plan duplication

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_JPFUNCTEST
- **Event**: duplicate

**Business Logic**:
- Skips `jpnum` field (will be set from new parent job plan)
- Skips `pluscjprevnum` field (will be set from new parent revision)
- Allows all other fields to be copied normally

**Returns**:
- `True`: Skip the field (jpnum, pluscjprevnum)
- `False`: Copy the field normally

## Database Schema

### TMG_JPFUNCTEST Table
Key fields managed by this module:

| Field | Type | Description | Source |
|-------|------|-------------|--------|
| `tmg_jpnum` | VARCHAR | Job plan number | Parent JOBPLAN.jpnum |
| `pluscjprevnum` | VARCHAR | Job plan revision | Parent JOBPLAN.pluscrevnum |
| `orgid` | VARCHAR | Organization | Parent JOBPLAN.orgid |
| `siteid` | VARCHAR | Site | Parent JOBPLAN.siteid |

## Parent-Child Relationship
- **Parent Object**: JOBPLAN (TMG_JobPlan)
- **Child Object**: TMG_JPFUNCTEST (this module)
- **Relationship**: One job plan can have many functional tests
- **Key Field**: `tmg_jpnum` references `JOBPLAN.jpnum`

## Conversion Notes

### Original Java Implementation
- **Class**: `tmg.app.jobplan.TMG_JPFuncTest`
- **Methods Converted**:
  - `add()` → jpfunctest.obj.add.py
  - `skipCopyField()` → jpfunctest.obj.duplicate.py

### Key Differences from Java
1. **Parent Access**: 
   - Java: `getOwner().getOwner()` to access JobPlan
   - Python: Access via `func_test_set.jpOwner`

2. **Field Validation**:
   - Java: `isNull()` checks on MBO
   - Python: Same `isNull()` method preserved

3. **Flags**:
   - Java: `MboConstants.NOACCESSCHECK | NOVALIDATION_AND_NOACTION`
   - Python: Same constants preserved from `psdi.mbo.MboConstants`

## Testing Checklist
- [ ] Create new job plan with functional tests
- [ ] Verify `tmg_jpnum` matches parent `jpnum`
- [ ] Verify `pluscjprevnum` matches parent `pluscrevnum`
- [ ] Verify `orgid` and `siteid` copy correctly
- [ ] Duplicate job plan and verify new functional tests get new jpnum
- [ ] Verify duplicate skips jpnum/pluscjprevnum correctly
- [ ] Test with null orgid/siteid on parent job plan
- [ ] Test error handling when parent job plan is missing

## Dependencies
- **Maximo Objects**: JOBPLAN, TMG_JPFUNCTEST
- **Python Modules**: 
  - `psdi.mbo.MboConstants`
  - `psdi.util.logging.MXLoggerFactory`
  - `psdi.util.MXApplicationException`

## Related Documentation
- [Launch Point Reference Patterns](../../../Knowledge-base/LAUNCH_POINT_REFERENCE_PATTERNS.md)
- [Object Event Timing Guide](../../../Knowledge-base/OBJECT_EVENT_TIMING_GUIDE.md)
- [Maximo Script Patterns Reference](../../../Knowledge-base/maximo_script_patterns_reference.md)

## Maintenance History
| Date | Change | Author |
|------|--------|--------|
| 2025-12-04 | Initial conversion from Java MBO | Automation |
| 2025-12-04 | ALM 2086 implementation | Automation |

## Support
For issues or questions, refer to:
- ALM 2086: Job plan functional test requirements
- Java source: `TMGMaximo/businessobjects/tmg/app/jobplan/TMG_JPFuncTest.java`
