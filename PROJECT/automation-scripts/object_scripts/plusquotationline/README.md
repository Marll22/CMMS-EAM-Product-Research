# TMG_PLUSQUOTATIONLINE Automation Scripts

## Overview
Automation scripts for TMG_PLUSQUOTATIONLINE object - Quotation line items in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| plusquotationline.obj.add.py | Object (Add/Init) | Initialize quotation line with defaults | ✓ |

## Business Rules

### Quotation Line Initialization (CC5080568-1)
- Generates line number from parent quotation's sequence
- Copies item reference from RFQ line if available
- Initializes quantity to 1
- Sets unit price to zero (awaiting vendor quote)
- Calculates extended price (quantity * unit price)
- Links line to parent quotation
- Sets initial status to NEW

## Related Objects
- TMG_PLUSQUOTATION: Parent quotation
- TMG_PLUSRFQLINE: RFQ line reference
- TMG_PLUSITEM: Item references

## Testing Checklist
- [ ] Verify line number generated correctly
- [ ] Verify quantity initialized to 1
- [ ] Verify pricing fields set to zero
- [ ] Verify extended price calculated correctly
- [ ] Verify linked to parent quotation
- [ ] Verify status set to NEW

## Dependencies
- psdi.util.logging.MXLoggerFactory
- Parent object: TMG_PLUSQUOTATION

## History
- 2025-12-09: Initial conversion from Java to Python
  - Source: tmg.plus.app.sourcing.TMG_PlusQuotationLine.java
  - Conversion complexity: Medium
