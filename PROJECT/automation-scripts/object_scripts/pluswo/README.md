# TMG_PLUSWO Automation Scripts

## Overview
Automation scripts for TMG_PLUSWO object - Plus Work Order extensions in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| pluswo.obj.init.py | Object (Init) | Control field editability based on WO status and user role | ✓ |
| pluswo.obj.add.py | Object (Add) | Initialize work order with defaults based on work type | ✓ |

## Business Rules

### Work Order Initialization (init)
- **Working Status (WAPPR, WPLAN, PLANNED):**
  - Allow editing of TMG_REQDMODE, TMG_PERFMODE, TMG_DEPARTMENT
  - Allow editing of PERSONGROUP, TMG_UNITCOND, WORKTYPE, TMG_OUTAGEREQD
  - For ORG1 org: Control TMG_DEFICIENCYTAG based on SNCMODEMGR role

- **Complete/Close Status (COMP, FNACCEPT, CLOSE, CAN):**
  - Lock all mode and department fields
  - Lock TMG_DEFICIENCYTAG

- **APPR/INPRG Status:**
  - Lock most fields except those with role-based access
  - For ORG1 org: Check user's SNCMODEMGR persongroup membership

### Work Order Add
- **Non-CMT Work Types:**
  - Set TMG_UNITCOND = ONLINE

- **CMT Work Type with ORG1 Organization:**
  - Set status = CT-NEW

## Field Mapping

| Field | Controls | Status |
|-------|----------|--------|
| TMG_REQDMODE | Required mode field | Status-dependent |
| TMG_PERFMODE | Performance mode field | Status-dependent |
| TMG_DEFICIENCYTAG | Deficiency tag | Role-based (SNCMODEMGR) |
| TMG_DEPARTMENT | Department field | Status-dependent |
| TMG_UNITCOND | Unit condition | Auto-set on add |
| glaccount | GL account | Locked for WKCOMP/CLOSE |

## Related Objects
- PlusVWO: Parent work order class (extended)
- PERSONGROUPTEAM: User role/persongroup membership

## Testing Checklist
- [ ] Verify fields editable in WORKING status
- [ ] Verify fields locked in COMPLETE/CLOSE status
- [ ] Verify persongroup check for SNCMODEMGR role
- [ ] Verify TMG_UNITCOND set to ONLINE for non-CMT
- [ ] Verify status set to CT-NEW for CMT/ORG1
- [ ] Verify GL account locked for WKCOMP/CLOSE status
- [ ] Verify NOACCESSCHECK flag applied correctly

## Dependencies
- psdi.util.logging.MXLoggerFactory
- psdi.mbo.MboConstants
- Parent object: PlusVWO
- Related objects: PERSONGROUPTEAM

## Complex Features
- Dynamic field readonly control based on status vector
- User persongroup membership checking (isModeMgr)
- Organizational context (ORG1 vs other orgs)
- GL account initialization

## Java Source Reference
```java
// From: tmg.plus.app.workorder.TMG_PlusWO.java
// Handles status-based field editability
// Multiple PPM/ALM enhancements over time
// Original: 20080729 (created)
// Latest: PPM 37569 (2018)
```

## Revision History
- 2025-12-09: Initial conversion from Java to Python
  - Source: tmg.plus.app.workorder.TMG_PlusWO.java
  - Size: 1241 lines in Java (simplified to key methods)
  - Complexity: Complex
  - Both init() and add() methods implemented
  - Multiple PPM/ALM references consolidated
