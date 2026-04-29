# Skill: Convert TRM to Automation Script

Convert IBM Maximo TRM (Transaction Rules/Business Rules) XML configurations to Python automation scripts. This skill handles the translation of TRM rule logic into equivalent automation script syntax.

## When to Use
- Converting existing TRM business rules to Python automation scripts
- Migrating TRM event handlers to automation script launch points
- Translating TRM JavaScript/SCL logic to Python
- Modernizing legacy TRM-based customizations

## Quick Start

```
User: Convert this TRM rule to an automation script
Provide TRM rule name and XML → Script analyzes the rule → Outputs Python automation script with mapping
```

## TRM Event to Launch Point Mapping

### TRM Event Types → Launch Points

| TRM Event | Automation Launch Point | Script Type | Python Event |
|-----------|------------------------|-------------|--------------|
| onInit | OBJECT - INIT | Object script | init |
| onNew | OBJECT - ADD | Object script | add |
| beforeSave | OBJECT - SAVE | Object script | save.before |
| afterSave | OBJECT - SAVE | Object script | save.after |
| afterCommit | OBJECT - SAVE | Object script | save.aftercommit |
| canDelete | OBJECT - DELETE | Object script | candelete |
| onDelete | OBJECT - DELETE | Object script | delete |
| validate | OBJECT/ATTRIBUTE | Script | validate |
| onValidate | ATTRIBUTE - VALIDATE | Field script | validate |
| onChange | ATTRIBUTE - ACTION | Field script | action |
| initValue | ATTRIBUTE - INIT | Field script | init |
| listValuesProvider | ATTRIBUTE - LISTFILTER | Field script | listfilter |
| customAction | ACTION | Action script | action |

## TRM to Python Conversion Patterns

### Pattern 1: Basic Initialization Rule

**TRM XML:**
```xml
<rule name="InitializeVendor" targetObject="PO">
    <event type="onInit">
        <action type="setValue" field="VENDOR" value="DEFAULT_VENDOR" />
        <action type="setReadonly" field="VENDORCONTACT" value="true" />
    </event>
</rule>
```

**Python Automation Script (po.obj.init.py):**
```python
################
# Script: Initialize PO Vendor
# Object: PO
# Event: init
# Original TRM: InitializeVendor
# Author: SDK Conversion Tool
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    # Set default vendor on record initialization
    current_mbo.setValue("VENDOR", "DEFAULT_VENDOR", MboConstants.NOACCESSCHECK)

    # Make vendor contact readonly
    current_mbo.setFieldFlag("VENDORCONTACT", MboConstants.READONLY, True)

    logger.debug(f"Initialized PO {current_mbo.getString('POID')}")

except Exception as e:
    logger.error(f"Error initializing PO: {str(e)}")
    raise
```

### Pattern 2: Field Validation Rule

**TRM XML:**
```xml
<rule name="ValidateVendor" targetObject="PO" targetAttribute="VENDOR">
    <event type="onValidate">
        <condition type="isEmpty" field="VENDOR" />
        <action type="throwException" code="ERR_VENDOR_REQ" message="Vendor is required" />
    </event>
</rule>
```

**Python Automation Script (po.vendor.validate.py):**
```python
################
# Script: Validate PO Vendor
# Object.Field: PO.VENDOR
# Event: validate
# Original TRM: ValidateVendor
# Author: SDK Conversion Tool
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    vendor = current_mbo.getString("VENDOR")

    # Validate vendor is provided
    if not vendor:
        raise MXApplicationException("ERR_VENDOR_REQ", "Vendor is required")

    logger.debug(f"Vendor validation passed: {vendor}")

except MXApplicationException as mxe:
    logger.warn(f"Validation failed: {str(mxe)}")
    raise
except Exception as e:
    logger.error(f"Error validating vendor: {str(e)}")
    raise
```

### Pattern 3: Field Action Rule (onChange)

**TRM XML:**
```xml
<rule name="UpdateVendorInfo" targetObject="PO" targetAttribute="VENDOR">
    <event type="onChange">
        <action type="queryDatabase" table="VENDOR" condition="vendornum = value" />
        <action type="setField" field="CURRENCY" fromQuery="vendor.currency" />
        <action type="setField" field="PAYMENTTERMS" fromQuery="vendor.paymentterms" />
    </event>
</rule>
```

**Python Automation Script (po.vendor.action.py):**
```python
################
# Script: Update Vendor Info on Change
# Object.Field: PO.VENDOR
# Event: action
# Original TRM: UpdateVendorInfo
# Author: SDK Conversion Tool
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    vendor_code = current_mbo.getString("VENDOR")

    if vendor_code:
        # Query vendor table for details
        sqf = SqlFormat(current_mbo, "vendornum = :1")
        sqf.setObject(1, "VENDOR", "vendornum", vendor_code)
        vendor_set = current_mbo.getMboSet("$customset", "VENDOR", sqf.format())

        try:
            if not vendor_set.isEmpty():
                vendor_mbo = vendor_set.getMbo(0)

                # Update currency from vendor
                currency = vendor_mbo.getString("CURRENCY")
                if currency:
                    current_mbo.setValue("CURRENCY", currency, MboConstants.NOACCESSCHECK)

                # Update payment terms from vendor
                payterms = vendor_mbo.getString("PAYMENTTERMS")
                if payterms:
                    current_mbo.setValue("PAYMENTTERMS", payterms, MboConstants.NOACCESSCHECK)

                logger.debug(f"Updated vendor info for {vendor_code}")
        finally:
            vendor_set.close()

except Exception as e:
    logger.error(f"Error updating vendor info: {str(e)}")
    raise
```

