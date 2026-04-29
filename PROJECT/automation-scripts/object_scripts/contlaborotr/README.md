# TMG_ContLaborOtr Conversion

## Overview
Converted from `TMG_ContLaborOtr.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### contlaborotr.obj.init.py
- **Launch Point**: TMG_CONTLABOROTR_OBJ_INIT (Object - init)
- **Purpose**: Initialize with field-level security based on contract status
- **Complexity**: Medium
- **Business Area**: Contract - Labor Rate Contract

### contlaborotr.obj.add.py
- **Launch Point**: TMG_CONTLABOROTR_OBJ_ADD (Object - afterSave on add)
- **Purpose**: Set contract number/revision from parent contract
- **Complexity**: Simple
- **Business Area**: Contract - Labor Rate Contract

## Business Logic
- Makes OT fields readonly when contract status is not DRAFT/PNDREV/WAPPR
- Propagates contract number and revision from parent
- Skips validation for MXINTADM integration user

## TR/ALM References
- **P2P-LR-D03**: Labor Rate Contract requirements
- **ALM 4131**: ImportLaborRates performance optimization

## Testing Notes
- Test with DRAFT contract (fields should be editable)
- Test with APPR contract (fields should be readonly)
- Test MXINTADM user (should bypass readonly logic)
