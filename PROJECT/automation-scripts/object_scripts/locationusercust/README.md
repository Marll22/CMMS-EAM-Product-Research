# TMG_LocationUserCust Object Scripts

## Overview
Custom Maximo Business Object (MBO) for LOCATIONUSERCUST table (extends LocationUserCust). Manages location user assignments with primary engineer designation and validation.

## Business Purpose
- Assigns users/personnel to locations
- Enforces exactly one primary engineer per location
- Prevents deletion of primary engineer when other users exist
- Auto-assigns primary engineer flag to first user

## Launch Points

### 1. ADD Event
- **Launch Point**: LOCATIONUSERCUST Object - ADD
- **Event**: ADD (afterSave)
- **Script**: `locationusercust.obj.add.py`
- **Description**: Initialize primary engineer flag on new records

### 2. SAVE Event
- **Launch Point**: LOCATIONUSERCUST Object - SAVE
- **Event**: SAVE (beforeSave)
- **Script**: `locationusercust.obj.save.py`
- **Description**: Validate primary engineer constraints

## Business Rules

### Primary Engineer Logic
1. **First User**: Automatically marked as primary engineer (`tmg_isprimaryeng = true`)
2. **Additional Users**: Marked as non-primary engineer (`tmg_isprimaryeng = false`)
3. **Exactly One**: Only one user can be primary engineer per location
4. **Cannot Delete**: Primary engineer cannot be deleted if other users exist

### Validation Rules
- **Zero Primary Engineers**: Error - at least one required
- **Multiple Primary Engineers**: Error - only one allowed
- **Delete Primary Engineer**: Error if other users exist
- Validation occurs before save operation

## Error Messages

| Error Key | Message | Trigger |
|-----------|---------|---------|
| `primaryEngcannotbedeleted` | Primary engineer cannot be deleted | Deleting primary engineer with other users present |
| `exactlyOnePrimaryEngAllowed` | Exactly one primary engineer allowed | Zero or multiple primary engineers |

## Field Details

| Field | Type | Purpose | Set by ADD | Validated by SAVE |
|-------|------|---------|------------|-------------------|
| `tmg_isprimaryeng` | Boolean | Primary engineer flag | ✓ | ✓ |

## ADD Event Logic

```python
# Pseudo-code flow
if owner is Location:
    existing_users = location.getLocationUsers()
    
    if existing_users.count == 0:
        # First user - set as primary
        tmg_isprimaryeng = True
    else:
        # Additional user - not primary
        tmg_isprimaryeng = False
```

## SAVE Event Logic

```python
# Pseudo-code flow
primary_count = 0

for each location_user in mboset:
    if not to_be_deleted:
        if is_primary_engineer:
            primary_count += 1
    else:
        if is_primary_engineer and other_users_exist:
            raise Error("Cannot delete primary engineer")

if primary_count != 1:
    raise Error("Exactly one primary engineer required")
```

## Usage Scenarios

### Scenario 1: Add First User to Location
```
User Action: Add new location user
System: Sets tmg_isprimaryeng = True (auto)
Result: Primary engineer assigned
```

### Scenario 2: Add Additional User to Location
```
User Action: Add second location user
System: Sets tmg_isprimaryeng = False (auto)
Result: Non-primary engineer assigned
```

### Scenario 3: Change Primary Engineer
```
User Action: 
  1. Set existing non-primary user to primary (True)
  2. Set current primary user to non-primary (False)
System: Validates exactly one primary
Result: Primary engineer changed
```

### Scenario 4: Attempt to Delete Primary Engineer
```
User Action: Delete primary engineer (other users exist)
System: Validation error on save
Result: Deletion prevented
Error: "Primary engineer cannot be deleted"
```

### Scenario 5: Invalid Multiple Primary Engineers
```
User Action: Set two users to primary engineer
System: Validation error on save
Result: Save prevented
Error: "Exactly one primary engineer allowed"
```

## Relationship to Parent Object

**Parent Object**: Location
**Relationship**: LOCATIONUSERCUST (one-to-many)
**Parent Class**: `psdi.app.location.Location`

The owner (parent) Location provides:
- Existing location users via `LOCATIONUSERCUST` relationship
- Context for primary engineer validation

## Transaction Handling
- ADD event uses `NOACCESSCHECK | NOVALIDATION` flags for initial setup
- SAVE event validates entire MboSet (all location users)
- Count uses flag `16` (DBCOUNTONLY) for efficient counting

## Change History
- **2008-10-09**: Original Java implementation (TMG_LocationUserCust)
- **2025-01-XX**: Converted to Python automation scripts

## Related Objects
- **Table**: LOCATIONUSERCUST
- **Parent Object**: LOCATIONS
- **Base Class**: LocationUserCust

## Notes
- Extends standard Maximo LocationUserCust class
- Primary engineer is business-critical designation
- Validation prevents orphaned locations (no primary engineer)
- Cannot bypass validation (enforced at MBO level)