### Pattern 4: Complex Business Rule (beforeSave)

**TRM XML:**
```xml
<rule name="ValidateInvoiceStatus" targetObject="INVOICE">
    <event type="beforeSave">
        <condition type="equals" field="STATUS" value="APPROVED" />
        <group type="AND">
            <condition type="isEmpty" field="POID" />
            <action type="throwException" code="ERR_PO_REQ">
                <message>Purchase Order cannot be empty when status is APPROVED</message>
            </action>
        </group>
    </event>
</rule>
```

**Python Automation Script (invoice.obj.save.py):**
```python
################
# Script: Validate Invoice on Save
# Object: INVOICE
# Event: save (before)
# Original TRM: ValidateInvoiceStatus
# Author: SDK Conversion Tool
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    status = current_mbo.getString("STATUS")

    # When approving invoice, PO is required
    if status == "APPROVED":
        poid = current_mbo.getString("POID")
        if not poid:
            raise MXApplicationException("ERR_PO_REQ",
                "Purchase Order cannot be empty when status is APPROVED")

    logger.debug(f"Invoice validation passed for {current_mbo.getString('INVOICEID')}")

except MXApplicationException as mxe:
    logger.warn(f"Validation failed: {str(mxe)}")
    raise
except Exception as e:
    logger.error(f"Error validating invoice: {str(e)}")
    raise
```

## TRM JavaScript/SCL to Python Conversion

### Common TRM JavaScript Functions

| TRM Function | Python Equivalent | Example |
|-------------|------------------|---------|
| value | field value | `current_mbo.getString("FIELDNAME")` |
| setValue(field, value) | setValue() | `current_mbo.setValue("FIELDNAME", value, MboConstants.NOACCESSCHECK)` |
| setReadonly(field, bool) | setFieldFlag() | `current_mbo.setFieldFlag("FIELDNAME", MboConstants.READONLY, True)` |
| setRequired(field, bool) | setFieldFlag() | `current_mbo.setFieldFlag("FIELDNAME", MboConstants.REQUIRED, True)` |
| setVisibility(field, bool) | setFieldFlag() | Not directly supported; use field manipulation |
| isEmpty() | not value | `if not current_mbo.getString("FIELDNAME"):` |
| queryDatabase() | getMboSet with SqlFormat | See Pattern 3 above |
| throwException() | raise MXApplicationException | `raise MXApplicationException("CODE", "Message")` |
| getRelated() | getMboSet() | `related = current_mbo.getMboSet("RELATIONSHIP")` |
| count() | count() | `count = mbo_set.count()` |

### SCL Library Functions Mapping

| SCL Function | Python Alternative | Notes |
|--------------|-------------------|-------|
| getnow() | `MXServer.getMXServer().getDate()` | Current date/time |
| getuser() | `current_mbo.getDBUser()` | Current user |
| getfield(mbo, "FIELD") | `mbo.getString("FIELD")` | Get field value |
| setfield(mbo, "FIELD", "VALUE") | `mbo.setValue("FIELD", "VALUE", MboConstants.NOACCESSCHECK)` | Set field value |
| empty(value) | `not value or value == ""` | Check if empty |
| isnull(value) | `value is None` | Check if null |

## TRM Conversion Checklist

When converting TRM rules to automation scripts:

- [ ] Identify the TRM rule name and target object/attribute
- [ ] Map TRM event type to appropriate launch point
- [ ] Determine if object script or attribute script is needed
- [ ] Convert all TRM conditions to Python if statements
- [ ] Convert TRM actions to Python method calls
- [ ] Replace TRM JavaScript with Python equivalents
- [ ] Convert SCL library calls to Maximo Python API
- [ ] Add proper error handling (try/except blocks)
- [ ] Add logging for debugging
- [ ] Include standard header with original TRM reference
- [ ] Add scriptConfig metadata block
- [ ] Test in non-production environment
- [ ] Follow naming conventions
- [ ] Document complexity and dependencies
- [ ] Record original TRM rule ID

## Complex TRM Patterns

### Pattern: Conditional Field Visibility

**TRM XML:**
```xml
<rule name="ShowAdvancedFields">
    <event type="onChange" targetAttribute="ITEMTYPE">
        <condition type="equals" field="ITEMTYPE" value="ADVANCED" />
        <action type="setVisible" field="ADVPARAM1" value="true" />
        <action type="setVisible" field="ADVPARAM2" value="true" />
    </event>
</rule>
```

