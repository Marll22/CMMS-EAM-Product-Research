# Skill: Convert Java to Automation Script

Convert IBM Maximo Java MBO classes to Python automation scripts. This skill handles the translation of Java business logic into equivalent Maximo automation script syntax.

## When to Use
- Converting existing Java class implementations to Python automation scripts
- Migrating legacy MBO code to modern automation scripts
- Translating Java patterns to Maximo automation script equivalents

## Quick Start

```
User: Convert this Java class to an automation script
Paste Java code → Script analyzes the methods → Outputs Python automation script with conversion notes
```

## Java to Python Conversion Mappings

### Class Declarations
```java
// JAVA
public abstract class MBOScript extends SilentCustomEventListener {
    public void init() throws MXException {
        // logic
    }
}

// PYTHON EQUIVALENT
# Object initialization script (obj.init.py)
def initialize(current_mbo):
    try:
        # logic
    except Exception as e:
        logger.error(f"Error in init: {str(e)}")
        raise
```

### Method Call Patterns

#### Getting Related Records
```java
// JAVA
MboSet mboSet = current.getMboSet("RELATIONSHIP_NAME");

// PYTHON
mbo_set = current_mbo.getMboSet("RELATIONSHIP_NAME")
try:
    i = 0
    while i < mbo_set.count():
        child_mbo = mbo_set.getMbo(i)
        # process child_mbo
        i += 1
finally:
    mbo_set.close()
```

#### Setting Field Values
```java
// JAVA
current.setValue("FIELDNAME", value, MboConstants.NOACCESSCHECK);
current.setValue("STATUS", "ACTIVE");

// PYTHON
from psdi.mbo import MboConstants
current_mbo.setValue("FIELDNAME", value, MboConstants.NOACCESSCHECK)
current_mbo.setValue("STATUS", "ACTIVE")
```

#### Getting Field Values
```java
// JAVA
String status = current.getString("STATUS");
int count = current.getInt("ITEMCOUNT");
BigDecimal amount = current.getBigDecimal("UNITCOST");
Date startdate = current.getDate("STARTDATE");

// PYTHON
status = current_mbo.getString("STATUS")
count = current_mbo.getInt("ITEMCOUNT")
amount = current_mbo.getBigDecimal("UNITCOST")
startdate = current_mbo.getDate("STARTDATE")
```

#### Field Validation & Exceptions
```java
// JAVA
if (status == null || status.isEmpty()) {
    throw new MXApplicationException("VALIDATION_ERROR", "Status is required");
}

// PYTHON
if not status:
    from psdi.util import MXApplicationException
    raise MXApplicationException("VALIDATION_ERROR", "Status is required")
```

#### Database Queries
```java
// JAVA
MboSet vendorSet = current.getMboSet("$sqla", "COMPANY",
    "company = '" + companyid + "'", null);

// PYTHON
from psdi.mbo import SqlFormat
sqf = SqlFormat(current_mbo, "company = :1")
sqf.setObject(1, "COMPANY", "company", company_id)
vendor_set = current_mbo.getMboSet("$customset", "COMPANY", sqf.format())
```

#### Looping Through Results
```java
// JAVA
for (int i = 0; i < mboSet.count(); i++) {
    Mbo child = mboSet.getMbo(i);
    String value = child.getString("FIELDNAME");
    // process
}

// PYTHON
i = 0
while i < mbo_set.count():
    child_mbo = mbo_set.getMbo(i)
    value = child_mbo.getString("FIELDNAME")
    # process
    i += 1
```

#### Error Handling
```java
// JAVA
try {
    // business logic
} catch (MXApplicationException mxe) {
    logger.warn("Validation error: " + mxe.getMessage());
    throw mxe;
} catch (Exception e) {
    logger.error("System error: " + e.getMessage());
    throw new MXException(e);
}

// PYTHON
try:
    # business logic
except MXApplicationException as mxe:
    logger.warn(f"Validation error: {str(mxe)}")
    raise
except Exception as e:
    logger.error(f"System error: {str(e)}")
    raise
```

#### User/Session Information
```java
// JAVA
String userid = mbo.getDBUser();
String userinfo = mbo.getUserInfo().getUserName();

// PYTHON
userid = current_mbo.getDBUser()
# Note: User info access limited in automation scripts
```

#### Date/Time Operations
```java
// JAVA
Date now = mbo.getDBUser().getDate();
long timestamp = System.currentTimeMillis();

// PYTHON
from psdi.server import MXServer
mxserver = MXServer.getMXServer()
now = mxserver.getDate()
```

