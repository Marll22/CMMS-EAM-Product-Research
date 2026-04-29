# TMG_PRCost Conversion

## Overview
Converted from `TMG_PRCost.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### prcost.obj.candelete.py
- **Launch Point**: PRCOST_OBJ_CANDELETE (Object - beforeDelete)
- **Purpose**: Validate PR cost deletion for change PRs with receipts/invoices
- **Complexity**: Complex
- **Business Area**: PR/Financial

## Business Logic
- Special handling for new 100% cost records (allows deletion)
- For CHANGE type PRs with PO numbers:
  - Checks for service or material receipts
  - Checks for non-cancelled invoices
  - Prevents deletion if receipts or invoices exist

## Technical Details
- Complex SQL queries for PO line lookup
- Service vs material receipt differentiation
- Multiple MboSet closures for proper cleanup

## Testing Notes
- Test new 100% cost deletion (should succeed)
- Test CHANGE PR with receipts (should fail)
- Test CHANGE PR with invoices (should fail)
- Test non-CHANGE PR deletion (should succeed)
