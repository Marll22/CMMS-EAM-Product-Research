# TMG_PRService - Purchase Requisition Service Module

## Overview
This module extends the Purchase Requisition (PR) service in IBM Maximo to add custom business logic for RFQ (Request for Quotation) processing. The primary function is to ensure that RFQs only retrieve PR lines from the same site, maintaining site isolation in multi-site environments.

## Business Requirements
- Restrict RFQ visibility to PR lines within the same site
- Maintain site-based security and data isolation
- Support multi-site purchasing workflows
- Prevent cross-site purchase requisition access via RFQ

## Module Components

### 1. prservice.obj.save.py
**Purpose**: Apply siteid filter when retrieving PR lines for RFQ

**Launch Point Configuration**:
- **Type**: Object Launch Point
- **Object**: TMG_PR
- **Event**: beforeSave
- **Conditions**: add: False, update: True

**Business Logic**:
- Retrieves siteid from the parent PR record
- Applies siteid filter to PRLINE MboSet
- Uses SqlFormat to build proper where clause
- Ensures RFQ only sees PR lines from same site

**Error Handling**:
- Logs warnings if PR has no siteid
- Continues save operation even if filter fails (non-blocking)

## Database Schema

### Affected Tables
| Table | Fields Used | Purpose |
|-------|-------------|---------|
| PR | `siteid` | Source site for filter |
| PRLINE | `siteid` | Filter criteria for RFQ eligibility |

## Conversion Notes

### Original Java Implementation
- **Class**: `tmg.app.pr.TMG_PRService` (extends PRService)
- **Method**: `getPRLinesForRFQ(MboSetRemote prOwner)`
- **Pattern**: Service method override

### Key Differences from Java
1. **Service Override Challenge**:
   - Java: Extends PRService class, overrides getPRLinesForRFQ()
   - Python: Cannot directly override service methods
   - Solution: Implement filter logic in object launch point

2. **Implementation Approach**:
   - Original: Service method called during RFQ creation
   - Converted: Applied as beforeSave event on PR object
   - May need adjustment based on actual RFQ workflow

3. **SQL Filter Construction**:
   - Java: `SqlFormat.setObject("PRLINE", "SITEID", prOwner.getString("SITEID"))`
   - Python: Same approach using `SqlFormat` from `psdi.mbo`

### Important Implementation Note
This conversion represents the business logic from the Java service method, but the exact trigger point may differ:

- **Original Trigger**: Called explicitly during RFQ creation workflow
- **Current Trigger**: beforeSave event on PR object
- **Consideration**: May need to be implemented as:
  - Custom ACTION launch point
  - Custom integration component
  - Different object/event combination

The siteid filter logic is correct, but the launch point may need adjustment based on when Maximo actually invokes the getPRLinesForRFQ() service method.

## Testing Checklist
- [ ] Create PR in Site A with multiple PR lines
- [ ] Create PR in Site B with multiple PR lines
- [ ] Create RFQ from Site A PR
- [ ] Verify only Site A PR lines appear in RFQ
- [ ] Verify Site B PR lines are excluded
- [ ] Test with PR having no siteid (should log warning)
- [ ] Test RFQ creation workflow end-to-end
- [ ] Verify filter doesn't block normal PR save operations

## Dependencies
- **Maximo Objects**: PR, PRLINE, RFQ
- **Python Modules**: 
  - `psdi.util.logging.MXLoggerFactory`
  - `psdi.mbo.SqlFormat`

## Related Modules
- **RFQ Module**: Consumes filtered PR lines
- **Purchasing Workflow**: Multi-site purchase requisition processing

## Configuration

### Site Isolation Rules
- Each site should only see PR lines from their own site in RFQs
- Cross-site purchasing requires separate RFQs
- Siteid must be populated on PR records for filter to work

## Related Documentation
- [Launch Point Reference Patterns](../../../Knowledge-base/LAUNCH_POINT_REFERENCE_PATTERNS.md)
- [Object Event Timing Guide](../../../Knowledge-base/OBJECT_EVENT_TIMING_GUIDE.md)
- [Maximo Script Patterns Reference](../../../Knowledge-base/maximo_script_patterns_reference.md)

## Known Issues / Limitations
1. **Service Method Override**: This conversion assumes the siteid filter can be applied via object launch point. The original Java implementation was a service method override, which may be called in a different context than the beforeSave event.

2. **Timing**: If Maximo calls getPRLinesForRFQ() outside the PR save cycle, this launch point may not be triggered at the right time.

3. **Alternative Approaches**: Consider:
   - Custom ACTION launch point on RFQ creation
   - Custom integration class
   - Different object/event combination based on actual workflow

## Maintenance History
| Date | Change | Author |
|------|--------|--------|
| 2025-12-04 | Initial conversion from Java Service | Automation |
| 2025-12-04 | Documented implementation limitations | Automation |

## Support
For issues or questions, refer to:
- Java source: `TMGMaximo/businessobjects/tmg/app/pr/TMG_PRService.java`
- Maximo RFQ workflow documentation
- PRService class documentation (psdi.app.pr.PRService)

## Future Enhancement Recommendations
1. Verify actual trigger point for getPRLinesForRFQ() in Maximo workflow
2. Consider custom class implementation if object launch point timing is incorrect
3. Add integration testing with RFQ creation process
4. Document exact workflow steps where this filter should apply
