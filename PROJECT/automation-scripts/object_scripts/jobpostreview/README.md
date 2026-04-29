# TMG_JobPostReview - Job Plan Post-Review Module

## Overview
This module manages post-review records associated with job plans in IBM Maximo. Post-reviews capture lessons learned and improvement opportunities after job plan execution. The module ensures proper initialization of post-review records and maintains parent-child relationships with job plans.

## Business Requirements
- Initialize post-reviews with parent job plan context
- Maintain referential integrity between job plans and post-reviews
- Prevent key field duplication during job plan copy operations
- Support continuous improvement through structured post-execution review

## Module Components

### 1. jobpostreview.obj.add.py
**Purpose**: Initialize post-review record when added to a job plan

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_JOBPOSTREVIEW
- **Event**: afterSave
- **Conditions**: add: True, update: False

**Business Logic**:
- Copies job plan number (`jpnum`) to post-review
- Copies job plan revision number (`pluscrevnum`) to `pluscjprevnum`
- Copies organization (`orgid`) from parent job plan
- Copies site (`siteid`) from parent job plan
- Notifies parent job plan that a component was added

**Error Handling**:
- Throws `MXApplicationException` if parent job plan is not found
- Validates all field values before setting

### 2. jobpostreview.obj.duplicate.py
**Purpose**: Control field copying during job plan duplication

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_JOBPOSTREVIEW
- **Event**: duplicate

**Business Logic**:
- Skips `jpnum` field (will be set from new parent job plan)
- Skips `pluscjprevnum` field (will be set from new parent revision)
- Allows all other fields to be copied normally

**Returns**:
- `True`: Skip the field (jpnum, pluscjprevnum)
- `False`: Copy the field normally

## Database Schema

### TMG_JOBPOSTREVIEW Table
Key fields managed by this module:

| Field | Type | Description | Source |
|-------|------|-------------|--------|
| `jpnum` | VARCHAR | Job plan number | Parent JOBPLAN.jpnum |
| `pluscjprevnum` | VARCHAR | Job plan revision | Parent JOBPLAN.pluscrevnum |
| `orgid` | VARCHAR | Organization | Parent JOBPLAN.orgid |
| `siteid` | VARCHAR | Site | Parent JOBPLAN.siteid |

## Parent-Child Relationship
- **Parent Object**: JOBPLAN (TMG_JobPlan)
- **Child Object**: TMG_JOBPOSTREVIEW (this module)
- **Relationship**: One job plan can have many post-reviews
- **Key Field**: `jpnum` references `JOBPLAN.jpnum`

## Conversion Notes

### Original Java Implementation
- **Class**: `tmg.app.jobplan.TMG_JobPostReview`
- **Methods Converted**:
  - `add()` → jobpostreview.obj.add.py
  - `skipCopyField()` → jobpostreview.obj.duplicate.py

### Key Differences from Java
1. **Parent Access**: 
   - Java: `getOwner().getOwner()` to access JobPlan
   - Python: Access via `post_review_set.jpOwner`

2. **Field Naming**:
   - Uses `jpnum` (not `tmg_jpnum` like TMG_JPFuncTest)
   - Both use `pluscjprevnum` for revision tracking

3. **Pattern Similarity**:
   - Nearly identical to TMG_JPFuncTest module
   - Same parent-child initialization pattern
   - Same duplication skip logic

## Testing Checklist
- [ ] Create new job plan with post-reviews
- [ ] Verify `jpnum` matches parent `jpnum`
- [ ] Verify `pluscjprevnum` matches parent `pluscrevnum`
- [ ] Verify `orgid` and `siteid` copy correctly
- [ ] Duplicate job plan and verify new post-reviews get new jpnum
- [ ] Verify duplicate skips jpnum/pluscjprevnum correctly
- [ ] Test with null orgid/siteid on parent job plan
- [ ] Test error handling when parent job plan is missing

## Dependencies
- **Maximo Objects**: JOBPLAN, TMG_JOBPOSTREVIEW
- **Python Modules**: 
  - `psdi.mbo.MboConstants`
  - `psdi.util.logging.MXLoggerFactory`
  - `psdi.util.MXApplicationException`

## Related Modules
- **TMG_JPFuncTest**: Identical parent-child pattern
- **TMG_JobPlan**: Parent object for post-reviews

## Related Documentation
- [Launch Point Reference Patterns](../../../Knowledge-base/LAUNCH_POINT_REFERENCE_PATTERNS.md)
- [Object Event Timing Guide](../../../Knowledge-base/OBJECT_EVENT_TIMING_GUIDE.md)
- [Maximo Script Patterns Reference](../../../Knowledge-base/maximo_script_patterns_reference.md)

## Maintenance History
| Date | Change | Author |
|------|--------|--------|
| 2025-12-04 | Initial conversion from Java MBO | Automation |

## Support
For issues or questions, refer to:
- Java source: `TMGMaximo/businessobjects/tmg/app/jobplan/TMG_JobPostReview.java`
- Related module: TMG_JPFuncTest (identical pattern)