#### MBO Constants & Flags
```java
// JAVA
current.setFieldFlag("FIELDNAME", MboConstants.READONLY, true);
current.setFieldFlag("FIELDNAME", MboConstants.REQUIRED, false);
current.setFieldFlag("FIELDNAME", MboConstants.DISABLED, false);

// PYTHON
from psdi.mbo import MboConstants
current_mbo.setFieldFlag("FIELDNAME", MboConstants.READONLY, True)
current_mbo.setFieldFlag("FIELDNAME", MboConstants.REQUIRED, False)
current_mbo.setFieldFlag("FIELDNAME", MboConstants.DISABLED, False)
```

### Type Conversions

| Java Type | Python Equivalent | Notes |
|-----------|------------------|-------|
| String | str | Python string |
| int | int | Integer value |
| long | int/long | Support large numbers |
| BigDecimal | float/Decimal | Use float for Maximo |
| boolean | True/False | Boolean values |
| Date | datetime | Maximo date objects |
| double | float | Floating point |
| null | None | None in Python |

### Common Patterns

#### Pattern: Validate Field Before Saving
```java
// JAVA
public void canSave() throws MXException {
    String vendor = current.getString("VENDOR");
    if (vendor == null || vendor.isEmpty()) {
        throw new MXApplicationException("ERR_VENDOR_REQ", "Vendor code is required");
    }
}

// PYTHON
def validate_vendor(current_mbo):
    vendor = current_mbo.getString("VENDOR")
    if not vendor:
        from psdi.util import MXApplicationException
        raise MXApplicationException("ERR_VENDOR_REQ", "Vendor code is required")
```

#### Pattern: Auto-Populate Fields
```java
// JAVA
public void init() throws MXException {
    current.setValue("CREATEDBY", mbo.getDBUser(), MboConstants.NOACCESSCHECK);
    current.setValue("CREATEDATE", new Date(), MboConstants.NOACCESSCHECK);
}

// PYTHON
def init_fields(current_mbo):
    from psdi.mbo import MboConstants
    from psdi.server import MXServer

    mxserver = MXServer.getMXServer()
    current_mbo.setValue("CREATEDBY", current_mbo.getDBUser(), MboConstants.NOACCESSCHECK)
    current_mbo.setValue("CREATEDATE", mxserver.getDate(), MboConstants.NOACCESSCHECK)
```

#### Pattern: Check Related Records
```java
// JAVA
public void validateRelated() throws MXException {
    MboSet lineItems = current.getMboSet("LINEITEMS");
    if (lineItems.isEmpty()) {
        throw new MXApplicationException("ERR_NO_ITEMS", "At least one line item required");
    }
}

// PYTHON
def check_line_items(current_mbo):
    from psdi.util import MXApplicationException

    line_items = current_mbo.getMboSet("LINEITEMS")
    try:
        if line_items.isEmpty():
            raise MXApplicationException("ERR_NO_ITEMS", "At least one line item required")
    finally:
        line_items.close()
```

#### Pattern: Calculate Totals
```java
// JAVA
public void calculateTotal() throws MXException {
    BigDecimal total = BigDecimal.ZERO;
    MboSet items = current.getMboSet("ITEMS");
    for (int i = 0; i < items.count(); i++) {
        total = total.add(items.getMbo(i).getBigDecimal("AMOUNT"));
    }
    current.setValue("TOTAL", total, MboConstants.NOACCESSCHECK);
}

// PYTHON
def calculate_total(current_mbo):
    from psdi.mbo import MboConstants

    total = 0
    items = current_mbo.getMboSet("ITEMS")
    try:
        i = 0
        while i < items.count():
            item_mbo = items.getMbo(i)
            amount = item_mbo.getBigDecimal("AMOUNT")
            total += float(amount) if amount else 0
            i += 1

        current_mbo.setValue("TOTAL", total, MboConstants.NOACCESSCHECK)
    finally:
        items.close()
```

## Conversion Checklist

When converting Java to automation scripts, ensure:

- [ ] Identify the original object name and event (save, init, validate, etc.)
- [ ] Determine correct launch point type (object, attribute, action)
- [ ] Convert all method calls to Python equivalents
- [ ] Replace Java types with Python types
- [ ] Update exception handling to MXApplicationException
- [ ] Add proper logging statements
- [ ] Include standard header with original source reference
- [ ] Add scriptConfig metadata block
- [ ] Test in non-production environment first
- [ ] Follow naming conventions: `objectname.launchpointtype.event.py`
- [ ] Remove Java-specific patterns (inheritance, abstract methods)
- [ ] Verify all imports are correct
- [ ] Document PWC complexity rating
- [ ] Include revision history entry

## Object Event Mapping

Map Java method names to appropriate launch points:

| Java Method | Launch Point Type | Event Name |
|-------------|------------------|-----------|
| init() | OBJECT | init |
| canSave() / beforeSave() | OBJECT | save (with validate) |
| save() / afterSave() | OBJECT | save (after) |
| canDelete() | OBJECT | candelete |
| delete() / afterDelete() | OBJECT | delete |
| canAdd() / new() | OBJECT | add |
| validate() | OBJECT/ATTRIBUTE | validate |
| Field validation | ATTRIBUTE | validate |
| Field action | ATTRIBUTE | action |
| Initialization | ATTRIBUTE | init |

