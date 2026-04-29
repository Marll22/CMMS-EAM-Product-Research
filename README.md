<div align="center">

# IBM Maximo Automation Script Platform

### TMG — Enterprise Maximo Decustomization & MAS 9 Readiness

![Platform](https://img.shields.io/badge/Platform-IBM%20Maximo%20MAS%209-blue?style=for-the-badge)
![Language](https://img.shields.io/badge/Language-Jython%20(Python%202.7)-green?style=for-the-badge)
![Scripts](https://img.shields.io/badge/Scripts-456+-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen?style=for-the-badge)

*A comprehensive platform for developing, converting, and deploying IBM Maximo automation scripts — covering 456+ production scripts across field validators, object scripts, cron tasks, integration scripts, and workflow actions.*

[Getting Started](#-getting-started) · [How It Works](#-how-maximo-scripting-works) · [Script Types](#-script-types) · [Deployment](#-deployment) · [Documentation](#-project-documentation)

</div>

---

## 📋 Table of Contents

<details>
<summary><strong>Click to expand full table of contents</strong></summary>

- [Overview](#-overview)
- [Key Highlights](#-key-highlights)
- [Repository Structure](#-repository-structure)
- [Getting Started](#-getting-started)
- [How Maximo Scripting Works](#-how-maximo-scripting-works)
  - [What Is an Automation Script?](#what-is-an-automation-script)
  - [Launch Points](#launch-points)
  - [Implicit Variables](#implicit-variables)
  - [Script Lifecycle](#script-lifecycle)
- [Script Types](#-script-types)
  - [Field Validators](#1-field-validators-attribute-launch-points)
  - [Object Scripts](#2-object-scripts-object-launch-points)
  - [Cron Tasks](#3-cron-tasks)
  - [Workflow Actions](#4-workflow-actions)
  - [Integration Scripts](#5-integration-scripts)
- [Naming Conventions](#-naming-conventions)
- [Script Anatomy](#-script-anatomy)
- [Common Patterns](#-common-patterns)
- [Java to Python Conversion](#-java-to-python-conversion)
- [TRM to Python Conversion](#-trm-to-python-conversion)
- [Deployment](#-deployment)
  - [REST API Deployment](#rest-api-deployment)
  - [Newman / Postman Deployment](#newman--postman-deployment)
  - [Environment Configuration](#environment-configuration)
- [Project Documentation](#-project-documentation)
- [Common Imports Reference](#-common-imports-reference)
- [FAQ](#-faq)
- [Contributing](#-contributing)

</details>

---

## 🏢 Overview

This repository is the **central platform** for TMG's Maximo automation script decustomization project. It converts legacy Java MBO customizations and TRM business rules into modern Maximo automation scripts (Jython), enabling upgrade compatibility with **IBM Maximo Application Suite (MAS) 9**.

> **Why?** IBM MAS 9 no longer supports custom Java MBO classes deployed via EAR files. All custom business logic must be reimplemented as automation scripts — Jython code stored in the Maximo database and executed at runtime.

### What This Platform Provides

| Capability | Description |
|------------|-------------|
| **460+ Production Scripts** | Battle-tested scripts across purchasing, inventory, work management, asset management, and more |
| **Conversion Methodology** | Documented patterns for Java → Python and TRM → Python migration |
| **Deployment Automation** | REST API scripts and Postman collections for push-button deployment |
| **28 Script Templates** | Ready-to-use templates for every script type and event combination |
| **40+ Utility Functions** | Reusable library for common Maximo operations |
| **50+ Documentation Files** | Comprehensive guides, patterns, and reference materials |

---

## ⭐ Key Highlights

<table>
<tr>
<td width="50%">

### 📊 By The Numbers

| Category | Count |
|----------|------:|
| **Total Production Scripts** | **456+** |
| Field Validators | 192 |
| Object Scripts | 161 |
| Integration Scripts | 62 |
| Cron Tasks | 10 |
| TRM Conversions | 30 |
| Workflow Actions | 1 |
| Functional Modules | 39 |
| Object Types Covered | 74 |
| Documentation Files | 50+ |
| Script Templates | 28 |
| Utility Functions | 40+ |

</td>
<td width="50%">

### 🎯 Platform Capabilities

**Script Development**
- Generate new scripts from templates
- Follow standardized naming & header conventions
- Use proven error handling and logging patterns

**Legacy Conversion**
- Java MBO class → Jython automation script
- TRM business rules → Automation script
- 368 Java classes mapped and cataloged

**Deployment & Operations**
- One-command REST API deployment
- Postman/Newman bulk deploy (29 scripts at once)
- Rollback and verification collections
- Environment-based configuration (.env)

**Quality & Standards**
- Strict naming conventions enforced
- Consistent `scriptConfig` metadata blocks
- Production-validated patterns

</td>
</tr>
</table>

---

## 📂 Repository Structure

```
├── PROJECT/                              # Main deliverables
│   ├── automation-scripts/               # 394 production automation scripts
│   │   ├── field_validators/             # 192 attribute launch point scripts
│   │   │   ├── module_core_purchase/     #   PO, vendor, contract validators
│   │   │   ├── module_21_invoice/        #   Invoice validators
│   │   │   ├── module_core_workorder/    #   Work order validators
│   │   │   ├── module_inventory/         #   Inventory validators
│   │   │   └── ... (39 modules total)
│   │   ├── object_scripts/               # 161 object launch point scripts
│   │   │   ├── invoice/                  #   Invoice save/init/validate
│   │   │   ├── po/                       #   PO lifecycle scripts
│   │   │   ├── workorder/                #   Work order scripts
│   │   │   └── ... (74 object types)
│   │   ├── cron_tasks/                   # 10 scheduled batch scripts
│   │   ├── trm_converted/                # 30 converted TRM rule scripts
│   │   └── workflow_actions/             # 1 workflow action script
│   │
│   ├── integration_scripts/              # 62 integration framework scripts
│   │   ├── wave1_utilities/              #   5 shared utility modules
│   │   ├── wave2_common/                 #   6 common exit handlers
│   │   ├── wave3_user_exits/             #   22 inbound/outbound user exits
│   │   ├── wave4_inprocess/              #   11 inbound processors
│   │   ├── wave5_outprocess/             #   4 outbound processors
│   │   ├── wave6_event_filters/          #   4 event filter scripts
│   │   ├── wave7_cron_tasks/             #   6 integration cron tasks
│   │   └── wave8_other/                  #   4 miscellaneous integrations
│   │
│   ├── conversion-catalog/               # TMG conversion standards
│   │   ├── JavaClassMap.md               #   368 Java classes mapped
│   │   ├── TMG_AUTOSCRIPT_STANDARDS.md  #   Naming & binding standards
│   │   ├── TMG_INTEGRATION_INVENTORY.md #   Integration layer mapping
│   │   └── templates/                    #   28 script templates (mxlogger/service)
│   │
│   └── docs/                             # Comprehensive documentation
│       ├── patterns/                     #   NAMING, SCRIPTS, LAUNCH_POINTS, ERROR_HANDLING
│       ├── conversions/                  #   JAVA_TO_PYTHON, TRM_TO_PYTHON
│       ├── guides/                       #   ARCHITECTURE, GETTING_STARTED
│       └── reference/                    #   IBM_RESOURCES, STANDARDS, UTILITIES
│
├── REFERENCE/                            # Reference library
│   ├── Knowledge-base/                   # 25+ reference docs & utility libraries
│   │   ├── maximo_script_patterns_reference.md
│   │   ├── maximo_utility_library.py     #   40+ reusable utility functions
│   │   ├── LAUNCH_POINT_CONFIGURATION_GUIDE.md
│   │   └── ...
│   ├── source-code/                      # Original Java & TRM source
│   │   ├── TMGMaximo/                   #   Legacy Maximo Java customizations
│   │   ├── TMGMaximo_MAS/               #   MAS 9 target Java code
│   │   └── trm/                          #   TRM rule exports
│   └── Archive/                          # Historical conversion logs
│
├── UTILITIES/                            # Deployment & tooling
│   └── deployment/                       # 15 Postman collections for REST API deploy
│       ├── autoscripts.json              #   Master deployment (29 scripts)
│       └── *.json                        #   Module-specific collections
│
├── TOOLS/                                # SDK & tracking templates
├── .github/                              # Portable agent-facing workspace assets
│   └── skills/                           #   Cross-agent SKILL.md definitions
├── .env.example                          # Environment config template
├── .gitignore
├── AGENTS.md                             # Workspace entry point for any coding agent
└── CLAUDE.md                             # Claude-specific project guidance
```

---

## 🔧 How Maximo Scripting Works

### What Is an Automation Script?

An automation script is a Jython (Python running on the Java Virtual Machine) script that Maximo executes when a specific event occurs. Scripts replace custom Java MBO classes, allowing business logic to be maintained without recompiling the application.

**Key characteristics:**
- Written in **Jython** (Python 2.7 syntax, full access to Java APIs via `psdi.*` and `java.*` packages)
- Execute inside the **Maximo JVM** with direct access to MBO objects and the current database transaction
- Triggered by **launch points** bound to objects, fields, actions, or schedules
- Stored in the **Maximo database** (AUTOSCRIPT table — not the filesystem)
- Hot-deployable — **no server restart** required, changes take effect immediately
- Run with the **security context** of the current user (unless using `MXServer.getSystemUserInfo()`)

> **Why Jython?** Jython runs Python code on the Java Virtual Machine, giving scripts access to both Python's simple syntax and the full Java API — including all of Maximo's internal classes (`psdi.mbo.*`, `psdi.server.*`, `psdi.util.*`). This is what makes automation scripts a viable replacement for compiled Java MBO classes.

### Launch Points

A launch point is the binding between a script and the event that triggers it. Each script must have at least one launch point.

| Launch Point Type | Triggers On | Bind To | Use Case |
|-------------------|------------|---------|----------|
| **ATTRIBUTE** | Field-level events | Object + Attribute | Validation, default values, field change logic |
| **OBJECT** | Record-level events | Object | Save processing, initialization, deletion |
| **ACTION** | Action invocation | Action name | Workflow steps, toolbar buttons |
| **CRONTASK** | Scheduled execution | Cron task definition | Batch jobs, scheduled maintenance |

#### Attribute Launch Point Events

| Event | When It Fires | Common Use |
|-------|--------------|------------|
| `validate` | User tabs out / before save | Field validation, cross-field checks |
| `action` | Field value changes | Cascade updates, auto-populate fields |
| `init` | Record loads in UI | Set initial values, configure field states |
| `initvalue` | New record only | Default values for new records |
| `listfilter` | Lookup opens | Filter value lists dynamically |

#### Object Launch Point Events

| Event | When It Fires | Common Use |
|-------|--------------|------------|
| `init` | Record loaded (new or existing) | Initialize flags, set defaults |
| `add` | New record created | Auto-number, set required defaults |
| `save` (before) | Before database write | Validation, calculated fields |
| `save` (after) | After database write, before commit | Create related records |
| `save` (aftercommit) | After transaction commit | Notifications, external calls |
| `delete` | Before record deletion | Cleanup, cascade deletes |
| `candelete` | Checks if delete allowed | Prevent deletion under conditions |
| `validate` | Record-level validation | Multi-field business rules |
| `appvalidate` | Application-level validation | Cross-record validation |

### Implicit Variables

Maximo injects these variables into every script at runtime — **you do not import or declare them**. They are the bridge between your script and the Maximo runtime.

> **Common Mistake:** Attempting to `import mbo` or declare `mbo = ...` will fail or override the injected variable. These are provided automatically by the Maximo script engine.

| Variable | Type | Available In | Description |
|----------|------|-------------|-------------|
| `mbo` | Mbo | All scripts | The current record (MBO) being processed |
| `mboset` | MboSet | All scripts | The set containing the current MBO |
| `service` | Service | Cron tasks | Cron task service instance |
| `interactive` | boolean | All scripts | `True` if user-initiated, `False` if background |
| `onAdd` | boolean | Object LP | `True` during record creation |
| `onUpdate` | boolean | Object LP | `True` during record update |
| `onDelete` | boolean | Object LP | `True` during record deletion |
| `launchPoint` | String | All scripts | Name of the launch point that triggered the script |
| `scriptName` | String | All scripts | Name of the automation script |
| `croninstance` | MXServer | Cron tasks | The cron task instance object |

### Script Lifecycle

```
User Action (field change, save, etc.)
    │
    ▼
Maximo Framework detects event
    │
    ▼
Finds matching Launch Point(s)
    │
    ▼
Loads script source from database
    │
    ▼
Jython engine executes script
    │  - Injects implicit variables (mbo, mboset, etc.)
    │  - Has full access to Java APIs (psdi.*, java.*)
    │  - Runs inside the current DB transaction
    │
    ▼
Script completes or raises exception
    │
    ├─ Success → Maximo continues processing
    └─ MXApplicationException → Error shown to user, transaction rolled back
```

---

## 📦 Script Types

### 1. Field Validators (Attribute Launch Points)

Fire when a specific field changes or needs validation. Bind to **one object + one attribute**.

**Example: Validate PO Vendor**
```python
################
# Script: Validate vendor on PO
# Object/Field: PO.VENDOR
# Event: validate
# Naming: po.vendor.validate.py
################

from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.po.vendor.validate")

vendor = mbo.getString("VENDOR")
status = mbo.getString("STATUS")

if status == "APPR" and (vendor is None or vendor.strip() == ""):
    raise MXApplicationException("po", "vendorrequired", None, None)

logger.debug("Vendor validation passed: " + str(vendor))

scriptConfig = {
    "autoscript": "PO.VENDOR.VALIDATE",
    "description": "Validate vendor is set when PO is approved",
    "version": "1.0",
    "active": True,
    "scriptLaunchPoints": [{
        "launchPointName": "PO_VENDOR_VALIDATE",
        "launchPointType": "ATTRIBUTE",
        "objectName": "PO",
        "attributeName": "VENDOR",
        "event": "validate",
        "description": "Validate vendor on PO"
    }]
}
```

**This repo contains 192 field validators** across 39 functional modules (purchasing, inventory, work orders, asset management, etc.).

### 2. Object Scripts (Object Launch Points)

Fire on record-level events (save, init, delete). Bind to **one object**.

**Example: PO Save (Before)**
```python
################
# Script: PO pre-save processing
# Object: PO
# Event: save (before)
# Naming: po.obj.save.before.py
################

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.po.obj.save")

# Only process on update, not new records
if not mbo.isNew():
    status = mbo.getString("STATUS")
    total = mbo.getDouble("TOTALCOST")

    # Enforce approval threshold
    if status == "APPR" and total > 50000:
        approver = mbo.getString("APPROVEDBY")
        if approver is None or approver.strip() == "":
            raise MXApplicationException("po", "approverrequired", None, None)

    logger.info("PO save validated: " + mbo.getString("PONUM"))

scriptConfig = {
    "autoscript": "PO.OBJ.SAVE.BEFORE",
    "description": "PO pre-save validation and processing",
    "version": "1.0",
    "active": True,
    "scriptLaunchPoints": [{
        "launchPointName": "PO_OBJ_SAVE",
        "launchPointType": "OBJECT",
        "objectName": "PO",
        "event": "save",
        "description": "PO save handler"
    }]
}
```

**This repo contains 161 object scripts** across 74 object types.

### 3. Cron Tasks

Scheduled scripts that run on a timer (e.g., daily, hourly). Bound to a **Cron Task Definition** in Maximo.

**Example: Asset Value Increment**
```python
################
# Script: Asset value annual increment
# Object: ASSET (via Cron Task)
# Event: Scheduled
# Naming: tmg_assetvalueincr.cron.action.py
################

from java.util import Calendar
from psdi.mbo import MboConstants
from psdi.server import MXServer

BATCH_SIZE = 500
DEFAULT_RATE = 0.03

def main():
    mxServer = MXServer.getMXServer()
    logger = service.getLogger()
    userInfo = mbo.getUserInfo()

    # Read cron task parameters
    rate = DEFAULT_RATE
    try:
        rate_param = croninstance.getParamAsString("Rate")
        if rate_param is not None and rate_param.strip() != "":
            rate = float(rate_param.strip())
    except Exception:
        pass

    # Query and process assets
    asset_set = mxServer.getMboSet("ASSET", userInfo)
    asset_set.setWhere("status='ACTIVE' and purchaseprice > 0 and installdate is not null")
    asset_set.reset()

    try:
        i = 0
        count = asset_set.count()
        while i < count:
            a = asset_set.getMbo(i)
            # Calculate compound growth from install date
            install_date = a.getDate("INSTALLDATE")
            purchase_price = a.getDouble("PURCHASEPRICE")

            inst_cal = Calendar.getInstance()
            inst_cal.setTime(install_date)
            years = Calendar.getInstance().get(Calendar.YEAR) - inst_cal.get(Calendar.YEAR)

            new_value = round(purchase_price * ((1.0 + rate) ** years), 2)
            a.setValue("REPLACECOST", new_value,
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)

            if (i + 1) % BATCH_SIZE == 0:
                asset_set.save()
            i += 1

        asset_set.save()
    finally:
        asset_set.close()

main()
```

**Cron tasks require 3 setup steps:**
1. **Deploy the automation script** — via REST API or Newman (same as any other script)
2. **Create a Cron Task Definition** — Maximo UI → *System Configuration → Platform Configuration → Cron Task Setup* → New Definition
3. **Create a Cron Task Instance** — Under the definition, create an instance with schedule (e.g., `0 0 2 * * ?` for 2 AM daily) and set parameter values

> **Important:** Unlike field validators and object scripts, cron task scripts are **not** automatically active after deployment. You must create the Cron Task Definition and Instance in Maximo, then activate the instance to begin scheduled execution.

### 4. Workflow Actions

Scripts triggered by workflow processes or toolbar actions.

```python
# pr.action.wfpofrompr.py - Create PO from Purchase Requisition via workflow
```

### 5. Integration Scripts

Integration scripts handle inbound/outbound data flow through Maximo's Enterprise Service framework. Unlike other script types, **integration scripts bind by name convention** — they are matched to interfaces by their script name, not through standard launch points.

> **Key Distinction:** Integration scripts do **not** have `scriptLaunchPoints` in their `scriptConfig`. The Maximo integration framework discovers them automatically by matching the script name to the Enterprise Service, publish channel, or invocation channel configuration.

**Organized into 8 deployment waves:**

| Wave | Category | Count | Purpose | Example |
|------|----------|------:|---------|---------|
| wave1 | Utilities | 5 | Shared helper modules (security, interfaces) | `tmg_coolsecurity_util.py` |
| wave2 | Common | 6 | Common exit handlers, post-processors | `PUBLISH.COMMON.USEREXIT.OUT.BEFORE.py` |
| wave3 | User Exits | 22 | Inbound/outbound data transformation | `PUBLISH.MXPO.USEREXIT.OUT.BEFORE.SNDPO.py` |
| wave4 | In-Process | 11 | Inbound data processing logic | `SYNC.MXINVENTORY.EXTEXIT.IN.IMPMM.py` |
| wave5 | Out-Process | 4 | Outbound publishing logic | `PUBLISH.MXRECEIPT.EXTEXIT.OUT.py` |
| wave6 | Event Filters | 4 | Control which events trigger publishing | `EVENTFILTER_WORKORDER_SNDWO.py` |
| wave7 | Cron Tasks | 6 | Integration-related scheduled tasks | `CRONTASK_SC_JMSQUEUECRONTASK.py` |
| wave8 | Other | 4 | Message tracking, HTTP exits | `TMG.DEFAULTHTTPEXIT.py` |

**Integration naming conventions follow the Enterprise Service pattern:**

| Pattern | Direction | Description |
|---------|-----------|-------------|
| `PUBLISH.*` | Outbound | Data flowing out of Maximo |
| `SYNC.*` | Inbound | Data flowing into Maximo |
| `EVENTFILTER_*` | Filter | Controls which events trigger integration |
| `CRONTASK_SC_*` | Scheduled | Time-based integration processing |

---

## 📐 Naming Conventions

> **Non-Negotiable:** Every script in this repository follows these naming conventions. Violations will be flagged during code review. These standards ensure consistency across 456+ scripts and make it possible to identify a script's purpose from its filename alone.

### Format

```
[objectname].[launchpointtype].[event].[optional].py
```

### Quick Reference

| Script Type | Pattern | Example |
|-------------|---------|---------|
| Field Validator | `object.field.event.py` | `po.vendor.validate.py` |
| Object Script | `object.obj.event.py` | `invoice.obj.save.before.py` |
| Cron Task | `taskname.cron.action.py` | `tmg_pmwogen.cron.action.py` |
| Workflow Action | `object.action.name.py` | `pr.action.wfpofrompr.py` |
| Integration | `TYPE.INTERFACE.EXIT.DIR.py` | `PUBLISH.MXPO.USEREXIT.OUT.py` |

### Rules

| ✅ Do | ❌ Don't |
|-------|---------|
| All lowercase | `PO.Vendor.Validate.py` |
| Dot notation separators | `po-vendor-validate.py` or `po_vendor_validate.py` |
| Object name always first | `validate.vendor.po.py` |
| Launch point type mandatory | `po.vendor.py` (missing type) |
| Keep it concise | `po.vendor.validate.check.approved.status.py` |

**Additional rules:**
- No version numbers (e.g., `po.vendor.validate.v2.py`)
- No spaces or special characters
- Integration scripts use UPPERCASE (Enterprise Service convention)

### Field Events

```
validate    action    init    initvalue    listfilter    readonly
```

### Object Events

```
init    add    save    save.before    save.after    save.aftercommit
delete    candelete    validate    appvalidate    duplicate
```

---

## 🧬 Script Anatomy

Every script in this platform follows a consistent three-part structure: **Header** → **Logic** → **scriptConfig**. This ensures readability, traceability, and compatibility with the deployment tooling.

```
┌─────────────────────────────────────────┐
│  HEADER                                 │  ← Metadata: name, object, event,
│  ################                       │    author, purpose
│  # Script: ...                          │
│  ################                       │
├─────────────────────────────────────────┤
│  IMPORTS & LOGIC                        │  ← Business logic: imports, logger,
│  from psdi.util import ...              │    validation, MBO operations,
│  logger = MXLoggerFactory.get...        │    error handling
│  ...                                    │
├─────────────────────────────────────────┤
│  scriptConfig = { ... }                 │  ← Deployment metadata: script name,
│                                         │    launch points, version, status
└─────────────────────────────────────────┘
```

### Standard Header

Every script begins with a descriptive header block:

```python
################
# Script: [Human-readable description]
# Object/Field: [OBJECT.FIELD] or [OBJECT]
# Event: [EVENT_TYPE]
# Author: SDK Conversion Tool
# Naming: [filename.py]
# Purpose: [Business logic in plain English]
################
```

### scriptConfig Block

Every script ends with a `scriptConfig` dictionary that documents the deployment metadata. This block is used by deployment tooling and serves as documentation — it is **not** executed by Maximo at runtime.

```python
scriptConfig = {
    "autoscript": "OBJECT.EVENT.TYPE",            # Script name in Maximo
    "description": "Human-readable description",   # Displayed in Maximo UI
    "version": "1.0",                             # Version tracking
    "active": True,                               # Enabled in Maximo
    "logLevel": "ERROR",                          # Optional: DEBUG, INFO, WARN, ERROR
    "scriptLaunchPoints": [                       # One or more launch points
        {
            "launchPointName": "LP_NAME",         # Unique launch point identifier
            "launchPointType": "ATTRIBUTE",        # ATTRIBUTE | OBJECT | CRONTASK | ACTION
            "objectName": "PO",                   # Target Maximo object
            "attributeName": "VENDOR",            # Required for ATTRIBUTE type
            "event": "validate",                  # Event trigger
            "description": "Details",
            "active": True
        }
    ]
}
```

---

## 🧩 Common Patterns

> **Tip:** All patterns below are used extensively across the 456+ scripts in this repo. Browse `PROJECT/automation-scripts/` for real-world usage in every combination.

### Error Handling

```python
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.scriptname")

try:
    # Business logic
    value = mbo.getString("FIELDNAME")

except MXApplicationException:
    raise  # ALWAYS re-raise — these display messages to the user

except Exception as e:
    logger.error("Unexpected error: " + str(e))
    raise  # Re-raise to prevent silent failures
```

### MboSet Safety (Try/Finally)

**Always close MboSets** you create to prevent memory leaks:

```python
related_set = mbo.getMboSet("RELATIONSHIP_NAME")
try:
    related_mbo = related_set.getMbo(0)
    if related_mbo is not None:
        value = related_mbo.getString("FIELDNAME")
finally:
    related_set.close()  # CRITICAL — always close
```

### Accessing Related Records

```python
# Via relationship
po_lines = mbo.getMboSet("POLINE")
try:
    i = 0
    while i < po_lines.count():
        line = po_lines.getMbo(i)
        qty = line.getDouble("ORDERQTY")
        i += 1
finally:
    po_lines.close()

# Via ad-hoc query
from psdi.server import MXServer
user_info = mbo.getUserInfo()
asset_set = MXServer.getMXServer().getMboSet("ASSET", user_info)
asset_set.setWhere("siteid = 'BEDFORD' and status = 'ACTIVE'")
asset_set.reset()
try:
    asset = asset_set.getMbo(0)
    if asset is not None:
        desc = asset.getString("DESCRIPTION")
finally:
    asset_set.close()
```

### Raising User-Facing Errors

```python
from psdi.util import MXApplicationException

# Simple error (displays message from Maximo message catalog)
raise MXApplicationException("groupkey", "messagekey", None, None)

# Error with parameters (substituted into message template)
params = [mbo.getString("PONUM"), str(total)]
raise MXApplicationException("po", "overtotal", params, None)
```

### Logging

```python
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.my.script.name")

logger.debug("Detailed trace info: " + str(value))    # Dev only
logger.info("Processing record: " + record_id)         # Operational
logger.warn("Unexpected state: " + str(state))         # Warnings
logger.error("Failed to process: " + str(e))           # Errors

# Conditional debug (avoids string concatenation overhead)
if logger.isDebugEnabled():
    logger.debug("Expensive debug: " + str(complex_object))
```

### Flags & Access Control

```python
from psdi.mbo import MboConstants

# Set value bypassing access checks and validation
mbo.setValue("FIELD", value, MboConstants.NOACCESSCHECK)

# Set value bypassing validation only
mbo.setValue("FIELD", value, MboConstants.NOVALIDATION)

# Combine flags
mbo.setValue("FIELD", value,
             MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)

# Set field read-only in UI
mbo.setFieldFlag("FIELDNAME", MboConstants.READONLY, True)

# Set field required
mbo.setFieldFlag("FIELDNAME", MboConstants.REQUIRED, True)
```

---

## 🔄 Java to Python Conversion

This project systematically converts **368 legacy Java MBO classes** into Jython automation scripts. The original Java source code is preserved in `REFERENCE/source-code/` for traceability. Each conversion follows a documented methodology with type mappings, method translations, and pattern substitutions.

### Type Conversions

| Java Type | Python Type | Getter | Setter |
|-----------|-------------|--------|--------|
| `String` | `str` | `mbo.getString("F")` | `mbo.setValue("F", v)` |
| `int` | `int` | `mbo.getInt("F")` | `mbo.setValue("F", v)` |
| `double` | `float` | `mbo.getDouble("F")` | `mbo.setValue("F", v)` |
| `boolean` | `bool` | `mbo.getBoolean("F")` | `mbo.setValue("F", v)` |
| `Date` | Date object | `mbo.getDate("F")` | `mbo.setValue("F", v)` |
| `null` | `None` | `mbo.isNull("F")` | `mbo.setValueNull("F")` |
| `MboSetRemote` | MboSet | `mbo.getMboSet("R")` | — |

### Method Translations

| Java (MBO Class) | Python (Automation Script) |
|-------------------|----------------------------|
| `this.getString("F")` | `mbo.getString("F")` |
| `this.setValue("F", v)` | `mbo.setValue("F", v, MboConstants.NOACCESSCHECK)` |
| `this.isNew()` | `mbo.isNew()` |
| `this.toBeChanged()` | `mbo.toBeChanged()` |
| `this.getMboSet("REL")` | `mbo.getMboSet("REL")` |
| `this.getOwner()` | `mbo.getOwner()` |
| `throw new MXApplicationException(...)` | `raise MXApplicationException(...)` |
| `MXServer.getMXServer()` | `MXServer.getMXServer()` (same) |
| `getUserInfo()` | `mbo.getUserInfo()` |

### Control Flow

| Java | Python |
|------|--------|
| `if (x != null && !x.equals(""))` | `if x is not None and x.strip() != ""` |
| `try { } catch (Exception e) { }` | `try: ... except Exception as e:` |
| `for (int i=0; i<set.count(); i++)` | `while i < set.count():` |
| `String.format(...)` | `"text %s" % (var,)` |

> Full guide: [`PROJECT/docs/conversions/JAVA_TO_PYTHON.md`](PROJECT/docs/conversions/JAVA_TO_PYTHON.md)

---

## 🔄 TRM to Python Conversion

TRM (Transaction Rules Manager) was a legacy business rule engine in Maximo. This project converted **30 TRM rules** into automation scripts, mapping TRM events to the equivalent launch point events:

| TRM Event | Launch Point Type | Script Event |
|-----------|------------------|-------------|
| `onInit` | OBJECT | `init` |
| `onValidate` | ATTRIBUTE | `validate` |
| `onSave` | OBJECT | `save` (before) |
| `onAfterSave` | OBJECT | `save` (after) |
| `onAfterCommit` | OBJECT | `save` (aftercommit) |
| `onDelete` | OBJECT | `delete` |
| `onChange` | ATTRIBUTE | `action` |
| `onListFilter` | ATTRIBUTE | `listfilter` |

> Full guide: [`PROJECT/docs/conversions/TRM_TO_PYTHON.md`](PROJECT/docs/conversions/TRM_TO_PYTHON.md)

---

## 🚀 Deployment

Scripts are deployed to Maximo via the **OSLC REST API**. This repo provides two deployment methods — individual REST calls for single-script deployment and Newman/Postman collections for bulk operations.

> **Important:** Scripts are stored in the Maximo database, not the filesystem. Deployment pushes the script source code via HTTP. No server restart is required — scripts are immediately active after deployment.

### Deployment Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    DEPLOYMENT PIPELINE                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   .py Script Files ──► REST API / Newman ──► Maximo Database   │
│   (this repo)          (OSLC endpoint)       (AUTOSCRIPT table) │
│                                                                 │
│   Step 1: Read source   Step 2: POST to      Step 3: Script    │
│   from local file       /oslc/os/mxscript    active immediately│
│                         ?lean=1              (no restart)       │
│                                                                 │
│   For cron tasks, also create:                                  │
│   ├── Cron Task Definition (what to run)                       │
│   └── Cron Task Instance   (when to run + parameters)          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### REST API Deployment

**Endpoint:** `POST /oslc/os/mxscript?lean=1`

**Authentication:** `maxauth` header (Base64 of `user:password`)

**Example — Create a new script:**

```powershell
$base = "http://your-maximo-host:9080/maximo"
$creds = [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("maxadmin:password"))

$headers = @{
    "maxauth"      = $creds
    "Content-Type" = "application/json"
    "Accept"       = "application/json"
}

$body = @{
    autoscript     = "MY.SCRIPT.NAME"
    description    = "Script description"
    scriptlanguage = "jython"
    active         = $true
    status         = "Active"
    loglevel       = "ERROR"
    source         = (Get-Content "script.py" -Raw)
} | ConvertTo-Json

Invoke-RestMethod -Uri "$base/oslc/os/mxscript?lean=1" `
    -Method POST -Headers $headers -Body $body
```

**Example — Update existing script:**

```powershell
$updateHeaders = $headers.Clone()
$updateHeaders["x-method-override"] = "PATCH"
$updateHeaders["patchtype"] = "MERGE"

Invoke-RestMethod -Uri "$base/oslc/os/mxscript/$scriptHref?lean=1" `
    -Method POST -Headers $updateHeaders -Body $body
```

**Example — Query a script:**

```powershell
Invoke-RestMethod -Uri "$base/oslc/os/mxscript?lean=1&oslc.where=autoscript=%22SCRIPT.NAME%22" `
    -Method GET -Headers $headers
```

### Newman / Postman Deployment

Pre-built Postman collections in `UTILITIES/deployment/` automate bulk deployment. These collections are organized by functional module and contain pre-configured requests for every script.

**Available Collections:**

| Collection | Scripts | Modules Covered |
|------------|------:|-----------------|
| `autoscripts.json` | 29 | Master deployment (all modules) |
| `ASSET.json` | — | Asset management scripts |
| `CONTRACT.json` | — | Contract management |
| `FINANCIAL.json` | — | Financial/GL scripts |
| `INVENTORY.json` | — | Inventory management |
| `PM.json` | — | Preventive maintenance |
| `PURCHASE.json` | — | Purchasing (PO/PR) |
| `WO.json` | — | Work order management |
| `SD.json` | — | Service desk |
| `INT.json` | — | Integration scripts |
| `SETUP.json` | — | System setup |
| `UTIL.json` | — | Utilities |
| `ADMIN.json` | — | Administration |
| `PLANS.json` | — | Planning |

```bash
# Deploy all scripts
newman run UTILITIES/deployment/autoscripts.json \
    --env-var "baseUrl=http://your-maximo:9080/maximo" \
    --env-var "apikey=YOUR_API_KEY" \
    --folder "1. Deploy All Scripts" \
    --timeout-request 60000

# Verify deployment
newman run UTILITIES/deployment/autoscripts.json \
    --env-var "baseUrl=http://your-maximo:9080/maximo" \
    --env-var "apikey=YOUR_API_KEY" \
    --folder "2. Verify All"

# Rollback (delete all scripts)
newman run UTILITIES/deployment/autoscripts.json \
    --env-var "baseUrl=http://your-maximo:9080/maximo" \
    --env-var "apikey=YOUR_API_KEY" \
    --folder "4. Rollback (Delete)"
```

**Collection folders:**

| Folder | Purpose |
|--------|---------|
| 1. Deploy All Scripts | Create scripts + launch points |
| 2. Verify All | Confirm scripts exist with correct config |
| 3. Update Source Code | Push source code updates only |
| 4. Rollback (Delete) | Remove scripts and launch points |
| 5. Cron Task Setup | Create cron task definitions |

### Environment Configuration

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

```bash
# .env
MAXIMO_BASE_URL=http://your-maximo-host:9080/maximo
MAXIMO_API_KEY=your-api-key-here
MAXIMO_ENV=DEV
NEWMAN_REQUEST_TIMEOUT=60000
DEPLOY_FOLDER=1. Deploy All Scripts
```

> **🔒 Security:** Never commit `.env` files with real credentials. The `.gitignore` excludes `.env`, `.env.local`, and `.env.*.local`. Use `.env.example` as the template — it contains placeholder values only.

---

## 📚 Project Documentation

> All documentation is maintained within the repository. No external wiki or Confluence pages are required.

### Agent Workflow

| Document | Location | Purpose |
|----------|----------|---------|
| **Cross-Agent Entry Point** | `AGENTS.md` | Start here when using GitHub Copilot, Codex, Gemini, Claude, or another coding agent in this repo |
| **Claude-Specific Guide** | `CLAUDE.md` | Claude-oriented repo guidance retained for compatibility with existing workflows |
| **Portable Skills** | `.github/skills/` | Reusable task guides for new script creation, Java conversion, and TRM conversion |

### Pattern Guides

| Document | Location | Purpose |
|----------|----------|---------|
| **Naming Conventions** | `PROJECT/docs/patterns/NAMING_CONVENTIONS.md` | Strict naming standards with do/don't examples |
| **Script Patterns** | `PROJECT/docs/patterns/SCRIPT_PATTERNS.md` | 10+ reusable code patterns for common scenarios |
| **Launch Points** | `PROJECT/docs/patterns/LAUNCH_POINTS.md` | Launch point types, events, and configuration details |
| **Error Handling** | `PROJECT/docs/patterns/ERROR_HANDLING.md` | Error patterns, exception hierarchy, best practices |

### Conversion Guides

| Document | Location | Purpose |
|----------|----------|---------|
| **Java to Python** | `PROJECT/docs/conversions/JAVA_TO_PYTHON.md` | Java-to-Python methodology with 20+ pattern mappings |
| **TRM to Python** | `PROJECT/docs/conversions/TRM_TO_PYTHON.md` | TRM rule conversion methodology and event mapping |

### Architecture & Onboarding

| Document | Location | Purpose |
|----------|----------|---------|
| **Architecture** | `PROJECT/docs/guides/ARCHITECTURE.md` | System design overview and component relationships |
| **Getting Started** | `PROJECT/docs/guides/GETTING_STARTED.md` | Onboarding guide for new team members |
| **IBM Resources** | `PROJECT/docs/reference/IBM_RESOURCES.md` | Curated links to official IBM documentation |

### Reference Library

| Document | Location | Purpose |
|----------|----------|---------|
| **Utility Library** | `REFERENCE/Knowledge-base/maximo_utility_library.py` | 40+ reusable utility functions (copy into scripts) |
| **Pattern Reference** | `REFERENCE/Knowledge-base/maximo_script_patterns_reference.md` | Comprehensive pattern library with examples |
| **Launch Point Config** | `REFERENCE/Knowledge-base/LAUNCH_POINT_CONFIGURATION_GUIDE.md` | Step-by-step launch point setup |
| **Script Templates** | `PROJECT/conversion-catalog/templates/` | 28 ready-to-use templates (mxlogger & service variants) |

### Conversion Tracking

| Document | Location | Purpose |
|----------|----------|---------|
| **Java Class Map** | `PROJECT/conversion-catalog/JavaClassMap.md` | 368 Java classes mapped by type and module |
| **Conversion Progress** | `PROJECT/conversion-catalog/ConversionProgress.md` | Migration status tracking |
| **Object Inventory** | `PROJECT/conversion-catalog/TMG_OBJECT_INVENTORY.md` | Per-object MBO/Remote/Set variants |
| **Integration Inventory** | `PROJECT/conversion-catalog/TMG_INTEGRATION_INVENTORY.md` | Integration layer mapping |

---

## 🚀 Getting Started

### Prerequisites

| Requirement | Purpose | Required? |
|-------------|---------|-----------|
| Maximo instance (7.6.1+ or MAS 9) | Target deployment environment | Yes |
| `maxadmin` or equivalent credentials | Script deployment via REST API | Yes |
| PowerShell 5.1+ | REST API deployment scripts | Yes (Windows) |
| [Node.js](https://nodejs.org/) + [Newman](https://www.npmjs.com/package/newman) | Bulk deployment via Postman collections | Optional |
| VS Code | Recommended editor | Optional |

### Quick Start

<table>
<tr>
<td width="60">

**1**

</td>
<td>

**Clone the repository**

```bash
git clone https://github.com/your-org/ESMaximo_VSCode
cd ESMaximo_VSCode
```

</td>
</tr>
<tr>
<td>

**2**

</td>
<td>

**Configure your environment**

Copy `.env.example` to `.env` and set your Maximo URL, credentials, and deployment preferences. Never commit `.env` files with real credentials.

</td>
</tr>
<tr>
<td>

**3**

</td>
<td>

**Read the agent guidance if you are using AI assistance**

Start with `AGENTS.md`, then use the relevant portable skill under `.github/skills/` before generating or converting scripts.

</td>
</tr>
<tr>
<td>

**4**

</td>
<td>

**Browse scripts by category**

| Need | Browse Here |
|------|------------|
| Field-level validation | `PROJECT/automation-scripts/field_validators/` |
| Record lifecycle logic | `PROJECT/automation-scripts/object_scripts/` |
| Scheduled batch jobs | `PROJECT/automation-scripts/cron_tasks/` |
| Enterprise integrations | `PROJECT/integration_scripts/` |
| Converted TRM rules | `PROJECT/automation-scripts/trm_converted/` |

</td>
</tr>
<tr>
<td>

**5**

</td>
<td>

**Deploy a script** — See the [Deployment](#-deployment) section for REST API and Newman options.

</td>
</tr>
<tr>
<td>

**6**

</td>
<td>

**Verify in Maximo** — Navigate to *System Configuration → Platform Configuration → Automation Scripts*, search for your script name, and confirm launch point bindings.

</td>
</tr>
</table>

### Learning Path

| Level | Time | What You'll Learn |
|-------|------|-------------------|
| **Beginner** | 30 min | Read this README → Browse naming conventions → Walk through 2–3 example scripts |
| **Intermediate** | 1 hour | Study script patterns guide → Review templates → Deploy a test script |
| **Advanced** | 2 hours | Deep-dive into production scripts → Study Java conversion methodology → Build a complex multi-object script |

### Where to Look for What

| I want to... | Go here |
|--------------|---------|
| Understand naming rules | `PROJECT/docs/patterns/NAMING_CONVENTIONS.md` |
| See code patterns | `PROJECT/docs/patterns/SCRIPT_PATTERNS.md` |
| Learn about launch points | `PROJECT/docs/patterns/LAUNCH_POINTS.md` |
| Handle errors properly | `PROJECT/docs/patterns/ERROR_HANDLING.md` |
| Convert Java code | `PROJECT/docs/conversions/JAVA_TO_PYTHON.md` |
| Convert TRM rules | `PROJECT/docs/conversions/TRM_TO_PYTHON.md` |
| Work with any coding agent | `AGENTS.md` |
| Use the portable repo skills | `.github/skills/` |
| Find utility functions | `REFERENCE/Knowledge-base/maximo_utility_library.py` |
| See IBM official docs | `PROJECT/docs/reference/IBM_RESOURCES.md` |
| Use a script template | `PROJECT/conversion-catalog/templates/` |

---

## 📎 Common Imports Reference

```python
# Logging
from psdi.util.logging import MXLoggerFactory

# Exceptions (user-facing errors)
from psdi.util import MXApplicationException

# MBO constants (NOACCESSCHECK, NOVALIDATION, READONLY, REQUIRED)
from psdi.mbo import MboConstants

# SQL formatting
from psdi.mbo import SqlFormat

# Server access
from psdi.server import MXServer

# Date utilities
from java.util import Calendar, Date

# String utilities
from java.lang import String

# Collections
from java.util import HashMap, ArrayList
```

---

## ❓ FAQ

<details>
<summary><strong>What is the difference between an automation script and a Java MBO class?</strong></summary>

Both implement business logic in Maximo, but automation scripts are **Jython code stored in the database** and executed at runtime, while Java MBO classes are **compiled Java code deployed in EAR files**. Scripts don't require server restarts, are easier to maintain, and are the only supported approach in MAS 9. The trade-off is that scripts run slightly slower than compiled Java, which is negligible for most business logic.

</details>

<details>
<summary><strong>How do I know which launch point type to use?</strong></summary>

- **ATTRIBUTE** — When your logic is about a specific field (validation, default value, field change reaction)
- **OBJECT** — When your logic is about the whole record (save processing, initialization, deletion)
- **ACTION** — When triggered by a workflow step or toolbar button
- **CRONTASK** — When the logic runs on a schedule (batch processing, cleanup)

If unsure, check `PROJECT/docs/patterns/LAUNCH_POINTS.md` for detailed guidance with examples.

</details>

<details>
<summary><strong>How do I name my script?</strong></summary>

Follow the format `objectname.launchpointtype.event.py`. Examples: `po.vendor.validate.py`, `invoice.obj.save.before.py`, `tmg_pmwogen.cron.action.py`. Full rules are in `PROJECT/docs/patterns/NAMING_CONVENTIONS.md`.

</details>

<details>
<summary><strong>Why do integration scripts not have standard launch points?</strong></summary>

Integration scripts bind to Maximo's Enterprise Service framework **by name convention**, not through the launch point mechanism. The framework matches scripts to interfaces based on the script name (e.g., `PUBLISH.MXPO.USEREXIT.OUT.BEFORE.SNDPO`). This is by design — it's how Maximo's integration layer works.

</details>

<details>
<summary><strong>How do I test a script before deploying to production?</strong></summary>

1. Deploy to a **non-production** Maximo instance first (DEV or QA)
2. Trigger the event (create a record, change a field, run the cron task)
3. Check server logs for errors (`System Properties → Log Level → autoscript`)
4. Verify the expected behavior occurred
5. Only after successful testing, deploy to production using the same REST API

</details>

<details>
<summary><strong>What happens if a script throws an unhandled exception?</strong></summary>

- **MXApplicationException** — The error message is displayed to the user in the Maximo UI. The current database transaction is rolled back.
- **Any other exception** — A generic error is shown to the user. The transaction is rolled back. The stack trace is written to the Maximo server log.
- **Silent failure** — If you catch an exception and don't re-raise it, the error is swallowed. Always re-raise or log exceptions.

</details>

<details>
<summary><strong>Can one script have multiple launch points?</strong></summary>

Yes. A single automation script can have multiple launch points — even across different objects or event types. However, this project follows the convention of **one script per object/event combination** for clarity and maintainability.

</details>

<details>
<summary><strong>How do I deploy to multiple environments?</strong></summary>

Create separate `.env` files for each environment (`.env.dev`, `.env.qa`, `.env.prod`). Each file points to a different Maximo URL with the appropriate credentials. Run deployment commands with the target environment's configuration.

</details>

---

## 🤝 Contributing

### Workflow

1. **Branch** from `develop` — never commit directly to `main`
2. **Follow naming conventions** — see the [Naming Conventions](#-naming-conventions) section
3. **Include `scriptConfig`** — every script must end with a valid `scriptConfig` block
4. **Test in DEV first** — deploy and verify before requesting merge
5. **Push to `develop`** — then create a PR to merge into `main`

### Script Checklist

Before submitting a new or modified script, verify:

- [ ] Filename follows `objectname.launchpointtype.event.py` convention
- [ ] Standard header block is present with all fields filled
- [ ] `scriptConfig` block is present and accurate
- [ ] Error handling follows the try/except/finally pattern
- [ ] MboSets are closed in `finally` blocks
- [ ] Logger is initialized and used for operational events
- [ ] `MXApplicationException` is used for user-facing errors (not generic `Exception`)
- [ ] Script tested in non-production environment
- [ ] No hardcoded credentials or server-specific values

### Branch Strategy

| Branch | Purpose | Protection |
|--------|---------|------------|
| `main` | Production-ready code | Protected — PR required |
| `develop` | Active development | Default working branch |
| `feature/*` | Feature branches | Merge into develop |

---

<div align="center">

### 📬 Support & Resources

| Resource | Link |
|----------|------|
| **Repository** | [Azure DevOps — ESMaximo_VSCode](https://github.com/your-org/ESMaximo_VSCode) |
| **Agent Entry Point** | `AGENTS.md` |
| **Portable Skills** | `.github/skills/` |
| **IBM Maximo Docs** | `PROJECT/docs/reference/IBM_RESOURCES.md` |
| **Script Patterns** | `REFERENCE/Knowledge-base/maximo_script_patterns_reference.md` |
| **Utility Library** | `REFERENCE/Knowledge-base/maximo_utility_library.py` |

---

**TMG** · Maximo Center of Excellence · Enterprise Asset Management

*Last Updated: March 24, 2026* · *Platform: IBM Maximo / MAS 9* · *Status: Production Ready*

</div>
