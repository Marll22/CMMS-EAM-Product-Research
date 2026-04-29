# TMG_PLUSRFQVENDOR Automation Scripts

## Overview
Automation scripts for TMG_PLUSRFQVENDOR object - RFQ vendor records in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| plusrfqvendor.obj.add.py | Object (Add/Init) | Initialize new RFQ vendor with defaults | ✓ |

## Business Rules

### RFQ Vendor Initialization (CC5080565-1)
- Initializes vendor qualification status to NOT_QUALIFIED
- Sets scoring fields (technical, price, delivery) to zero
- Links vendor to parent RFQ
- Enables vendor record for RFQ response

## Related Objects
- TMG_PLUSRFQ: Parent RFQ object
- TMG_PLUSRFQLINE: RFQ line items

## Testing Checklist
- [ ] Verify vendor qualification status set correctly on add
- [ ] Verify all scoring fields initialized to zero
- [ ] Verify vendor linked to parent RFQ
- [ ] Verify active status enabled by default

## Dependencies
- psdi.util.logging.MXLoggerFactory
- Parent object: TMG_PLUSRFQ

## History
- 2025-12-09: Initial conversion from Java to Python
  - Source: tmg.plus.app.rfq.TMG_PlusRFQVendor.java
  - Conversion complexity: Medium
