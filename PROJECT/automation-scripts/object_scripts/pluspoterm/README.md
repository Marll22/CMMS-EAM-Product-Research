# TMG_PLUSPOTERM Automation Scripts

## Overview
Automation scripts for TMG_PLUSPOTERM object - PO (Purchase Order) term records in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| pluspoterm.obj.add.py | Object (Add/Save/AfterSave) | Initialize and populate PO term from parent PO | ✓ |
| pluspoterm.obj.delete.py | Object (Delete) | Delete PO term with NOACCESSCHECK flag | ✓ |

## Business Rules

### PO Term Initialization (CC5080564-1, ALM-3178)
- **On Add/Save:**
  - Populates PONUM from parent purchase order
  - Sets CANEDIT flag to true (allows term editing)
  - Generates unique SEQNUM for term ordering
  - Sets SENDTOVENDOR flag to true by default
  - Copies REVISIONNUM from parent PO (ALM-3178)
  - All fields set with NOACCESSCHECK | NOVALIDATION_AND_NOACTION flags

- **On Delete:**
  - Deletes PO term with NOACCESSCHECK flag
  - Bypasses normal access control restrictions
  - Allows deletion even when PO is locked for editing
  - Supports PO term updates and revisions

## Field Mapping

| Field | Source | Purpose | Status |
|-------|--------|---------|--------|
| PONUM | Parent PO | Link to purchase order | Mandatory |
| SEQNUM | Generated | Term sequence ordering | Auto-generated |
| CANEDIT | Hardcoded | Allow term editing | Always True |
| SENDTOVENDOR | Hardcoded | Send to vendor flag | Always True |
| REVISIONNUM | Parent PO | Track PO revisions | From Parent |

## Related Objects
- TMG_PLUSPO: Parent purchase order
- PlusPOTerm: Base Maximo class (extended)

## Access Control
- Uses NOACCESSCHECK flag (value 11) to bypass security restrictions
- Used when normal access control would prevent required operations
- Applied consistently across all field updates

## Testing Checklist
- [ ] Verify PONUM populated correctly from parent PO
- [ ] Verify SEQNUM generated and unique within PO
- [ ] Verify CANEDIT flag set to true
- [ ] Verify SENDTOVENDOR flag set to true
- [ ] Verify REVISIONNUM copied from parent
- [ ] Verify delete executes with NOACCESSCHECK
- [ ] Verify term deletable even when PO locked

## Dependencies
- psdi.util.logging.MXLoggerFactory
- psdi.mbo.MboConstants
- psdi.util.MXApplicationException
- Parent object: TMG_PLUSPO

## Error Handling
- Validates parent PO exists before processing
- Raises MXApplicationException if parent not found
- Logs all field assignments for debugging
- Catches and logs unexpected exceptions

## Java Source Reference
```java
// From: tmg.plus.app.po.TMG_PlusPOTerm.java
public void add() throws MXException, RemoteException {
    MboRemote owner = getOwner();
    setValue("ponum", owner.getString("ponum"), 11L);
    setValue("canedit", true, 11L);
    setValue("seqnum", generateSeqNumID(), 11L);
    setValue("sendtovendor", true, 11L);
    setValue("revisionnum", owner.getInt("revisionnum"), 11L);
}

public void delete(long accessModifier) throws MXException, RemoteException {
    super.delete(NOACCESSCHECK);
}
```

## Revision History
- 2025-12-09: Initial proper conversion from Java to Python
  - Source: tmg.plus.app.po.TMG_PlusPOTerm.java
  - Complexity: Simple
  - Both add() and delete() methods implemented
  - Proper error handling and logging
  - Follows automation script standards
