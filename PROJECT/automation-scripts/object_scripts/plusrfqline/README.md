# TMG_PLUSRFQLINE Automation Scripts

## Overview
Automation scripts for TMG_PLUSRFQLINE object - RFQ line items in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| plusrfqline.obj.add.py | Object (Add/Init) | Initialize RFQ line with sequence and defaults | ✓ |

## Business Rules

### RFQ Line Initialization (CC5080566-1)
- Generates line number from sequence
- Copies required delivery date from parent RFQ
- Sets default quantity to 1
- Links item reference if provided
- Initializes line status to NEW

## Related Objects
- TMG_PLUSRFQ: Parent RFQ object
- TMG_PLUSRFQVENDOR: RFQ vendor records
- TMG_PLUSITEM: Item references

## Testing Checklist
- [ ] Verify line number generated correctly
- [ ] Verify delivery date copied from parent RFQ
- [ ] Verify default quantity set to 1
- [ ] Verify line status set to NEW
- [ ] Verify item reference linked correctly

## Dependencies
- psdi.util.logging.MXLoggerFactory
- Parent object: TMG_PLUSRFQ

## History
- 2025-12-09: Initial conversion from Java to Python
  - Source: tmg.plus.app.rfq.TMG_PlusRFQLine.java
  - Conversion complexity: Medium
