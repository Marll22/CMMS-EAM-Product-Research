# TMG_PreReview Conversion

## Overview
Converted from `TMG_PreReview.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### prereview.obj.init.py
- **Launch Point**: TMG_PREREVIEW_OBJ_INIT (Object - init)
- **Purpose**: Initialize with field-level security based on WO status
- **Complexity**: Simple
- **Business Area**: Work Management

### prereview.obj.candelete.py
- **Launch Point**: TMG_PREREVIEW_OBJ_CANDELETE (Object - beforeDelete)
- **Purpose**: Prevent deletion when WO is COMP or CLOSE
- **Complexity**: Simple
- **Business Area**: Work Management

## Business Logic
- Makes pre-review fields readonly when WO status is COMP or CLOSE
- Prevents deletion of pre-reviews for completed/closed work orders
- Maintains audit trail for completed work

## Testing Notes
- Test field editability with NEW/WAPPR status (should be editable)
- Test field readonly with COMP/CLOSE status (should be readonly)
- Test deletion on COMP/CLOSE WO (should fail)
