# TMG_Owner Object Scripts

## Overview
Custom Maximo Business Object (MBO) for TMG_OWNER table. Provides bulk owner and engineer assignment/removal operations across related records.

## Business Purpose
- Manages owner assignments across multiple related records
- Manages engineer assignments across multiple related records
- Provides bulk apply/remove operations for efficiency
- Maintains assignment flags for tracking purposes

## Launch Points

### 1. Custom Action: APPLYALL
- **Launch Point**: TMG_OWNER Object - Custom Action
- **Event**: Custom Action (callable from applications)
- **Script**: `owner.obj.custom.applyall.py`
- **Description**: Applies owner to all related records

### 2. Custom Action: REMOVEALL
- **Launch Point**: TMG_OWNER Object - Custom Action
- **Event**: Custom Action (callable from applications)
- **Script**: `owner.obj.custom.removeall.py`
- **Description**: Removes owner from all related records

### 3. Custom Action: EAPPLYALL
- **Launch Point**: TMG_OWNER Object - Custom Action
- **Event**: Custom Action (callable from applications)
- **Script**: `owner.obj.custom.eapplyall.py`
- **Description**: Applies engineer to all related records

### 4. Custom Action: EREMOVEALL
- **Launch Point**: TMG_OWNER Object - Custom Action
- **Event**: Custom Action (callable from applications)
- **Script**: `owner.obj.custom.eremoveall.py`
- **Description**: Removes engineer from all related records

## Custom Actions

### APPLYALL
**Purpose**: Bulk apply owner value to all related TMG_OWNER records

**Logic**:
1. Gets TMG_OWNER relationship set from current record
2. Iterates through all related records
3. Sets `TMG_OWNER` field to current record's owner value
4. Sets `TMG_APPLYOWNER` flag to true
5. Saves all changes

**Usage**: Invoked from application button/menu to propagate owner assignments

### REMOVEALL
**Purpose**: Bulk remove owner value from all related TMG_OWNER records

**Logic**:
1. Gets TMG_OWNER relationship set from current record
2. Iterates through all related records
3. Clears `TMG_OWNER` field (sets to null)
4. Sets `TMG_APPLYOWNER` flag to false
5. Saves all changes

**Usage**: Invoked from application button/menu to clear owner assignments

### EAPPLYALL
**Purpose**: Bulk apply engineer value to all related TMG_OWNER records

**Logic**:
1. Gets TMG_OWNER relationship set from current record
2. Iterates through all related records
3. Sets `TMG_ENGINEER` field to current record's engineer value
4. Sets `TMG_ENGTOALL` flag to true
5. Saves all changes

**Usage**: Invoked from application button/menu to propagate engineer assignments

### EREMOVEALL
**Purpose**: Bulk remove engineer value from all related TMG_OWNER records

**Logic**:
1. Gets TMG_OWNER relationship set from current record
2. Iterates through all related records
3. Clears `TMG_ENGINEER` field (sets to null)
4. Sets `TMG_ENGTOALL` flag to false
5. Saves all changes

**Usage**: Invoked from application button/menu to clear engineer assignments

## Field Flags

| Field | Purpose | Set by APPLYALL | Set by REMOVEALL | Set by EAPPLYALL | Set by EREMOVEALL |
|-------|---------|----------------|------------------|------------------|-------------------|
| `TMG_OWNER` | Owner person ID | ✓ | null | - | - |
| `TMG_APPLYOWNER` | Owner applied flag | true | false | - | - |
| `TMG_ENGINEER` | Engineer person ID | - | - | ✓ | null |
| `TMG_ENGTOALL` | Engineer applied flag | - | - | true | false |

## Usage Examples

```python
# Apply owner to all related records
ownerMbo.APPLYALL()

# Remove owner from all related records
ownerMbo.REMOVEALL()

# Apply engineer to all related records
ownerMbo.EAPPLYALL()

# Remove engineer from all related records
ownerMbo.EREMOVEALL()
```

## Transaction Handling
- All operations use flag `2` (NOACCESSCHECK) for internal field updates
- Each action saves the entire related MboSet
- All changes committed as single transaction

## Performance Considerations
- Operations iterate through all related records
- Use with caution on large relationship sets
- Consider batch size limits for very large datasets

## Change History
- **2008-10-29**: Original Java implementation (VN)
- **2025-01-XX**: Converted to Python automation scripts

## Related Objects
- **Table**: TMG_OWNER
- **Relationships**: TMG_OWNER (self-referencing relationship)

## Notes
- Custom actions invoked from application UI (buttons/menu)
- All four actions operate on TMG_OWNER relationship set
- Flags provide audit trail of bulk operations
- Actions are transactional (all-or-nothing)
