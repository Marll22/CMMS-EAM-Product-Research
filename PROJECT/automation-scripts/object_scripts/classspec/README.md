# CLASSSPEC Object Automation Scripts

## Overview

This folder contains automation scripts converted from the Java MBO customization `TMG_ClassSpec`. These scripts implement object-level logic for the CLASSSPEC Maximo object, which extends the base ClassSpec functionality.

**Converted From**: 
- Java Package: `tmg.app.assetcatalog`
- Java Classes: 
  - `TMG_ClassSpec.java` (MBO)
  - `TMG_ClassSpecSet.java` (MBOSet)
  - `TMG_ClassSpecRemote.java` (Remote Interface)
  - `TMG_ClassSpecSetRemote.java` (Remote Interface - MBOSet)

**Primary Change**: TR008763 - USEINLOCDESC field initialization

**PWC Review Assessment**:
- **Convert to AutoScript**: Yes
- **Complexity**: Simple
- **Status**: Good
- **Business Area**: Asset Catalog
- **Code Metrics**: 8 methods, 134 lines (Java)

---

## Scripts

### 1. classspec.obj.init.py

**Launch Point Type**: Object Launch Point (INIT)  
**Event**: Initialize Value  
**Object**: CLASSSPEC

**Purpose**: 
- Initialize CLASSSPEC object when it's constructed and MboValues are initialized
- Set default value for USEINLOCDESC field to false (0) for new records

**Business Logic**:
- Checks if the MBO is being added (toBeAdded())
- Sets USEINLOCDESC = false with NOACCESSCHECK | NOVALIDATION flags
- Ensures new ClassSpec records have proper default values

**TR/PPM**: TR008763

**Converted From**: `TMG_ClassSpec.init()` method

**Launch Point Configuration**:
```
Launch Point Name: CLASSSPEC_OBJ_INIT
Launch Point Type: OBJECT
Object: CLASSSPEC
Event: Initialize Value (initializeValue: true)
```

---

### 2. classspec.obj.add.py

**Launch Point Type**: Object Launch Point (ADD)  
**Event**: Add  
**Object**: CLASSSPEC

**Purpose**: 
- Called when a new CLASSSPEC MBO is added
- Sets USEINLOCDESC field to null to ensure proper initialization sequence

**Business Logic**:
- Executed after base add() logic
- Sets USEINLOCDESC to null
- Allows init() method to properly set the default value

**TR/PPM**: TR008763

**Converted From**: `TMG_ClassSpec.add()` method

**Launch Point Configuration**:
```
Launch Point Name: CLASSSPEC_OBJ_ADD
Launch Point Type: OBJECT
Object: CLASSSPEC
Event: Add (add: true)
```

---

## Technical Details

### Object Structure

**CLASSSPEC Object**:
- Extends: ClassSpec (base Maximo object)
- Table: CLASSSPEC
- Purpose: Classification specification definitions for asset catalog

### Key Fields

| Field | Type | Description |
|-------|------|-------------|
| USEINLOCDESC | YORN | Use in location description flag |
| CLASSSPECID | VARCHAR | Classification specification identifier |
| ASSETATTRID | VARCHAR | Asset attribute identifier |

### MBO Constants Used

```python
MboConstants.NOACCESSCHECK = 2   # Bypass access check
MboConstants.NOVALIDATION = 8    # Bypass validation
Combined flag value = 11         # Used in Java: setValue(field, value, 11L)
```

---

## Conversion Notes

### Java to Python Translation

**Java Pattern**:
```java
public void init() throws MXException {
    super.init();
    if(toBeAdded()){
        try {
            setValue("USEINLOCDESC", false, 11L);
        } catch (RemoteException e) {
            e.printStackTrace();
        }
    }
}
```

**Python Pattern**:
```python
def initialize_classspec():
    if mbo.toBeAdded():
        mbo.setValue("USEINLOCDESC", False, 
                     MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
```

### Key Differences

1. **No super.init() needed**: Automation scripts execute after base logic
2. **No RemoteException**: Python scripts run in-process, no RMI calls
3. **Flag constants**: Use named constants instead of numeric literals (11L)
4. **Error handling**: Use Python try-except instead of Java try-catch

### Not Converted

The following methods from TMG_ClassSpec.java were NOT converted as they only contain placeholder comments with no custom logic:

- `modify()` - Only calls super.modify()
- `canDelete()` - Only calls super.canDelete()
- `delete(long)` - Only calls super.delete()
- `undelete()` - Only calls super.undelete()
- `save()` - Only calls super.save()
- `appValidate()` - Only calls super.appValidate()

These methods can be implemented as automation scripts if custom logic is added in the future.

---

## Installation

### 1. Import Scripts

Navigate to: **System Configuration > Platform Configuration > Automation Scripts**

**For classspec.obj.init.py**:
1. Create new script: `CLASSSPEC.OBJ.INIT`
2. Language: Jython
3. Copy script content
4. Save

**For classspec.obj.add.py**:
1. Create new script: `CLASSSPEC.OBJ.ADD`
2. Language: Jython
3. Copy script content
4. Save

### 2. Configure Launch Points

**CLASSSPEC_OBJ_INIT**:
- Launch Point Type: Object
- Object: CLASSSPEC
- Events: ☑ Initialize Value
- Active: Yes

**CLASSSPEC_OBJ_ADD**:
- Launch Point Type: Object
- Object: CLASSSPEC
- Events: ☑ Add
- Active: Yes

### 3. Activate Scripts

1. Set both scripts to Active = Yes
2. Set both launch points to Active = Yes
3. Apply configuration

### 4. Test

1. Navigate to **Classifications** application
2. Create new Classification Specification
3. Verify USEINLOCDESC field is set to No (false)
4. Save and confirm no errors
5. Check automation script logs for any issues

---

## Testing Checklist

- [ ] Script imports successfully without syntax errors
- [ ] Launch points configured correctly
- [ ] Scripts activated
- [ ] Create new CLASSSPEC record
- [ ] USEINLOCDESC defaults to No (false)
- [ ] Record saves successfully
- [ ] No errors in automation script logs
- [ ] Existing records still function properly
- [ ] Update operations work normally

---

## Troubleshooting

### Issue: USEINLOCDESC not set to default value

**Cause**: Init script may not be executing  
**Solution**: 
- Verify CLASSSPEC_OBJ_INIT launch point is active
- Check initializeValue event is checked
- Review automation script logs for errors

### Issue: Script errors on add

**Cause**: Add script may be conflicting with init  
**Solution**:
- Check execution order (add runs before init)
- Verify field USEINLOCDESC exists and is writable
- Check for other customizations on CLASSSPEC object

### Issue: Performance impact

**Cause**: Init runs on every record load  
**Solution**:
- Limit logic to only execute on toBeAdded()
- Use efficient checks before setting values
- Monitor script execution times in logs

---

## Dependencies

**Maximo Objects**:
- CLASSSPEC (primary object)
- ClassSpec (base object)

**Required Permissions**:
- CLASSSPEC object access
- Automation script creation/modification
- Object Structure application access (for verification)

**Related Customizations**:
- None identified - standalone object customization

---

## Maintenance

### Future Enhancements

If additional TMG_ClassSpec methods need custom logic:

**Save validation** - Create `classspec.obj.save.before.py`:
```python
# Implement save() method logic
```

**Deletion checks** - Create `classspec.obj.delete.py`:
```python
# Implement canDelete() method logic
```

**Application validation** - Create `classspec.obj.validate.py`:
```python
# Implement appValidate() method logic
```

### Modification History

| Date | Version | Author | Description |
|------|---------|--------|-------------|
| 2025-12-01 | 1.0.0 | Automation | Initial conversion from Java MBO TMG_ClassSpec |

---

## References

**Java Source Files**:
- `TMGMaximo/businessobjects/tmg/app/assetcatalog/TMG_ClassSpec.java`
- `TMGMaximo/businessobjects/tmg/app/assetcatalog/TMG_ClassSpecSet.java`
- `TMGMaximo/businessobjects/tmg/app/assetcatalog/TMG_ClassSpecRemote.java`
- `TMGMaximo/businessobjects/tmg/app/assetcatalog/TMG_ClassSpecSetRemote.java`

**Technical Requirements**:
- TR008763: USEINLOCDESC field initialization

**IBM Documentation**:
- Maximo Automation Script Framework
- Object Launch Points
- MboConstants flag usage

---

## Support

For issues or questions:
1. Check automation script logs: **System Configuration > Platform Configuration > Logging**
2. Review this README for common issues
3. Verify launch point configuration
4. Test in non-production environment first
5. Contact Maximo development team
