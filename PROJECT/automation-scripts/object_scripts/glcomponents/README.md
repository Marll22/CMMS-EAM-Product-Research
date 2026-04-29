# TMG_GLComponents - GL Components Management

## Overview
Python automation scripts for TMG_GLCOMPONENTS object, converted from Java MBO `tmg.app.financial.TMG_GLComponents`.

**Module**: Financial  
**Object**: TMG_GLCOMPONENTS  
**Base Class**: psdi.app.financial.GLComponents  
**Complexity**: Medium  
**Total Scripts**: 2

## Business Purpose
Manages GL Components (Chart of Accounts components) with automatic ACTIVE flag updates based on effective start and end dates. This ensures that GL components are only active when they fall within their designated date range.

## Scripts

### 1. glcomponents.obj.add.py
- **Launch Point**: OBJECT (ADD event)
- **Event Timing**: afterSave
- **Operation Flags**: add=True, update=False, delete=False
- **Purpose**: Initialize ACTIVE flag to false when new GL Component is created
- **TR References**: None
- **Business Logic**:
  - Sets ACTIVE=false on add
  - Actual active status determined by save logic based on dates

### 2. glcomponents.obj.save.py
- **Launch Point**: OBJECT (SAVE event)
- **Event Timing**: beforeSave
- **Operation Flags**: add=True, update=True, delete=False
- **Purpose**: Update ACTIVE flag based on TMG_STARTDATE and TMG_ENDDATE
- **TR References**: TR15263, TR18830
- **ALM References**: ALM162
- **Business Logic**:
  - If no dates: ACTIVE=false
  - If only start date: ACTIVE=true if current date >= start date
  - If only end date: ACTIVE=true if current date < end date
  - If both dates: ACTIVE=true if current date is within range
  - TR18830: COA activation/deactivation handled by base Maximo based on ACTIVE flag

## Technical Details

### Date Logic
The save script implements complex date-based logic:
1. **No Dates**: Component is inactive
2. **Start Date Only**: Active if current date is on or after start date
3. **End Date Only**: Active if current date is before end date
4. **Both Dates**: Active if current date falls within the range (inclusive)

### Special Handling
- End date comparison adds 1 day to include the end date itself in the range
- Uses `NOVALIDATION` flag to prevent circular validation issues
- Only processes when record is being added or dates are modified

## Change History

| Date | Developer | Description |
|------|-----------|-------------|
| 2008-11-17 | SP | Created for SC 9.9 AVM Call |
| 2010-01-23 | AK | Updated to fix TR15263 |
| 2010-06-07 | SS | TR18830 - COA activation logic |
| 2010-06-07 | KK | ALM162 - Moved code from changeActive to modify |
| 2025-12-01 | Automation | Converted to Python automation scripts |

## Testing Checklist

### Test Scenarios
- [ ] Add new GL Component - verify ACTIVE=false initially
- [ ] Set start date only - verify ACTIVE changes based on current date
- [ ] Set end date only - verify ACTIVE changes based on current date
- [ ] Set both dates - verify ACTIVE is true only within range
- [ ] Modify start date - verify ACTIVE recalculated
- [ ] Modify end date - verify ACTIVE recalculated
- [ ] Save without date changes - verify no unnecessary updates
- [ ] Verify COA activation/deactivation works correctly

## Deployment

See `SCRIPT_CONFIGURATION.md` for detailed deployment instructions.

## Related Objects
- **GLCOMPONENTS**: Base Maximo GL Components object
- **CHARTOFACCOUNTS**: COA records activated/deactivated based on ACTIVE flag

## Notes
- Original Java method `changeActive()` was moved to `modify()` per ALM162
- TR18830 clarified that COA activation is handled by base Maximo save() method
- Active flag setting is the only required custom logic
