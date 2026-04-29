# Skill: Create Automation Script

Create new IBM Maximo automation scripts with proper structure, headers, and launch point configuration.

## When to Use
- Building new field validators, object scripts, cron tasks, or workflow actions
- Starting from business requirements without existing Java/TRM code
- Generating standardized scripts that follow project conventions

## Quick Start

```python
# User: Create an object script for Purchase Order
# Input: Script type = "object_script", Object = "po", Event = "save"
# Output: Complete po.obj.save.py with proper header and metadata
```

## Script Types Supported

### 1. Field Validators (Attribute Launch Points)
**Arguments:**
- `objectname`: Target object (e.g., "company", "po", "workorder")
- `fieldname`: Target field (e.g., "status", "vendor", "description")
- `event_type`: "validate", "action", "init", "listfilter"
- `business_logic`: Description of what the validator should do
- `complexity`: "simple" (logging), "medium" (related records), "complex" (calculations)

**Output Template:**
```python
################
# Script: {Descriptive name}
# Object.Field: {OBJECT}.{FIELD}
# Event: {event_type}
# Author: SDK Conversion Tool
# Naming: {object}.{field}.{event}.py
# Purpose: {business logic description}
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    # Business logic implementation
    logger.debug(f"Processing {current_mbo.getName()}.{fieldname}")

except MXApplicationException as mxe:
    logger.warn(f"Validation failed: {str(mxe)}")
    raise
except Exception as e:
    logger.error(f"Error processing {fieldname}: {str(e)}")
    raise

# Script metadata
scriptConfig = {
    "autoscript": "{object}.{field}.{event}",
    "description": "{business_logic}",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "{LAUNCH_POINT_NAME}",
            "launchPointType": "ATTRIBUTE",
            "objectName": "{OBJECT_NAME}",
            "attributeName": "{FIELD_NAME}",
            "description": "{Description}",
            "{event}": True
        }
    ]
}
```

### 2. Object Scripts (Object Launch Points)
**Arguments:**
- `objectname`: Target object (e.g., "invoice", "workorder", "asset")
- `event`: "init", "save", "add", "delete", "validate", "candelete", "duplicate"
- `timing`: "before", "after", "aftercommit"
- `business_logic`: Description of object-level logic
- `complexity`: "simple", "medium", "complex"

**Output Template:**
```python
################
# Script: {Descriptive name}
# Object: {OBJECT_NAME}
# Event: {event_type}
# Author: SDK Conversion Tool
# Naming: {object}.obj.{event}.py
# Purpose: {business logic description}
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script")

def initialize(current_mbo):
    try:
        # Object save/init logic
        logger.debug(f"Processing {current_mbo.getName()}")

    except MXApplicationException as mxe:
        logger.warn(f"Validation failed: {str(mxe)}")
        raise
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise

# Call for appropriate event
if action == "add" or action == "init":
    initialize(current_mbo)

# Script metadata
scriptConfig = {
    "autoscript": "{object}.obj.{event}",
    "description": "{business_logic}",
    "version": "1.0.0",
    "active": True,
    "scriptLaunchPoints": [
        {
            "launchPointName": "{LAUNCH_POINT_NAME}",
            "launchPointType": "OBJECT",
            "objectName": "{OBJECT_NAME}",
            "description": "{Description}",
            "{event}": True
        }
    ]
}
```

### 3. Cron Tasks (Scheduled)
**Arguments:**
- `taskname`: Cron task identifier (e.g., "tmg_pmwogen", "tmg_datapurge")
- `schedule`: Frequency (hourly, daily, weekly, monthly)
- `business_logic`: What the task does
- `complexity`: "simple", "medium", "complex"

**Output Template:**
```python
################
# Script: {Task description}
# Task: {taskname}
# Schedule: {schedule}
# Author: SDK Conversion Tool
# Naming: {taskname}.cron.action.py
# Purpose: {business logic}
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboSet
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.script")

def execute_cron_task():
    mbo_set = None
    try:
        # Get database connection
        mxserver = MXServer.getMXServer()

        # Business logic - query and process records
        logger.info("Starting cron task execution")

        # Example: Query and process records
        where = "status=:1"
        params = ["ACTIVE"]
        mbo_set = mxserver.getMboSet("OBJECT_NAME", None, where, params)

        i = 0
        while i < mbo_set.count():
            mbo = mbo_set.getMbo(i)
            # Process mbo
            i += 1

        logger.info("Cron task completed successfully")

    except Exception as e:
        logger.error(f"Cron task error: {str(e)}")
        raise
    finally:
        if mbo_set:
            mbo_set.close()

# Execute the task
execute_cron_task()

# Script metadata
scriptConfig = {
    "autoscript": "{taskname}.cron.action",
    "description": "{business_logic}",
    "version": "1.0.0",
    "active": True,
    "scriptLaunchPoints": [
        {
            "launchPointName": "{TASK_NAME}",
            "launchPointType": "CRONTASK",
            "description": "{Description}",
            "schedule": "{schedule}"
        }
    ]
}
```

### 4. Workflow Actions
**Arguments:**
- `workflowname`: Workflow process name
- `actionname`: Action trigger name
- `business_logic`: What action performs
- `complexity`: "simple", "medium", "complex"

## Naming Convention

