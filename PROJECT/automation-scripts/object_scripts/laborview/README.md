# TMG_LaborView - Labor Rate Contract Management

## Overview
Python automation scripts for TMG_LABORVIEW object, converted from Java MBO `tmg.app.contract.labor.TMG_LaborView`.

**Module**: Contract - Labor Rate Contract  
**Object**: TMG_LABORVIEW  
**Base Class**: psdi.app.contract.labor.LaborView  
**Complexity**: Complex  
**Total Scripts**: 3

## Business Purpose
Manages Labor Rate Contracts and handles creation of Release Purchase Orders from approved Labor Rate Contracts. Provides status-based editability control and comprehensive PO creation workflow.

## Scripts

### 1. laborview.obj.add.py
- **Launch Point**: OBJECT (ADD event)
- **Event Timing**: afterSave
- **Operation Flags**: add=True, update=False, delete=False
- **Purpose**: Set POREQUIRED flag to true for new contracts
- **Business Logic**: Ensures all Labor Rate Contracts can generate Release POs

### 2. laborview.obj.init.py
- **Launch Point**: OBJECT (INIT event)
- **Event Timing**: initializeValue
- **Purpose**: Control field editability based on contract status
- **TR References**: TR5331
- **ISS References**: ISS1306
- **PPM References**: PPM32027, PPM32480
- **Business Logic**:
  - In APPR status: Make HASLD field editable
  - In CLOSE status: Allow LABORCRAFTRATE editing

### 3. laborview.action.createrelease.py
- **Launch Point**: ACTION
- **Action Name**: CREATERELEASE
- **Purpose**: Create Release PO from Labor Rate Contract
- **TR References**: TR4859
- **CC References**: CC4754274-2
- **PPM References**: PPM32027, PPM32480, PPM35361
- **Business Logic**:
  - Validate PONUM and VENDOR from dialog input
  - Create Release PO header with type "REL"
  - Copy contract information to PO
  - Set contract reference fields
  - Calculate release sequence number
  - Copy invoice approver to PO

## Technical Details

### Release PO Creation Flow
1. Validate required inputs (PONUM, VENDOR)
2. Create new PO record with autokey disabled
3. Post bulletin board message during creation
4. Copy values from CREATERELINPUT dialog
5. Determine ORGID from SITEID via SiteService
6. Copy contract header fields to PO
7. Set PO type to "REL" (Release)
8. Set contract reference fields
9. Copy CONTRACTAUTH approver to PO1
10. Return created PO to caller

### Special Handling
- Uses bulletin board to prevent concurrent PO creation
- Disables auto-key generation for PO number
- Handles missing description by using contract description
- Validates vendor before PO creation

## Change History

| Date | Developer | Description |
|------|-----------|-------------|
| 2008-06-05 | SV | Created for Release PO functionality |
| 2008-11-17 | SB | ISS1306 - Make LaborView editable in APPR status |
| 2009-03-31 | SV | TR4859 - Added duplicate() method |
| 2009-04-20 | KK | TR5331 - Make Contract readonly in REVISED/CLOSED |
| 2012-06-08 | RKG | CC4754274-2 - Fix filtered lines in revision |
| 2016-09-15 | KK | PPM32027 - Status handling updates |
| 2016-10-17 | VJB | PPM32480 - Additional fixes |
| 2018-03-19 | SK | PPM35361 - Enhancement updates |
| 2021-09-02 | KK | TMG-208295 - Updates |
| 2025-12-01 | Automation | Converted to Python automation scripts |

## Testing Checklist

### Test Scenarios
- [ ] Add new Labor Rate Contract - verify POREQUIRED=true
- [ ] APPR status - verify HASLD field is editable
- [ ] CLOSE status - verify LABORCRAFTRATE can be edited
- [ ] Create Release PO - validate PONUM validation
- [ ] Create Release PO - validate VENDOR validation
- [ ] Create Release PO - verify contract values copied correctly
- [ ] Create Release PO - verify ORGID determined from SITEID
- [ ] Create Release PO - verify invoice approver copied to PO1
- [ ] Create Release PO - verify contract reference fields set
- [ ] Create Release PO - verify CONTRELEASESEQ calculated

## Deployment

See `SCRIPT_CONFIGURATION.md` for detailed deployment instructions.

## Related Objects
- **CONTRACT**: Base contract object
- **PO**: Release PO created from contract
- **CREATERELINPUT**: Virtual object for dialog input
- **CONTRACTAUTH**: Contract authorization/approver
- **TMG_CONTLABORADDR**: Labor contract addresses
- **TMG_CONTLABOROTR**: Labor contract overtime rates
- **TMG_CONTACTIVITY**: Contract activity tracking

## Notes
- Status handler logic remains in Java (TMG_LaborViewStatusHandler)
- Duplicate() method copies child objects when contract is duplicated
- Uses dynamic relationships for child object copying (CC4754274-2 fix)
