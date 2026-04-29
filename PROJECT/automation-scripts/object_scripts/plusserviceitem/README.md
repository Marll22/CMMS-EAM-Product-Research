# TMG_PLUSSERVICEITEM Automation Scripts

## Overview
Automation scripts for TMG_PLUSSERVICEITEM object - Service item records in Plus modules.

## Scripts

| Script | Launch Point | Purpose | Status |
|--------|--------------|---------|--------|
| plusserviceitem.obj.add.py | Object (Add/Init) | Initialize service item with defaults | ✓ |
| plusserviceitem.obj.delete.py | Object (Delete) | Delete service item and cleanup vendor records | ✓ |

## Business Rules

### Service Item Initialization (SC-6.15_Item_Status Extension)
- Sets ITEMTYPE to STDSERVICE on add
- Sets PRORATE to false (no prorating)
- Sets INSPECTIONREQUIRED to true (inspection required)
- All fields set with NOVALIDATION_AND_NOACTION flag (2)

### Service Item Deletion
- Deletes all related SRVINVVENDOR records first
- Ensures referential integrity
- Prevents orphaned vendor records

## Field Mapping

| Field | Purpose | Default | Status |
|-------|---------|---------|--------|
| ITEMTYPE | Service item type | STDSERVICE | Set on add |
| PRORATE | Prorate flag | false | Set on add |
| INSPECTIONREQUIRED | Inspection required flag | true | Set on add |
| SRVINVVENDOR | Related vendor records | - | Deleted on delete |

## Related Objects
- TMG_PlusItem: Parent item class (extended)
- SRVINVVENDOR: Service inventory vendor records

## Testing Checklist
- [ ] Verify ITEMTYPE set to STDSERVICE on add
- [ ] Verify PRORATE set to false
- [ ] Verify INSPECTIONREQUIRED set to true
- [ ] Verify SRVINVVENDOR records deleted on item delete
- [ ] Verify service item deleted successfully
- [ ] Verify no orphaned vendor records remain

## Dependencies
- psdi.util.logging.MXLoggerFactory
- Parent object: TMG_PlusItem
- Related object: SRVINVVENDOR

## Java Source Reference
```java
// From: tmg.plus.app.serviceitem.TMG_PlusServiceItem.java
public void add() throws MXException, RemoteException {
    super.add();
    setValue("ITEMTYPE", getTranslator().toExternalDefaultValue("ITEMTYPE", "STDSERVICE", this), 2L);
    setValue("PRORATE", false, 2L);
    setValue("INSPECTIONREQUIRED", true, 2L);
}

public void delete() throws MXException, RemoteException {
    MboSetRemote srvvend = getMboSet("SRVINVVENDOR");
    if(!srvvend.isEmpty()) {
        srvvend.deleteAll();
    }
    super.delete();
}
```

## Revision History
- 2025-12-09: Initial conversion from Java to Python
  - Source: tmg.plus.app.serviceitem.TMG_PlusServiceItem.java
  - Extension: SC-6.15_Item_Status Extension
  - Complexity: Simple
  - Both add() and delete() methods implemented
