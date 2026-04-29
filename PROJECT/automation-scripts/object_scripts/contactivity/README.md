# TMG_ContActivity Module

## Overview
This module provides contract activity management with field security based on contract status, parent field propagation, and duplication control.

## Scripts Created
1. `contactivity.obj.init.py` - Initialize event handler with field security
2. `contactivity.obj.add.py` - Add event handler for parent field propagation
3. `contactivity.obj.duplicate.py` - Duplicate event handler for field control

## Launch Points

### OBJECT Launch Points
- **TMG_CONTACTIVITY_OBJ_INIT** (Object - Initialize)
  - Sets field security based on contract status (DRAFT/PNDREV/WAPPR)
  
- **TMG_CONTACTIVITY_OBJ_ADD** (Object - Save/Add)
  - Propagates contract number and revision from parent CONTRACT
  
- **TMG_CONTACTIVITY_OBJ_DUPLICATE** (Object - Duplicate)
  - Controls field copying and key propagation during duplication

## Key Functionality
- **Contract Status-Based Security**: Fields readonly when status NOT DRAFT/PNDREV/WAPPR
- **Parent Field Propagation**: Auto-populates contract fields from parent
- **Duplicate Control**: Manages field copying during contract duplication

## Business Logic

### Field Security (init - P2P-LR-D03, PPM35361)
When initializing existing contract activity records:
1. Check if contract number and revision exist
2. Lookup contract status
3. Determine if status is editable (DRAFT, PNDREV, WAPPR)
4. Set these fields readonly if status is NOT editable:
   - tmg_rateaddrtype
   - tmg_craft
   - tmg_skilllevel
   - tmg_lowfixedamt
   - tmg_highfixedamt
   - tmg_multiplieraddr

**Why Status-Based Security?**
- Prevents changes to approved/active contracts
- Enforces contract lifecycle management
- Aligns with P2P Labor Rate Contract requirements

### Parent Propagation (add - PPM35361)
When adding new contract activity:
1. Check if parent is CONTRACT object
2. Copy contractnum from parent to tmg_contractnum
3. Copy revisionnum from parent to tmg_revisionnum
4. Make both fields readonly
5. Use NOACCESSCHECK | NOVALIDATION_AND_NOACTION flags

### Duplication Control (duplicate - PPM35361)
When duplicating contract activity:
1. **skipCopyField**: Skip tmg_contractnum and tmg_revisionnum when parent is CONTRACT
2. **propagateKeyValue**: Propagate CONTRACTNUM and REVISIONNUM keys from parent

## PWC Review
- **Convert to AutoScript**: Completed
- **Complexity**: Medium
- **Status**: Converted to Python automation script
- **Business Area**: Contract - Common

## Notes
- PPM35361: Contract Activity enhancement for Labor Rate Contracts
- P2P-LR-D03: Labor Rate Contract field security requirements
- Three distinct scripts for different lifecycle events
- Duplicate script handles both skipCopyField and propagateKeyValue