**Python Solution:**
```python
# Note: Maximo automation scripts have limited field visibility control
# Alternative: Use readonly flags or custom UI logic

itemtype = current_mbo.getString("ITEMTYPE")
from psdi.mbo import MboConstants

if itemtype == "ADVANCED":
    # Note: Direct visibility control not available in automation scripts
    # Can set required/readonly flags instead
    current_mbo.setFieldFlag("ADVPARAM1", MboConstants.REQUIRED, True)
    current_mbo.setFieldFlag("ADVPARAM2", MboConstants.REQUIRED, True)
```

### Pattern: Multi-Object Validation

**TRM XML:**
```xml
<rule name="ValidateWorkOrderItems">
    <event type="beforeSave" targetObject="WORKORDER">
        <relationship name="WOLINES" />
        <condition type="isEmpty" relationship="WOLINES" />
        <action type="throwException" code="ERR_NO_ITEMS">
            <message>Work order must have at least one line item</message>
        </action>
    </event>
</rule>
```

**Python Solution:**
```python
from psdi.util import MXApplicationException

try:
    wo_lines = current_mbo.getMboSet("WOLINES")
    try:
        if wo_lines.isEmpty():
            raise MXApplicationException("ERR_NO_ITEMS",
                "Work order must have at least one line item")
    finally:
        wo_lines.close()

except MXApplicationException:
    raise
except Exception as e:
    logger.error(f"Error validating work order: {str(e)}")
    raise
```

## Common TRM Limitations & Solutions

| TRM Limitation | Automation Script Solution |
|----------------|---------------------------|
| Direct field visibility control | Use readonly/required flags; UI customization |
| Complex calculations | Python is better for complex logic |
| Cross-object validation | MboSet relationships work well |
| Real-time UI updates | Limited in automation scripts; use field actions |
| Cascading updates | Multiple MboSet iterations |

## Testing TRM Conversions

After converting a TRM rule:

1. **Unit Test**: Test the script in isolation
   - Trigger the event manually
   - Verify field values change correctly
   - Check error conditions

2. **Integration Test**: Test with related objects
   - Verify relationships work correctly
   - Check data integrity across objects
   - Test with actual business scenarios

3. **Regression Test**: Compare with original TRM behavior
   - Verify all business logic is preserved
   - Check performance impact
   - Monitor server logs

## Examples by Domain

### Example: Inventory Module (TRM to Script)

**TRM Rule:** AutoRecalculateBalance
**Original:** Recalculate inventory balance when receipt is added

```python
# invbalance.obj.save.py after conversion
from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    # Get inventory item details
    itemnum = current_mbo.getString("ITEMNUM")
    location = current_mbo.getString("LOCATION")

    # Query current balance
    sqf = SqlFormat(current_mbo, "itemnum = :1 AND location = :2")
    sqf.setObject(1, "INVBALANCES", "itemnum", itemnum)
    sqf.setObject(2, "INVBALANCES", "location", location)
    balance_set = current_mbo.getMboSet("$customset", "INVBALANCES", sqf.format())

    try:
        if not balance_set.isEmpty():
            balance_mbo = balance_set.getMbo(0)

            # Recalculate from receipts
            receipts_set = balance_mbo.getMboSet("INVRECEIPTS")
            try:
                total_qty = 0
                i = 0
                while i < receipts_set.count():
                    receipt = receipts_set.getMbo(i)
                    qty = receipt.getInt("QUANTITY")
                    total_qty += qty if qty else 0
                    i += 1

                # Update balance
                balance_mbo.setValue("ONHAND", total_qty, MboConstants.NOACCESSCHECK)
                logger.info(f"Recalculated balance for {itemnum}: {total_qty}")
            finally:
                receipts_set.close()
    finally:
        balance_set.close()

except Exception as e:
    logger.error(f"Error recalculating balance: {str(e)}")
    raise
```

## Related Documentation

- **Creating Scripts**: `/skills/create_automation_script.md`
- **Java Conversion**: `/skills/convert_java_to_script.md`
- **TRM Conversion Guide**: `/docs/conversions/TRM_TO_PYTHON.md`
- **Script Patterns**: `/docs/patterns/SCRIPT_PATTERNS.md`
- **Launch Points**: `/docs/patterns/LAUNCH_POINTS.md`
- **Error Handling**: `/docs/patterns/ERROR_HANDLING.md`

## Quick Reference

**TRM → Automation Script Mapping:**

```
TRM Rule         → Python Script
onInit          → object.obj.init.py
onNew           → object.obj.add.py
beforeSave      → object.obj.save.py (before save)
afterSave       → object.obj.save.py (after save)
onValidate      → object.field.validate.py
onChange        → object.field.action.py
initValue       → object.field.init.py
listValuesProvider → object.field.listfilter.py
```

## Usage in Claude Code

Use `/convert-trm-to-script` command followed by:
- TRM rule name or ID
- Rule XML (if available)
- Target object and event
- Any special business logic requirements
