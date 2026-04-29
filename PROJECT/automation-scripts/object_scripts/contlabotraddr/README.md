# TMG_ContLabOtrAddr Conversion

## Overview
Converted from `TMG_ContLabOtrAddr.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### contlabotraddr.obj.add.py
- **Launch Point**: TMG_CONTLABOTRADDR_OBJ_ADD (Object - afterSave on add)
- **Purpose**: Set contract number/revision from parent contract
- **Complexity**: Simple
- **Business Area**: Contract - Labor Rate Contract

## Business Logic
- Propagates contract number and revision from parent CONTRACT
- Makes contract fields readonly after propagation

## TR References
- **TR4859**: Contract propagation for duplicate functionality
- **TR10915**: Contract number propagation fixes

## Testing Notes
- Test adding OT address to contract
- Verify contract number/revision are set correctly
- Verify fields are readonly after add
