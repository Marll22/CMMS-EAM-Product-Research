# TMG_TslineExtra Conversion

## Overview
Converted from `TMG_TslineExtra.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### tslineextra.obj.add.py
- **Launch Point**: TMG_TSLINEEXTRA_OBJ_ADD (Object - afterSave on add)
- **Purpose**: Add new extra line with auto-generated line number
- **Complexity**: Medium
- **Business Area**: CLR/Timesheet/Financial

### tslineextra.obj.candelete.py
- **Launch Point**: TMG_TSLINEEXTRA_OBJ_CANDELETE (Object - beforeDelete)
- **Purpose**: Validate deletion based on TS status
- **Complexity**: Simple
- **Business Area**: CLR/Timesheet/Financial

## Business Logic
- Generates sequential line numbers for extra lines
- Sets defaults from parent timesheet
- Only allows add/delete when TS status is NEW or EDIT
- Makes PO number readonly when extra lines exist

## TR/ALM References
- **TR19335**: TMG_PONUM field protection logic
- **ALM 4257**: CLR timesheet total calculation
- **PPM 33419**: Remove MWO requirement from non-generation sites

## Testing Notes
- Test adding extra line to NEW/EDIT TS (should succeed)
- Test adding to APPR/PNDAPPR TS (should fail)
- Test deletion from NEW/EDIT TS (should succeed)
- Verify line numbers are sequential
