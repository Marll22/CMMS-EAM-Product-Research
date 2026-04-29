# TMG_InvoicePayment - Invoice Payment Management

## Overview
Python automation scripts for TMG_INVOICEPAYMENT object, converted from Java MBO `tmg.app.invoice.TMG_InvoicePayment`.

**Module**: Invoice Payment  
**Object**: TMG_INVOICEPAYMENT  
**Base Class**: psdi.mbo.Mbo  
**Complexity**: Simple (custom logic removed)  
**Total Scripts**: 1 (placeholder)

## Business Purpose
Manages Invoice Payment records. The original implementation contained custom logic for discount calculations and Oracle MEA integration, but this was removed as part of the Enterprise Foundations (EF) upgrade (PPM41344, PPM41422).

## Scripts

### 1. invoicepayment.obj.save.py
- **Launch Point**: OBJECT (SAVE event)
- **Event Timing**: afterSave
- **Operation Flags**: add=True, update=True, delete=False
- **Purpose**: Placeholder for future custom save logic
- **PPM References**: PPM41344, PPM41422
- **Active**: False (disabled by default)
- **Business Logic**: None currently - custom logic removed in EF upgrade

## Technical Details

### Enterprise Foundations Changes
As part of the EF upgrade, the following custom logic was **removed**:

**Removed Features** (per PPM41344, PPM41422):
- Custom discount taken calculations (TR17022)
- Oracle MEA integration for invoice payments (PPM41422)
- Automatic invoice line creation for discounts (TR17086)
- MboSet memory leak fixes (TR17022)

**Current State**:
- Base Maximo save() handles all standard processing
- No custom logic required
- Script can be deactivated or removed

### Why Keep This Script?
1. **Documentation**: Records what was removed and why
2. **Future Extensibility**: Placeholder if custom logic needed later
3. **Conversion Completeness**: Maintains 1:1 mapping with Java MBO

## Change History

| Date | Developer | Description |
|------|-----------|-------------|
| 2008-08-15 | GRH | Created - Discount taken invoice lines |
| 2010-03-21 | SS | TR17022 - Close MboSet to avoid memory leak |
| 2010-03-26 | SS | TR17086 - Corrected add on invoiceline mboset |
| 2020-05-04 | X2CJCOUR | PPM41344 - Remove custom logic for EF upgrade |
| 2020-05-15 | X2CJCOUR | PPM41422 - Remove Oracle MEA installation |
| 2025-12-01 | Automation | Converted to Python placeholder script |

## Testing Checklist

### Test Scenarios
- [ ] Create Invoice Payment - verify base Maximo save works
- [ ] Update Invoice Payment - verify no errors
- [ ] Verify discount calculations work (if still needed)
- [ ] Verify Oracle integration removed (if applicable)

## Deployment

### Option 1: Keep Script Disabled (Recommended)
- Script is set to `active: False` by default
- Can be activated if custom logic needed in future

### Option 2: Remove Script
- Script can be safely removed since no custom logic
- Base Maximo handles all Invoice Payment operations

See `SCRIPT_CONFIGURATION.md` for detailed deployment instructions.

## Related Objects
- **INVOICE**: Parent invoice record
- **INVOICELINE**: Invoice line items

## Notes
- This script is a placeholder only
- All custom logic was removed in EF upgrade
- Base Maximo functionality is sufficient
- Can be reactivated if custom requirements emerge
