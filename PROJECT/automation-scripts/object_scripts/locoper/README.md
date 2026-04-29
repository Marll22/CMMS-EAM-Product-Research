# TMG_LocOper Conversion

## Overview
Converted from `TMG_LocOper.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### locoper.obj.save.py
- **Launch Point**: LOCOPER_OBJ_SAVE (Object - beforeSave)
- **Purpose**: Validate asset safety requirements match location
- **Complexity**: Medium
- **Business Area**: Location/Asset Management

## Business Logic
- Compares safety requirements between location and operating assets:
  - TMG_ASME (ASME code)
  - TMG_EQ (Equipment qualification)
  - PLUSQUAL (Quality classification)
  - TMG_SEISMICCLASS (Seismic class)
- Only checks assets with OPERATING status
- Throws exception if mismatch found

## TR References
- **TR20296**: Check asset safety requirements

## Error Messages
- **issl.moas**: Asset {0} does not meet location safety requirements

## Testing Notes
- Test with matching safety requirements (should succeed)
- Test with mismatched requirements on operating asset (should fail)
- Test with mismatched requirements on non-operating asset (should succeed)
