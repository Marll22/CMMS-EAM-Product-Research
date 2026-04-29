# TMG_PLUSRFQ Automation Scripts

## Overview
Automation scripts for TMG_PLUSRFQ object - RFQ (Request for Quote) records in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| plusrfq.obj.add.py | Object (Add/Init) | Initialize RFQ with number and defaults | ✓ |

## Business Rules

### RFQ Initialization (CC5080567-1)
- Generates unique RFQ number
- Sets status to DRAFT on creation
- Records created date and user
- Sets response deadline to 30 days from creation
- Initializes default currency to USD
- Sets active status

## Related Objects
- TMG_PLUSRFQLINE: RFQ line items
- TMG_PLUSRFQVENDOR: RFQ vendors
- TMG_PLUSITEM: Item references

## Testing Checklist
- [ ] Verify RFQ number generated and unique
- [ ] Verify status initialized to DRAFT
- [ ] Verify created date and user recorded
- [ ] Verify response deadline set to 30 days
- [ ] Verify currency defaults to USD
- [ ] Verify active status enabled

## Dependencies
- psdi.util.logging.MXLoggerFactory
- systemTime: Current date/time utilities
- userInfo: User context information

## History
- 2025-12-09: Initial conversion from Java to Python
  - Source: tmg.plus.app.rfq.TMG_PlusRFQ.java
  - Conversion complexity: Medium
