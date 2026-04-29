# TMG_POCost Conversion

## Overview
Converted from `TMG_POCost.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### pocost.obj.candelete.py
- **Launch Point**: POCOST_OBJ_CANDELETE (Object - beforeDelete)
- **Purpose**: Validate PO cost deletion - prevents deletion if non-cancelled invoices exist
- **Complexity**: Medium
- **Business Area**: PO/Financial

## Business Logic
- Checks for invoice lines referencing this PO cost
- Prevents deletion if any non-cancelled invoices are found
- Ensures data integrity in purchase order cost tracking

## Technical Details
- Uses SQL Format for efficient invoice lookup
- Properly closes MboSets to prevent memory leaks
- Handles cancellation status translation

## Testing Notes
- Test deletion with no invoices (should succeed)
- Test deletion with cancelled invoices (should succeed)
- Test deletion with active invoices (should fail)
