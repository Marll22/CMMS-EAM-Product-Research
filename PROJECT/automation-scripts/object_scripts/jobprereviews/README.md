# TMG_JobPreReviews - Job Plan Pre-Review Module

## Overview
This module manages pre-review records associated with job plans in IBM Maximo. Pre-reviews capture preparation and planning information before job plan execution. The module ensures proper initialization of pre-review records and maintains parent-child relationships with job plans.

## Business Requirements
- **ALM 2086**: Job plan pre-review setup and management
- Initialize pre-reviews with parent job plan context
- Maintain referential integrity between job plans and pre-reviews
- Prevent key field duplication during job plan copy operations
- Support proactive planning through structured pre-execution review

## Module Components

### 1. jobprereviews.obj.add.py
**Purpose**: Initialize pre-review record when added to a job plan

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_JOBPREREVIEWS
- **Event**: afterSave
- **Conditions**: add: True, update: False

**Business Logic**:
- Copies job plan number (`jpnum`) to pre-review
- Copies job plan revision number (`pluscrevnum`) to `pluscjprevnum`
- Copies organization (`orgid`) from parent job plan
- Copies site (`siteid`) from parent job plan
- Notifies parent job plan that a component was added

**Error Handling**:
- Throws `MXApplicationException` if parent job plan is not found
- Validates all field values before setting

### 2. jobprereviews.obj.duplicate.py
**Purpose**: Control field copying during job plan duplication

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_JOBPREREVIEWS
- **Event**: duplicate

**Business Logic**:
- Skips `jpnum` field (will be set from new parent job plan)
- Skips `pluscjprevnum` field (will be set from new parent revision)
- Allows all other fields to be copied normally

**Returns**:
- `True`: Skip the field (jpnum, pluscjprevnum)
- `False`: Copy the field normally

## Database Schema

### TMG_JOBPREREVIEWS Table
Key fields managed by this module:

| Field | Type | Description | Source |
|-------|------|-------------|--------|
| `jpnum` | VARCHAR | Job plan number | Parent JOBPLAN.jpnum |
| `pluscjprevnum` | VARCHAR | Job plan revision | Parent JOBPLAN.pluscrevnum |
| `orgid` | VARCHAR | Organization | Parent JOBPLAN.orgid |
| `siteid` | VARCHAR | Site | Parent JOBPLAN.siteid |

## Parent-Child Relationship
- **Parent Object**: JOBPLAN (TMG_JobPlan)
- **Child Object**: TMG_JOBPREREVIEWS (this module)
- **Relationship**: One job plan can have many pre-reviews
- **Key Field**: `jpnum` references `JOBPLAN.jpnum`

## Conversion Notes

### Original Java Implementation
- **Class**: `tmg.app.jobplan.TMG_JobPreReviews`
- **Methods Converted**:
  - `add()` → jobprereviews.obj.add.py
  - `skipCopyField()` → jobprereviews.obj.duplicate.py

### Key Differences from Java
1. **Parent Access**: 
   - Java: `getJpOwner()` method to access JobPlan
   - Python: Access via `pre_review_set.jpOwner`

2. **Pattern Similarity**:
   - Identical to TMG_JPFuncTest and TMG_JobPostReview modules
   - Same parent-child initialization pattern
   - Same duplication skip logic

## Testing Checklist
- [ ] Create new job plan with pre-reviews
- [ ] Verify `jpnum` matches parent `jpnum`
- [ ] Verify `pluscjprevnum` matches parent `pluscrevnum`
- [ ] Verify `orgid` and `siteid` copy correctly
- [ ] Duplicate job plan and verify new pre-reviews get new jpnum
- [ ] Verify duplicate skips jpnum/pluscjprevnum correctly
- [ ] Test with null orgid/siteid on parent job plan
- [ ] Test error handling when parent job plan is missing

## Dependencies
- **Maximo Objects**: JOBPLAN, TMG_JOBPREREVIEWS
- **Python Modules**: 
  - `psdi.mbo.MboConstants`
  - `psdi.util.logging.MXLoggerFactory`
  - `psdi.util.MXApplicationException`

## Related Modules
- **TMG_JPFuncTest**: Identical parent-child pattern
- **TMG_JobPostReview**: Identical parent-child pattern
- **TMG_JobPlan**: Parent object for pre-reviews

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
- ALM 2086: Job plan pre-review requirements
- Java source: `TMGMaximo/businessobjects/tmg/app/jobplan/TMG_JobPreReviews.java`
- Related modules: TMG_JPFuncTest, TMG_JobPostReview (identical pattern)
