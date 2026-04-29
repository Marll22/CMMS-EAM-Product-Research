# TMG_InvoiceCost Conversion

## Overview
Converted from `TMG_InvoiceCost.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### invoicecost.obj.appvalidate.py
- **Launch Point**: INVOICECOST_OBJ_APPVALIDATE (Object - beforeSave)
- **Purpose**: Override GL Account validation for Oracle invoices (non-LABOR types)
- **Complexity**: Simple
- **Business Area**: Invoice/Financial

## Business Logic
- Suppresses GL Account validation errors for non-LABOR invoices
- LABOR (LRC) invoices still require valid GL accounts
- Supports Oracle invoice import process

## Technical Details
- Catches MXApplicationException for GL Account errors
- Checks invoice type before suppressing errors
- Proper exception handling and logging

## CC/TR References
- **CC4748128-1**: ES - Maximo - Purchasing - Remove AVM/GL ACCT
- Supports Oracle invoice import without GL validation

## Testing Notes
- Test Oracle invoice with invalid GL (should succeed for non-LABOR)
- Test LRC invoice with invalid GL (should fail)
- Verify logging captures suppressed errors
