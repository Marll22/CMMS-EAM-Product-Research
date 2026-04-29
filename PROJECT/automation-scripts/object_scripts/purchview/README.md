# TMG_PurchView - Purchase Contract Management

## Overview
Python automation scripts for TMG_PURCHVIEW object, converted from Java MBO `tmg.app.contract.purch.TMG_PurchView`.

**Module**: Contract - Purchase Contract  
**Object**: TMG_PURCHVIEW  
**Base Class**: psdi.app.contract.purch.PurchView  
**Complexity**: Simple (partial conversion)  
**Total Scripts**: 1

## Business Purpose
Provides validation for Purchase Contract operations, specifically validating PONUM uniqueness before creating Release POs to prevent duplicate PO numbers.

## Scripts

### 1. purchview.action.checkponumokay.py
- **Launch Point**: ACTION
- **Action Name**: CHECKPONUMOKAY
- **Purpose**: Validate PONUM is unique before creating Release PO
- **CC References**: CC4793768-1
- **Business Logic**:
  - Check if PONUM from dialog exists in PO table
  - Return False if duplicate found
  - Return True if PONUM is unique
  - Prevent duplicate PO creation

## Technical Details

### PO Number Validation
1. Get PONUM from CREATERELINPUT dialog
2. Query PO table for existing PO with same number
3. Return boolean result:
   - True: PONUM is unique, okay to use
   - False: PONUM already exists, cannot use

### Usage
Called from Create Release PO dialog to validate user-entered PO number before creating the Release PO record.

## Unconverted Methods

The following complex methods from TMG_PurchView.java were **not converted** in this phase:

### copyCPRToCurrentPC()
- **Purpose**: Copy Contract Purchase Requisition lines to Purchase Contract
- **Complexity**: Very High
- **Reason**: Complex CPR to PC line copying with ADD/MODIFY/DELETE logic
- **Notes**: May require separate conversion effort

### duplicate()
- **Purpose**: Copy TMG_CONTACTIVITY when duplicating Purchase Contract
- **Complexity**: Medium
- **Reason**: Similar to other contract duplicate methods
- **Notes**: Can be converted in future phase

### calculateReleaseCost()
- **Purpose**: Performance optimization for Release PO cost calculations
- **Complexity**: High
- **Reason**: Complex currency conversion and cost aggregation
- **CC**: CC4855913-1, CC4981649-1, CC4793768-1
- **Notes**: Requires careful testing if converted

## Change History

| Date | Developer | Description |
|------|-----------|-------------|
| 2008-06-10 | AK | Created for Purchase Contract operations |
| 2011-08-03 | AM | CC4855913-1 - calculateReleaseCost added |
| 2012-03-01 | DMS | CC4793768-1 - duplicate PO prevention |
| 2014-10-09 | KK | ALM3281 - PO revision handling |
| 2018-03-19 | SK | PPM35361 - Enhancement updates |
| 2020-09-23 | MF | TMG-104720 - Remove OA fields |
| 2021-09-02 | KK | TMG-208295 - Updates |
| 2025-12-01 | Automation | Partial conversion - checkIfPonumOkay() only |

## Testing Checklist

### Test Scenarios
- [ ] Create Release PO with new PONUM - verify accepted
- [ ] Create Release PO with existing PONUM - verify rejected
- [ ] Create Release PO with empty PONUM - verify handled correctly
- [ ] Multiple users creating POs - verify no race conditions

## Deployment

See `SCRIPT_CONFIGURATION.md` for detailed deployment instructions.

## Related Objects
- **CONTRACT**: Base contract object
- **PO**: Release PO records
- **CREATERELINPUT**: Virtual object for dialog input
- **TMG_CONTACTIVITY**: Contract activity tracking

## Future Work

### Methods for Future Conversion
1. **copyCPRToCurrentPC()**: High priority for full CPR to PC functionality
2. **duplicate()**: Medium priority for contract duplication
3. **calculateReleaseCost()**: Low priority - performance optimization

### Considerations
- copyCPRToCurrentPC() is very complex with line-level ADD/MODIFY/DELETE logic
- May require dedicated conversion session with thorough testing
- Performance implications of calculateReleaseCost() need review

## Notes
- Only validation logic converted in this phase
- Core business logic (CPR copying) remains in Java
- Additional conversion phases may be needed for full functionality
