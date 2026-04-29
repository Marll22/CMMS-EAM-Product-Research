# TMG_ReportQueue Object Scripts

## Overview
Custom Maximo Business Object (MBO) for TMG_REPORTQUEUE table. Manages DPA (Data Processing Application) record status transitions with strict validation rules.

## Business Purpose
- Manages status workflow for DPA reporting queue records
- Enforces status transition rules and error message requirements
- Tracks status change dates for audit purposes

## Launch Points

### 1. Custom Action: changeStatus
- **Launch Point**: TMG_REPORTQUEUE Object - Custom Action
- **Event**: Custom Action (callable from applications/workflows)
- **Script**: `reportqueue.obj.custom.py`
- **Description**: Updates DPA record status with validation

## Status Workflow Rules

### Valid Statuses
- **RECEIVED**: Initial status (cannot be set on existing records)
- **PROCESSED**: Success status (no error text allowed)
- **ERROR**: Failed processing (requires error text)
- **RETRY**: Retry requested (requires error text)

### Validation Rules
1. **Null Status**: Not allowed
2. **Duplicate Status**: Cannot set to current status
3. **RECEIVED**: Cannot reset existing record to RECEIVED
4. **PROCESSED**: Must have null/empty error text
5. **ERROR/RETRY**: Must have error text
6. **Invalid Status**: Any other status value rejected

### Status Date Tracking
- `TMG_STATUSDATE` automatically updated on every status change
- Uses server date/time for consistency

## Custom Action Parameters

### changeStatus(newStatus, errorText)
**Parameters**:
- `newStatus` (String, required): Target status value
- `errorText` (String, optional): Error message (required for ERROR/RETRY)

**Returns**: None

**Throws**:
- `DPA.nullSataus`: Null or empty status provided
- `DPA.statusAlreadyExist`: Status already set
- `DPA.nullError`: PROCESSED status with error text
- `DPA.errorReq`: ERROR/RETRY status without error text
- `DPA.recvStatus`: Attempt to reset to RECEIVED
- `DPA.notValidStatus`: Invalid status value

## Usage Example

```python
# From application or workflow
reportQueueMbo.changeStatus("PROCESSED", None)

# With error handling
reportQueueMbo.changeStatus("ERROR", "Invalid data format in field XYZ")

# Retry scenario
reportQueueMbo.changeStatus("RETRY", "External service temporarily unavailable")
```

## Error Messages

| Error Key | Message | Trigger |
|-----------|---------|---------|
| `nullSataus` | Null status is not allowed | Status is null/empty |
| `statusAlreadyExist` | {status} already Exist | Duplicate status |
| `nullError` | PROCESSED status cannot have an error message | PROCESSED with error text |
| `errorReq` | RETRY or ERROR status also requires an error message | ERROR/RETRY without error text |
| `recvStatus` | Existing record cannot be reset to RECEIVED status | Setting to RECEIVED |
| `notValidStatus` | Not a valid status | Unknown status value |

## Change History
- **B-42877**: New MBO class for TMG_REPORTQUEUE mbo
- **2025-01-XX**: Converted to Python automation script

## Related Objects
- **Table**: TMG_REPORTQUEUE
- **Application**: DPA (Data Processing Application)

## Notes
- Custom action can be invoked from applications, workflows, or escalations
- Status transitions are atomic (all-or-nothing)
- Error text field clears automatically when setting PROCESSED status
- Status date uses server time (not client time) for consistency