## Common Conversion Issues

### Issue: Java Inheritance
**Java:**
```java
public class MyScript extends CustomEventListener {
    public void init() { }
}
```
**Solution:** Convert to standalone function in automation script (no inheritance)

### Issue: Static Methods
**Java:**
```java
public static void helper() { }
```
**Solution:** Convert to regular functions or use utility library

### Issue: Multiple Listeners
**Java:** One class implements multiple event listeners
**Solution:** Create separate automation scripts for each event

### Issue: Complex Transactions
**Java:** Multi-step transactions with rollback logic
**Solution:** Simplify for automation script environment; handle errors appropriately

## Imports Required

Every converted script needs appropriate imports:

```python
# Always needed
from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# For field/object operations
from psdi.mbo import MboConstants, SqlFormat

# For database operations
from psdi.server import MXServer

# For error handling
from java.sql import SQLException
```

## Examples

### Example 1: Simple Validator Conversion
```java
// JAVA
public abstract class POVendorValidator extends SilentCustomEventListener {
    public void initialize() throws MXException {
        if (current.getString("VENDOR") == null) {
            throw new MXApplicationException("ERR_VENDOR", "Vendor is required");
        }
    }
}

// PYTHON (po.vendor.validate.py)
################
# Script: PO Vendor Validator
# Object.Field: PO.VENDOR
# Event: validate
# Original: POVendorValidator.java
# Author: SDK Conversion Tool
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    vendor = current_mbo.getString("VENDOR")
    if not vendor:
        raise MXApplicationException("ERR_VENDOR", "Vendor is required")

except MXApplicationException as mxe:
    logger.warn(f"Validation failed: {str(mxe)}")
    raise
except Exception as e:
    logger.error(f"System error: {str(e)}")
    raise

scriptConfig = {
    "autoscript": "po.vendor.validate",
    "description": "Validate that vendor is required on PO",
    "version": "1.0.0",
    "active": True,
    "scriptLaunchPoints": [{
        "launchPointName": "PO.VENDOR.VALIDATE",
        "launchPointType": "ATTRIBUTE",
        "objectName": "PO",
        "attributeName": "VENDOR",
        "validate": True
    }]
}
```

### Example 2: Object Script Conversion
```java
// JAVA
public class InvoiceInitializer extends CustomEventListener {
    public void init() throws MXException {
        current.setValue("CREATEDBY", getCurrentUser(), MboConstants.NOACCESSCHECK);
        current.setValue("CREATEDATE", getSystemDate(), MboConstants.NOACCESSCHECK);
    }
}

// PYTHON (invoice.obj.init.py)
################
# Script: Invoice Initialization
# Object: INVOICE
# Event: init
# Original: InvoiceInitializer.java
# Author: SDK Conversion Tool
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    mxserver = MXServer.getMXServer()
    current_mbo.setValue("CREATEDBY", current_mbo.getDBUser(), MboConstants.NOACCESSCHECK)
    current_mbo.setValue("CREATEDATE", mxserver.getDate(), MboConstants.NOACCESSCHECK)

except Exception as e:
    logger.error(f"Error initializing invoice: {str(e)}")
    raise

scriptConfig = {
    "autoscript": "invoice.obj.init",
    "description": "Initialize invoice with creation metadata",
    "version": "1.0.0",
    "active": True,
    "scriptLaunchPoints": [{
        "launchPointName": "INVOICE.INIT",
        "launchPointType": "OBJECT",
        "objectName": "INVOICE",
        "init": True
    }]
}
```

## Related Documentation

- **Creating Scripts**: `/skills/create_automation_script.md`
- **Script Patterns**: `/docs/patterns/SCRIPT_PATTERNS.md`
- **Naming Conventions**: `/docs/patterns/NAMING_CONVENTIONS.md`
- **Official IBM Conversion Guide**: `/docs/conversions/JAVA_TO_PYTHON.md`
- **Error Handling**: `/docs/patterns/ERROR_HANDLING.md`

## Quick Reference

**Key Java → Python Conversions:**

```
String value → str(value)
int count → int()
BigDecimal → float()
null → None
true/false → True/False
current → current_mbo
mbo.getString() → mbo.getString()
mbo.getInt() → mbo.getInt()
MboSet iteration → while loop with counter
try/catch → try/except
Exception → Python exception classes
```

## Usage in Claude Code

Use `/convert-java-to-script` command followed by:
- Java code to convert (paste class or method)
- Target object name (if not obvious)
- Target event/launch point type (init, save, validate, etc.)
- Any special requirements or context