Follow this format strictly:
```
[objectname].[launchpointtype].[event].[optional].py

Examples:
- company.fld.status.validate.py        # Field validator
- po.obj.save.before.py                 # Object script
- tmg_addcimusers.cron.action.py         # Cron task
- pr.action.wfpofrompr.py               # Workflow action
```

## Standard Header Requirements

Every script MUST include:
```python
################
# Script: [Descriptive name]
# Object/Field: [OBJECT.FIELD or just OBJECT]
# Event: [EVENT_TYPE]
# Author: SDK Conversion Tool
# Naming Convention: [filename]
# Purpose: [Business logic description]
# Launch Points: [Number and list]
# Dependencies: [Related objects]
# Revision:
# Date        User                Comment
################
```

## Key Patterns to Include

### Error Handling (All Scripts)
```python
try:
    # Business logic
    logger.debug("Processing...")
except MXApplicationException as mxe:
    logger.warn(f"Validation failed: {str(mxe)}")
    raise
except Exception as e:
    logger.error(f"Error: {str(e)}")
    raise
```

### MboSet Iteration (Object Scripts & Cron)
```python
mbo_set = current_mbo.getMboSet("RELATIONSHIP_NAME")
try:
    i = 0
    while i < mbo_set.count():
        child_mbo = mbo_set.getMbo(i)
        # Process child_mbo
        i += 1
finally:
    mbo_set.close()  # CRITICAL: Always close
```

### Field Validation
```python
from psdi.mbo import SqlFormat

sqf = SqlFormat(mbo, "fieldname = :1")
sqf.setObject(1, "TABLENAME", "fieldname", value)
related_set = mbo.getMboSet("$customset", "TABLENAME", sqf.format())
```

### Logging
```python
from psdi.util.logging import MXLoggerFactory
logger = MXLoggerFactory.getLogger("maximo.script")

logger.debug(f"Debug: {message}")      # Development info
logger.info(f"Info: {message}")        # General info
logger.warn(f"Warning: {message}")     # Non-critical issues
logger.error(f"Error: {message}")      # Critical issues
```

## Script Metadata Configuration

ALL scripts must include scriptConfig at the end:
```python
scriptConfig = {
    "autoscript": "objectname.event.type",
    "description": "Human-readable description",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "LAUNCH_POINT_NAME",
            "launchPointType": "ATTRIBUTE|OBJECT|ACTION|CRONTASK",
            "objectName": "OBJECT_NAME",
            "attributeName": "FIELD_NAME",  # For attribute launch points only
            "description": "Detailed description",
            "validate": True/False,
            "action": True/False,
            "init": True/False,
            "save": True/False
        }
    ]
}
```

## Examples

### Example 1: Simple Field Validator
```python
# Request: Create validator for PO vendor field
# Type: Field Validator, Object: po, Field: vendor, Event: validate

# Output: po.vendor.validate.py with logic to ensure vendor is active
```

### Example 2: Object Script with Related Records
```python
# Request: Create script for invoice save that updates GL accounts
# Type: Object Script, Object: invoice, Event: save

# Output: invoice.obj.save.py with logic to sync GL entries
```

### Example 3: Cron Task for Cleanup
```python
# Request: Create cron task to archive old timesheet records
# Type: Cron Task, Name: tmg_tspurge, Schedule: weekly

# Output: tmg_tspurge.cron.action.py with archival logic
```

## Best Practices

1. **Always Close Resources**: MboSets, ResultSets, and database connections must be closed in finally blocks
2. **Use Proper Error Types**: Throw MXApplicationException for user-facing errors, Exception for system errors
3. **Log with Context**: Include object keys and field names in log messages for traceability
4. **Comment Business Logic**: Add comments explaining the business rules being enforced
5. **Test in Environment**: Always test in a non-production environment first
6. **Follow Naming**: Consistent naming makes autodiscovery and maintenance easier
7. **Include Metadata**: scriptConfig enables automated deployment and management

## Related Documentation

- **Naming Conventions**: `/docs/patterns/NAMING_CONVENTIONS.md`
- **Script Patterns**: `/docs/patterns/SCRIPT_PATTERNS.md`
- **Launch Points**: `/docs/patterns/LAUNCH_POINTS.md`
- **Best Practices**: `/docs/guides/AUTOMATION_SCRIPT_DEVELOPMENT_FACTORS.md`
- **Error Handling**: `/docs/patterns/ERROR_HANDLING.md`
- **Examples**: `/automation-scripts/` (existing production scripts)

## Quick Reference

| Script Type | File Pattern | Event Examples | Complexity |
|-------------|--------------|-----------------|-----------|
| Field Validator | object.field.event.py | validate, action, init, listfilter | Simple-Medium |
| Object Script | object.obj.event.py | init, save, add, delete, validate | Simple-Complex |
| Cron Task | taskname.cron.action.py | scheduled | Medium-Complex |
| Workflow Action | source.action.target.py | workflow triggers | Simple-Medium |

## Usage in Claude Code

Use `/create-automation-script` command followed by:
- Script type (field_validator, object_script, cron_task, workflow_action)
- Target object/field (if applicable)
- Event type (validate, save, init, etc.)
- Business requirements (what should the script do?)
- Complexity level (simple, medium, complex)
