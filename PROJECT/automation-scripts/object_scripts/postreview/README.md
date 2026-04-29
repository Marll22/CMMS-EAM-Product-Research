# TMG_PostReview Conversion

## Overview
Converted from `TMG_PostReview.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### postreview.obj.init.py
- **Launch Point**: TMG_POSTREVIEW_OBJ_INIT (Object - init)
- **Purpose**: Initialize with field-level security based on WO status
- **Complexity**: Simple
- **Business Area**: Work Management

### postreview.obj.candelete.py
- **Launch Point**: TMG_POSTREVIEW_OBJ_CANDELETE (Object - beforeDelete)
- **Purpose**: Prevent deletion when WO is COMP or CLOSE
- **Complexity**: Simple
- **Business Area**: Work Management

## Business Logic
- Makes post-review fields readonly when WO status is COMP or CLOSE
- Prevents deletion of post-reviews for completed/closed work orders
- Maintains audit trail for completed work

## Testing Notes
- Test field editability with NEW/WAPPR status (should be editable)
- Test field readonly with COMP/CLOSE status (should be readonly)
- Test deletion on COMP/CLOSE WO (should fail)
