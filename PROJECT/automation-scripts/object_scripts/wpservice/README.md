# TMG_WPService Conversion

## Overview
Converted from `TMG_WPService.java` to Python automation scripts for Maximo Application Suite 9.

## Scripts Created

### wpservice.obj.add.py
- **Launch Point**: WPSERVICE_OBJ_ADD (Object - afterSave on add)
- **Purpose**: Track user who added the service
- **Complexity**: Simple
- **Business Area**: Work Management

## Business Logic
- Records the person ID of the user who created the work plan service
- Stores in TMG_ENTERBY field for audit purposes

## TR References
- **TR013105**: Record user who added the service

## Testing Notes
- Test service creation with different users
- Verify TMG_ENTERBY contains correct person ID
