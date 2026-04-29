# TMG_ServRecTrans Object Scripts

## Overview
Custom Maximo Business Object (MBO) for SERVRECTRANS table (extends ServRecTrans). Manages service receipt transactions with automatic PO date updates and cost line number handling.

## Business Purpose
- Track service receipt transactions (receipts and returns)
- Auto-update PO last activity date and expected close date
- Maintain cost line number linkage between returns and original receipts
- Support CLR (Central Labor Reporting) invoice processing
- Calculate expected PO close dates based on activity

## Launch Points

### 1. SAVE Event
- **Launch Point**: SERVRECTRANS Object - SAVE
- **Event**: SAVE (beforeSave)
- **Script**: `servrectrans.obj.save.py`
- **Description**: Update PO dates and handle cost line tracking

## Business Rules

### RETURN Issue Type Handling
When `ISSUETYPE = "RETURN"`:
1. Finds parent RECEIPT transaction using `RECEIPTREF`
2. Copies `TMG_COSTLINENUM` from parent to return
3. Maintains cost line linkage for financial tracking
4. Handles translated issue type for query

### PO Date Management
For `ISSUETYPE = "RECEIPT"` or `"RETURN"`:

#### Last Activity Date (`tmg_lastactivitydate`)
- Sets to current server date if null
- Updates to current date if existing date is in the past
- Uses server date for consistency across time zones

#### Expected Close Date (`tmg_expclosedate`)
- Calculated as Last Activity Date + 120 days
- Only updates if current expected close date < (Last Activity + 120)
- Provides rolling window for PO closure based on activity

### Date Calculation Logic
```
If Last Activity Date is null:
    Last Activity Date = Current Server Date

If Last Activity Date < Current Date:
    Last Activity Date = Current Server Date

Last Activity Date + 120 Days = Calculated Close Date

If Expected Close Date < Calculated Close Date:
    Expected Close Date = Calculated Close Date
```

## Field Details

| Field | Type | Purpose | Updated by Script |
|-------|------|---------|-------------------|
| `ISSUETYPE` | String | RECEIPT or RETURN | - |
| `RECEIPTREF` | Long | Link to parent receipt | - |
| `TMG_COSTLINENUM` | String | Cost line number | ✓ (RETURN only) |
| PO Fields: | | | |
| `tmg_lastactivitydate` | Date | Last PO activity | ✓ |
| `tmg_expclosedate` | Date | Expected PO close | ✓ |

## Related Objects

**Parent Objects**:
- **PO**: Purchase Order (via `getPO()`)
- **WORKORDER**: Work Order (via `REFWO`)
- **INVOICE**: Invoice (via owner relationship)

**Related Transactions**:
- **Parent Receipt**: Original receipt for returns (via `RECEIPTREF`)

## Custom Methods (from Java)

### appValidate() - Bypass for Cancellations
```python
# Bypasses validation for invoice cancellation transactions
# Identified by non-null TMG_SERVRECTRANSREF field
```

### createChildMatServLines() - Cost Line Handling
- Handles PO cost line splits
- Assigns cost line numbers to child transactions
- Supports both material and service transactions

## Issue Type Translation

Uses Maximo's translation system to convert between internal/external issue type values:
- External: "RECEIPT" (user-facing)
- Internal: Database value (system)
- Translation ensures query compatibility

## Date Handling

### Server Date Usage
All date operations use `MXServer.getMXServer().getDate()` for:
- Consistent time zone handling
- Server-side time stamping
- Audit trail accuracy

### Calendar Operations
Uses `java.util.Calendar` for:
- Date arithmetic (adding 120 days)
- Date comparison operations
- Component extraction (year, month, day)

## Transaction Flow

### RECEIPT Transaction
```
1. User creates receipt transaction
2. Script executes on save
3. PO last activity date updated to current date
4. Expected close date calculated (activity + 120 days)
5. PO dates updated automatically
```

### RETURN Transaction
```
1. User creates return transaction
2. Script finds parent receipt via RECEIPTREF
3. Cost line number copied from parent
4. PO last activity date updated
5. Expected close date recalculated
6. All changes saved
```

## Performance Considerations

### Relationship Handling
- Creates temporary MboSet with specific where clause
- Closes MboSet after use to free resources
- Uses `$` prefix for temporary relationships

### Flag Usage
- `NOACCESSCHECK`: Bypass security for system updates
- `NOVALIDATION`: Skip field validation (internal update)
- `NOACTION`: Prevent cascade actions

## Error Handling

### Validation Bypass (ALM 2710)
Transactions with `TMG_SERVRECTRANSREF` (cancellations) bypass standard validation to prevent refetch errors during CLR invoice processing.

### Null Safety
- Checks for null MboSets before processing
- Verifies parent PO exists before date updates
- Handles null last activity dates gracefully

## Change History
- **20090713 (AK)**: Initial creation (TR008244)
- **20100616 (AK)**: TR0018692 - Added workorder cost logic
- **20100814 (SC)**: CC4459110-12 - LRC invoice cost updates
- **20110511 (AK)**: TR21763 - Validation bypass for cancellations
- **20120509 (DMS)**: CC5044982-12 - Workorder update fix
- **20120512 (SS)**: Removed WO update to avoid refetch error
- **20140624 (BC)**: ALM 2695 - Cost values method update
- **20140630 (BC)**: ALM 2710 - Save method update
- **20140716 (SC)**: ALM 2710 - Save method correction
- **20170315 (KK)**: PPM 33233/33234 - PO date updates
- **20170717 (KK)**: PPM 33877 - Invoice status change handling
- **2025-01-XX**: Converted to Python automation script

## Usage Examples

### Example 1: Receipt Transaction
```
Issue Type: RECEIPT
PO: 12345
Service Line: 1
Result:
- PO last activity date = Today
- PO expected close = Today + 120 days
```

### Example 2: Return Transaction
```
Issue Type: RETURN
Receipt Ref: 67890
Parent Receipt Cost Line: 5
Result:
- Cost line 5 copied to return
- PO dates updated per receipt logic
```

## Integration Points

### CLR (Central Labor Reporting)
- Supports CLR invoice processing
- Handles service cost calculations
- Links to workorder actuals

### Invoice Processing
- Owner can be INVOICE object
- Supports LRC (Labor Rate Cost) invoices
- Links via `ownersysid = "CLR"`

### PO Lifecycle
- Extends expected close date based on activity
- Prevents premature PO closure
- 120-day rolling window from last receipt

## Notes
- Script runs before save (validation/calculation phase)
- All PO updates use NOACCESSCHECK for system-level changes
- Date arithmetic uses deprecated Date constructor (legacy compatibility)
- Cost line tracking critical for multi-line PO receipts
- Expected close date provides soft deadline for PO closure
