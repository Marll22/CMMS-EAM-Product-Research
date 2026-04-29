# TMG_MasterView - Master Contract Management

## Overview
Python automation scripts for TMG_MASTERVIEW object, converted from Java MBO `tmg.app.contract.master.TMG_MasterView`.

**Module**: Contract - Master Contract  
**Object**: TMG_MASTERVIEW  
**Base Class**: psdi.app.contract.master.MasterView  
**Complexity**: Medium  
**Total Scripts**: 2

## Business Purpose
Manages Master Contracts with automatic POREQUIRED flag initialization and comprehensive field protection for approved contracts. Ensures contract data integrity through status-based readonly controls.

## Scripts

### 1. masterview.obj.add.py
- **Launch Point**: OBJECT (ADD event)
- **Event Timing**: afterSave
- **Operation Flags**: add=True, update=False, delete=False
- **Purpose**: Set POREQUIRED flag to true for new Master Contracts
- **TR References**: TR003544
- **Business Logic**: Ensures all Master Contracts can generate Release POs

### 2. masterview.obj.init.py
- **Launch Point**: OBJECT (INIT event)
- **Event Timing**: initializeValue
- **Purpose**: Set fields readonly when contract status is APPR
- **TR References**: TR004589
- **PPM References**: PPM32476, PPM32480, PPM35361
- **Business Logic**:
  - In APPR status: Set 200+ fields to readonly
  - Includes all standard contract fields
  - Includes all custom TMG_ fields
  - Includes all checklist fields (CB, COM, DATE, Q variants)

## Technical Details

### Readonly Fields (APPR Status)
The init script protects an extensive list of fields:

**Standard Fields**: CONTRACTNUM, DESCRIPTION, VENDOR, STARTDATE, ENDDATE, TOTALCOST, etc.

**Custom Fields**: TMG_ACCESS, TMG_CONANCIL, TMG_PAYTO, TMG_RISK, TMG_TOTALAMOUNT, etc.

**Checklist Fields** (32 items each):
- Checkboxes: TMG_CHKLSTCB1 through TMG_CHKLSTCB32
- Comments: TMG_CHKLSTCOM1 through TMG_CHKLSTCOM32
- Dates: TMG_CHKLSTDATE1 through TMG_CHKLSTDATE32
- Questions: TMG_CHKLSTQ1 through TMG_CHKLSTQ32

### Special Handling
- Uses setFieldFlag with array of field names for efficiency
- Protects contract integrity after approval
- Prevents unauthorized modifications to approved contracts

## Change History

| Date | Developer | Description |
|------|-----------|-------------|
| 2008-02-05 | SPARAB | Created - Set POREQUIRED=1 for new contracts (TR003544) |
| 2009-04-22 | AK | TR004589 - Field protection logic |
| 2016-09-14 | KK | PPM32476 - Updates |
| 2016-10-17 | VJB | PPM32480 - Additional fixes |
| 2018-03-19 | SK | PPM35361 - Enhancement updates |
| 2025-12-01 | Automation | Converted to Python automation scripts |

## Testing Checklist

### Test Scenarios
- [ ] Add new Master Contract - verify POREQUIRED=true
- [ ] APPR status - verify all fields are readonly
- [ ] APPR status - attempt to modify standard fields
- [ ] APPR status - attempt to modify TMG_ custom fields
- [ ] APPR status - attempt to modify checklist fields
- [ ] Non-APPR status - verify fields are editable
- [ ] Duplicate Master Contract - verify child objects copied

## Deployment

See `SCRIPT_CONFIGURATION.md` for detailed deployment instructions.

## Related Objects
- **CONTRACT**: Base contract object
- **TMG_CONTACTIVITY**: Contract activity tracking (copied on duplicate)

## Notes
- Status handler logic remains in Java (TMG_MasterViewStatusHandler)
- Duplicate() method copies TMG_CONTACTIVITY child objects
- Extensive field list may need periodic review for new custom fields
