# IBM Maximo Automation Script Platform — TMG

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Maximo](https://img.shields.io/badge/IBM_Maximo-MAS_9-blue)
![Jython](https://img.shields.io/badge/Jython-2.7-green)

Generic, public reference platform for IBM Maximo MAS 9 automation script development.
Standards, templates, conversion guides, and 67+ ready-to-use sample scripts across every
launch-point type and exit pattern.

> **What this is:** A vendor-neutral knowledge base for engineers writing Jython
> automation scripts for Maximo MAS 9. Every script targets stock IBM Maximo objects
> (WORKORDER, ASSET, PO, INVENTORY, …) with illustrative `TMG_` prefixed custom fields.
> No client-specific business logic.
>
> **What it isn't:** A locally runnable Python project. Scripts run inside Maximo's
> JVM as Jython 2.7. They're deployed to Maximo via REST API or Postman collections.

---

## Table of Contents

1. [Repository Structure](#repository-structure)
2. [Quick Start](#quick-start)
3. [How Maximo Automation Scripts Work](#how-maximo-automation-scripts-work)
4. [Launch Points & Events](#launch-points--events)
5. [Implicit Variables](#implicit-variables)
6. [Coding Standards (must-follow)](#coding-standards-must-follow)
7. [Naming Conventions](#naming-conventions)
8. [Script Anatomy](#script-anatomy)
9. [Sample Catalog (67 scripts)](#sample-catalog-67-scripts)
10. [Integration Scripts — Naming Convention](#integration-scripts--naming-convention)
11. [Java → Jython Conversion](#java--jython-conversion)
12. [TRM → Jython Conversion](#trm--jython-conversion)
13. [Deployment](#deployment)
14. [Common Imports](#common-imports)
15. [FAQ](#faq)

---

## Repository Structure

```
.
├── README.md                              ← this file (single source of truth)
├── CLAUDE.md / AGENTS.md                  ← agent-specific guidance
├── pyrightconfig.json                     ← excludes Jython from static type-check
│
├── PROJECT/
│   ├── automation-scripts/                ← 67 sample scripts
│   │   ├── _utils/                        ← shared library module (1)
│   │   ├── field_validators/              ← ATTRIBUTE launch points (15)
│   │   ├── object_scripts/                ← OBJECT launch points (10)
│   │   ├── cron_tasks/                    ← CRONTASK (7)
│   │   ├── escalation_actions/            ← ACTION via Escalation (2)
│   │   ├── workflow_actions/              ← ACTION via Workflow node (2)
│   │   ├── status_handlers/               ← OBJECT validate-event for status (2)
│   │   └── integration_scripts/           ← all integration exits (30) — flat folder
│   │                                        differentiated by filename prefix
│   │                                        publish.* / sync.* / os.*
│   ├── conversion-catalog/
│   │   ├── TMG_AUTOSCRIPT_STANDARDS.md    ← authoritative coding standard
│   │   ├── templates/{mxlogger,service}/  ← 28 starter templates
│   │   ├── ConversionProgress.md
│   │   ├── JavaClassMap.md
│   │   ├── ModuleDirectory.md
│   │   ├── TMG_OBJECT_INVENTORY.md
│   │   └── TMG_INTEGRATION_INVENTORY.md
│   └── docs/
│       ├── patterns/                      ← LAUNCH_POINTS, SCRIPT_PATTERNS,
│       │                                    NAMING_CONVENTIONS, ERROR_HANDLING
│       ├── conversions/                   ← JAVA_TO_PYTHON, TRM_TO_PYTHON
│       ├── guides/                        ← architecture, getting-started
│       ├── prompts/                       ← agent prompt library
│       ├── diagrams/
│       └── roadmaps/
│
├── REFERENCE/
│   └── Knowledge-base/                    ← IBM reference docs, naming guides
│
├── TOOLS/
│   ├── sdk/                               ← Maximo Manage SDK (gitignored)
│   └── tracking/                          ← conversion tracking sheets
│
└── UTILITIES/
    ├── deployment/                        ← Postman collections (.json) per domain
    ├── scripts/                           ← helper utilities
    └── doc-converter/                     ← markdown utilities
```

---

## Quick Start

### Prerequisites
- A working Maximo MAS 9 instance (or older Maximo 7.6 — most patterns are identical)
- Postman or Newman to deploy via Postman collections, OR
- `curl` / any HTTP client to deploy via REST API
- A Maximo API key for the deployment user

### 1. Pick a sample that matches your task
Open `PROJECT/automation-scripts/<category>/` and find the closest existing pattern.
Categories are organized by launch-point type — see the [Sample Catalog](#sample-catalog-67-scripts).

### 2. Copy → rename → modify
- Copy the file into your working area.
- Rename per the [Naming Conventions](#naming-conventions).
- Update `autoscript`, `launchPointName`, the `scriptLaunchPoints` block, and the business logic.
- Keep the boilerplate (header, scriptConfig, try/finally, logging style).

### 3. Deploy
See the [Deployment](#deployment) section for REST and Postman recipes.

---

## How Maximo Automation Scripts Work

An automation script is a Jython (Python 2.7 on the JVM) script that Maximo executes when
a specific event occurs. Scripts replace custom Java MBO classes — business logic lives in
the database, hot-deployable, no server restart.

**Key characteristics**
- Written in Jython 2.7 — full access to Java APIs via `psdi.*` and `java.*`
- Executed inside Maximo's JVM with direct MBO access and the current DB transaction
- Triggered by **launch points** bound to objects, fields, actions, or schedules
- Stored in the AUTOSCRIPT table — not the filesystem
- Run with the security context of the current user (unless using `MXServer.getSystemUserInfo()`)

### Lifecycle

```
User action / event
       ↓
Maximo framework detects event
       ↓
Finds matching launch point(s)
       ↓
Loads script source from AUTOSCRIPT table
       ↓
Jython engine runs script
   • injects implicit variables (mbo, mboset, irData, service, …)
   • full access to Java APIs
   • runs inside the current DB transaction
       ↓
Script completes or raises MXApplicationException
       ↓
Success → framework continues / Exception → user error + transaction rollback
```

---

## Launch Points & Events

| Launch Point Type | Triggers On | Bind To | Use Case |
|---|---|---|---|
| **ATTRIBUTE** | Field-level events | Object + Attribute | Validation, defaults, field cascade |
| **OBJECT** | Record-level events | Object | Save processing, init, deletion |
| **ACTION** | Action invocation | Action name | Workflow nodes, escalations, toolbar buttons |
| **CRONTASK** | Scheduled execution | Cron task definition | Batch jobs, scheduled maintenance |
| **PUBLISH** | Outbound integration message | Publish Channel | Filter / mask / enrich / event-filter outbound payloads |
| **SUBSCRIBE** | Inbound integration message | Enterprise Service | Validate / normalize / branch on inbound payloads |
| **OBJECTSTRUCTURE** | REST/MIF call | Object Structure | REST API in/out processing for MXAPI* |

### Attribute (field) events

| Event | When it fires | Common use |
|---|---|---|
| `validate` | Before save / on tab-out | Reject bad values, cross-field checks |
| `action` | Field value changes | Cascade defaults, normalize input |
| `init` | Record loaded | Toggle `setFieldFlag` (READONLY/REQUIRED). **No `setValue`** |
| `initvalue` | New record only | Default values for new records |
| `listfilter` | Lookup window opens | Filter the dynamic value-list |

### Object (record) events

| Event | When it fires | Common use |
|---|---|---|
| `init` | Record loaded | Toggle UI flags. **No `setValue`** |
| `add` | New record created in MboSet | Auto-number, populate defaults |
| `save` (before) | Before DB write | Multi-field validation, computed fields |
| `save` (after) | After DB write, before commit | Create related records, audit |
| `save` (aftercommit) | After transaction commit | Notifications, external calls |
| `delete` / `candelete` | On / before delete | Cleanup; conditionally allow delete |
| `validate` | Record-level validation | Status-transition rules, business rules |

### Integration exit types (publish channel + enterprise service)

| Exit | Direction | Runs at |
|---|---|---|
| `processOut` | Out | Main outbound processing (most flexible) |
| `userExitOut` | Out | After MBO → message structure, before queue |
| `setUserValue` | Out | Per-attribute, during outbound serialization |
| `eventFilter` | Out | Decide whether the change publishes at all |
| `processIn` | In | Main inbound processing (most flexible) |
| `userExitIn` | In | Pre-mapping payload normalization |
| `userExitOut` | In | Post-save side-effects (audit, notify) |

---

## Implicit Variables

Maximo injects these at runtime — **do not import or declare them**.

| Variable | Type | Available In | Description |
|---|---|---|---|
| `mbo` | Mbo | All scripts | The current record |
| `mboset` | MboSet | All scripts | The set containing the current MBO |
| `service` | Service | All | Script service — `service.log()`, server access |
| `irData` | IRData | Integration exits | `setAsString`, `setStop`, `getCurrentData`, `isProcessInBound` |
| `attrName` | String | `setUserValue` only | Attribute name being processed |
| `userValue` | Object | `setUserValue` only | Current value to transform |
| `interactive` | boolean | All | True if user-initiated |
| `onAdd` / `onUpdate` / `onDelete` | boolean | OBJECT LP | Branch by event type |
| `errorgroup` / `errormsg` | String | All | For raising `MXApplicationException` |
| `launchPoint` / `scriptName` | String | All | Identifies the trigger and script |

---

## Coding Standards (must-follow)

These are **enforced** — violations cause runtime failures or security issues.

1. **Jython 2.7 only**
   - `print "x"` (statement, not function)
   - `"%s" % name` formatting (no f-strings)
   - `xrange()` for large loops
   - No async, no threading, no subprocess

2. **SQL injection protection** — always use `SqlFormat`:
   ```python
   sf = SqlFormat(mbo, "vendor = :vendor and siteid = :siteid")
   sf.setObject(1, "COMPANIES", "COMPANY", vendor)
   sf.setObject(2, "COMPANIES", "SITEID", siteid)
   mboset.setWhere(sf.format())
   ```

3. **MboSet must always be closed** — `try/finally`:
   ```python
   ms = mbo.getMboSet("RELATIONSHIP")
   try:
       # process
   finally:
       try:
           ms.close()
       except Exception:
           pass
   ```

4. **No `print()` / `System.out`** — use `MXLoggerFactory` or `service.log()`. Pick one per script.

5. **Never swallow exceptions** — log and re-raise. `MXApplicationException` propagates as-is to surface to the user.

6. **No `setValue()` during `INIT` events** — INIT is read-only setup; only `setFieldFlag` is permitted. Defaults belong in `ADD` or `SAVE_BEFORE`.

7. **No manual `conn.commit()`** — Maximo manages transactions.

8. **Null-check before field access**:
   ```python
   if not mbo.isNull("FIELDNAME"):
       value = mbo.getString("FIELDNAME")
   ```

9. **Java 17 / MAS 9 imports** — `sun.misc.*` and `javax.xml.bind.*` are removed. Use:
   ```python
   from java.util import Base64           # not sun.misc.BASE64Encoder
   from jakarta.xml.bind import ...       # not javax.xml.bind.*
   ```

10. **No hardcoded site/org values** — branch on `mbo.getString("ORGID")` / `SITEID`.

---

## Naming Conventions

### Filenames (lowercase, dot-separated, `.py`)

| Script Type | Pattern | Example |
|---|---|---|
| Field validator | `[object].[field].[event].py` | `poline.unitcost.validate.py` |
| Object script | `[object].obj.[event].py` | `workorder.obj.save.before.py` |
| Cron task | `tmg_[name].cron.action.py` | `tmg_dailywoexpiry.cron.action.py` |
| Escalation/Workflow action | `[object].action.[name].py` | `workorder.action.escalateaging.py` |
| Status handler | `[object].status.handler.py` | `workorder.status.handler.py` |
| Integration | see [Integration Scripts](#integration-scripts--naming-convention) | `publish.asset.processout.py` |

### DB identifiers (UPPERCASE, underscore-separated, `TMG_` prefix)

| Element | Pattern | Example |
|---|---|---|
| `autoscript` | `TMG_[OBJECT]_[EVENT]` | `TMG_WORKORDER_OBJ_SAVE_BEFORE` |
| Launch-point name | matches `autoscript` for object/field scripts | `TMG_PO_STATUS_HANDLER` |
| Cron task | `TMG_[NAME]` | `TMG_INVENTORYREORDER` |
| Action name | `TMG_[ACTIONNAME]` | `TMG_AUTOAPPROVE` |
| Channel / Service | `TMG_[OBJECT]_OUT` / `TMG_[OBJECT]_IN` | `TMG_WORKORDER_OUT` |
| Object Structure | `MXAPI[OBJECT]` (IBM convention) or `TMG_[NAME]` | `MXAPIWO` |

> **The `TMG_` prefix is illustrative.** Replace it with your organization's prefix
> when adopting these patterns. The point is: prefix everything to avoid colliding
> with stock Maximo names.

---

## Script Anatomy

Every script in this catalog follows this shape:

```python
# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_OBJECT_EVENT
# Launch Point Name: TMG_OBJECT_EVENT
# Launch Point Type: OBJECT | ATTRIBUTE | ACTION | CRONTASK | PUBLISH | SUBSCRIBE | OBJECTSTRUCTURE
# Object: WORKORDER
# Event: validate | save | action | ...
# Active: True
#
# =============================================================================
# Description:
# =============================================================================
# What the script does + which patterns it demonstrates.
#
# =============================================================================
# Imports
# =============================================================================
from psdi.mbo import MboConstants, SqlFormat
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory


_LOGGER = MXLoggerFactory.getLogger("maximo.script.<scriptname>")


# =============================================================================
# Helpers
# =============================================================================
def _helper():
    ...


# =============================================================================
# Main
# =============================================================================
def main():
    if mbo is None:
        return
    # business logic
    ...


main()


# =============================================================================
# Script Configuration
# =============================================================================
scriptConfig = {
    "autoscript": "TMG_OBJECT_EVENT",
    "description": "Human-readable.",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_OBJECT_EVENT",
        "launchPointType": "OBJECT",
        "active": True,
        "objectName": "WORKORDER",
        "events": {"validate": True},
        "description": "Launch-point details."
    }]
}
```

---

## Sample Catalog (67 scripts)

### `_utils/` — shared library (1)
- **tmg_utils.py** — `close_safely`, `get_string_safe`, `get_int_safe`, `get_double_safe`, `get_bool_safe`, `fetch_first`, `count_where`, `is_blank`, `matches_pattern`, logging helpers.

### `field_validators/` — ATTRIBUTE launch points (15)
| Script | Event | Pattern |
|---|---|---|
| `poline.unitcost.validate.py` | validate | Numeric range guard |
| `workorder.description.action.py` | action | Trim + capitalize |
| `workorder.targstartdate.init.py` | initvalue | Default by WOPRIORITY (4h–14d) |
| `workorder.assetnum.action.py` | action | Cascade LOCATION/FAILURECODE/GLACCOUNT from ASSET |
| `asset.tmg_serialnum.init.py` | init | `setFieldFlag` by ROTATING |
| `asset.parent.validate.py` | validate | Cycle detection in self-referencing hierarchy |
| `asset.location.action.py` | action | Write ASSETTRANS history on move |
| `companies.tmg_taxid.validate.py` | validate | Java regex pattern check |
| `inventory.curbal.validate.py` | validate | Reject negative |
| `inventory.avgcost.validate.py` | validate | Reject >50% deviation (decimal-point catch) |
| `invuse.quantity.validate.py` | validate | Block issue dropping CURBAL below safety |
| `item.itemnum.listfilter.py` | listfilter | SqlFormat-bound dynamic list |
| `locations.parent.action.py` | action | Cascade defaults from parent |
| `locations.parent.validate.py` | validate | Cycle + same-site rule |
| `person.tmg_email.validate.py` | validate | Email regex; `service.log` style |

### `object_scripts/` — OBJECT launch points (10)
| Script | Event | Pattern |
|---|---|---|
| `workorder.obj.init.py` | init | UI-flag branching by WORKTYPE |
| `workorder.obj.add.py` | add | Default REPORTEDBY / WOPRIORITY / WORKTYPE |
| `workorder.obj.save.before.py` | save (before) | Multi-rule validation hub |
| `workorder.obj.save.after.py` | save (after) | Audit row to TMG_WO_AUDIT |
| `workorder.obj.complete.precondition.py` | validate | Block COMP if open SAFETY/ISSUE worklog |
| `asset.obj.add.py` | add | Default `TMG_` custom fields |
| `po.obj.save.before.py` | save (before) | Cross-MBO threshold check (TMG_COMPANYLIMITS) |
| `inventory.obj.save.before.py` | save (before) | Threshold consistency (REORDERPOINT≤MAXLEVEL, …) |
| `inventory.obj.save.after.py` | save (after) | Trigger reorder flag |
| `sr.obj.init.py` | init | `setFieldFlag` by employee/external; `service.log` |

### `cron_tasks/` — CRONTASK (7)
| Script | Pattern |
|---|---|
| `tmg_dailywoexpiry.cron.action.py` | Notify on WOs expiring within N days |
| `tmg_inventoryreorder.cron.action.py` | Process reorder flags → create PRs |
| `tmg_archiveoldrecords.cron.action.py` | Retention + batched commits |
| `tmg_emailnotifications.cron.action.py` | Group by user + send digests |
| `tmg_autoclose_oldcomp.cron.action.py` | Auto-CLOSE WOs in COMP > 30d |
| `tmg_warrantyexpiry.cron.action.py` | Flag assets near warranty expiry, dedupe |
| `tmg_abcclassify.cron.action.py` | A/B/C inventory classification by 12-mo usage |

### `escalation_actions/` — ACTION via Escalation (2)
| Script | Pattern |
|---|---|
| `workorder.action.escalateaging.py` | Bump WOPRIORITY on aging WO |
| `pr.action.notifybuyer.py` | Notify buyer on aging PR |

### `workflow_actions/` — ACTION via Workflow node (2)
| Script | Pattern |
|---|---|
| `workorder.action.notifyapprover.py` | Workflow approver notification |
| `po.action.autoapprove.py` | Conditional auto-approve via `changeStatus` |

### `status_handlers/` — OBJECT validate-event for status (2)
| Script | Pattern |
|---|---|
| `workorder.status.handler.py` | Allowed-transition map |
| `po.status.handler.py` | Transition map + POLINE precondition |

### `integration_scripts/` — all integration exits (30, flat folder)

See the next section for the naming convention and full catalog.

---

## Integration Scripts — Naming Convention

All integration scripts live in `PROJECT/automation-scripts/integration_scripts/` as
a single flat folder. The filename prefix differentiates direction and binding:

```
<prefix>.<object>.<exit-type>.py
```

| Prefix | Launch-point type | Direction |
|---|---|---|
| `publish.` | Publish Channel | Outbound |
| `sync.` | Enterprise Service / Subscribe | Inbound |
| `os.` | Object Structure (REST/MIF) | Either / both |

| Exit-type suffix | Used by | Description |
|---|---|---|
| `processout` | `publish.` | Main outbound processing exit |
| `eventfilter` | `publish.` | Decide whether change publishes |
| `userexitout` | `publish.` / `sync.` | Outbound: post-MBO-mapping. Inbound: post-save side-effect |
| `setuservalue` | `publish.` | Per-attribute outbound transform |
| `processin` | `sync.` / `os.` | Main inbound processing exit |
| `userexitin` | `sync.` | Pre-mapping inbound payload normalization |
| `userexit` | `os.` | Bidirectional OS user exit (script branches via `irData.isProcessInBound()`) |

### Catalog (30 scripts)

#### Publish Channel — outbound (12)
| File | Exit | Pattern |
|---|---|---|
| `publish.workorder.processout.py` | PROCESSOUT | Filter by status, mask LEAD, `irData.setStop` |
| `publish.workorder.eventfilter.py` | EVENTFILTER | Suppress no-op / WAPPR publishes |
| `publish.workorder.userexitout.py` | USEREXITOUT | Add computed labor totals + child-task flag |
| `publish.workorder.setuservalue.py` | SETUSERVALUE | ISO dates, code translation, redaction (per-attr) |
| `publish.asset.processout.py` | PROCESSOUT | Skip decommissioned + enrich with location GL |
| `publish.asset.eventfilter.py` | EVENTFILTER | Allowlist-driven event filter |
| `publish.po.processout.py` | PROCESSOUT | Status gate + skip internal vendors + redact terms |
| `publish.po.eventfilter.py` | EVENTFILTER | Only on lifecycle status transitions |
| `publish.invoice.processout.py` | PROCESSOUT | Status gate + redact banking fields |
| `publish.item.processout.py` | PROCESSOUT | Skip obsolete/internal-only; uppercase + display name |
| `publish.inventory.processout.py` | PROCESSOUT | Skip empties; round EA units; stockout flag |
| `publish.person.processout.py` | PROCESSOUT | Privacy redaction (SSN/DOB/home phone); lowercase email |

#### Enterprise Service — inbound (12)
| File | Exit | Pattern |
|---|---|---|
| `sync.workorder.processin.py` | PROCESSIN | Default REPORTDATE; status allowlist; SITEID auto-resolve |
| `sync.workorder.userexitin.py` | USEREXITIN | External worktype-code → Maximo code translation |
| `sync.workorder.userexitout.py` | USEREXITOUT | Post-save audit row |
| `sync.asset.processin.py` | PROCESSIN | Serial uniqueness + LOCATION existence |
| `sync.po.processin.py` | PROCESSIN | Vendor disabled rejection + auto-BUYER + ORDERDATE |
| `sync.invoice.processin.py` | PROCESSIN | Vendor existence; compute pretax from INVOICELINE |
| `sync.person.processin.py` | PROCESSIN | Block DELETE with open WOs; lowercase email |
| `sync.item.processin.py` | PROCESSIN | Keyword-based COMMODITY auto-classification |
| `sync.inventory.processin.py` | PROCESSIN | Physical-count variance → INVADJUSTMENT |
| `sync.labor.processin.py` | PROCESSIN | HR-status sync; refresh CRAFT/SKILLLEVEL |
| `sync.meter.processin.py` | PROCESSIN | Out-of-tolerance flag vs prior reading |
| `sync.sr.processin.py` | PROCESSIN | Keyword-based class + INTERNALPRIORITY |

#### Object Structure — REST/MIF (6)
| File | Exit | Pattern |
|---|---|---|
| `os.mxapiwo.processin.py` | PROCESSIN | Auth: external IP can't fast-track; stamp TMG_API_CREATED |
| `os.mxapiwo.processout.py` | PROCESSOUT | Add derived TMG_AGE_DAYS to REST response |
| `os.mxapiasset.processin.py` | PROCESSIN | Site-access authorization via TMG_SITE_ACCESS |
| `os.mxapiitem.processin.py` | PROCESSIN | Normalize ITEMNUM; reject duplicate UPC |
| `os.mxapiperson.userexit.py` | USEREXIT | Bidirectional: lowercase email IN, redact SSN OUT |
| `os.mxapipo.processout.py` | PROCESSOUT | Redact financials; add TMG_LINE_COUNT child-aggregate |

---

## Java → Jython Conversion

Quick translation table for migrating MBO Java classes to automation scripts:

| Java | Jython |
|---|---|
| `String s = mbo.getString("X")` | `s = mbo.getString("X")` |
| `int i = mbo.getInt("X")` | `i = mbo.getInt("X")` |
| `mbo.setValue("X", v, MboConstants.NOACCESSCHECK)` | same |
| `MboSetRemote ms = mbo.getMboSet("REL")` | `ms = mbo.getMboSet("REL")` |
| `for (int i=0; i<ms.count(); i++)` | `m = ms.moveFirst(); while m is not None: …; m = ms.moveNext()` |
| `MboSetRemote ms = MXServer.getMXServer().getMboSet("OBJ", ui)` | `ms = MXServer.getMXServer().getMboSet("OBJ", mbo.getUserInfo())` |
| `if (mbo.isNull("X")) { … }` | `if mbo.isNull("X"): …` |
| `throw new MXApplicationException("g", "k")` | `raise MXApplicationException("g", "k")` |
| `try { … } finally { ms.close(); }` | `try: …\nfinally:\n    try: ms.close()\n    except Exception: pass` |
| `String[] parts = s.split(",")` | `parts = s.split(",")` |
| `Date d = new Date()` | `from java.util import Date; d = Date()` |
| `BigDecimal v = new BigDecimal("1.5")` | `from java.math import BigDecimal; v = BigDecimal("1.5")` |

**Control-flow notes**
- `for` → `while m is not None:` (no Java-style indexed loops)
- `String.equals(...)` → `==`
- `String.equalsIgnoreCase(...)` → `.upper() == other.upper()` or `.equalsIgnoreCase(...)` (the Java method is still callable)
- Integer division: Jython 2.7 → `5 / 2 == 2`; cast to float when needed (`5.0 / 2 == 2.5`)

See `PROJECT/docs/conversions/JAVA_TO_PYTHON.md` for the full guide.

---

## TRM → Jython Conversion

TRM (Transition Rule Manager) rules are typically XML-defined business rules attached
to a state transition or condition. Conversion strategy:

1. **Map the TRM event** (e.g., OnCreate, OnSubmit) to the equivalent Maximo launch-point
   event (e.g., OBJECT save before, ATTRIBUTE validate).
2. **Translate the predicate** (often XPath-ish) into MBO accessor calls (`mbo.getString`,
   `mbo.isNull`, etc.) and Java regex where pattern-matching was used.
3. **Translate the action** (often "set field X to Y" or "raise error Z") into Jython
   `mbo.setValue` or `raise MXApplicationException("group","key")`.
4. **Preserve the rule's attribution** — header comment should record the source TRM
   rule ID and version for traceability.

See `PROJECT/docs/conversions/TRM_TO_PYTHON.md` for the full guide.

---

## Deployment

Scripts are deployed to Maximo MAS 9 by writing to the AUTOSCRIPT and
AUTOSCRIPTLAUNCHPT tables via the REST API. There is no compile step and no
server restart.

### REST API (single script)

Base URL: `https://<maximo-host>/maximo/oslc/script/<AUTOSCRIPTNAME>`

```bash
# Auth via API key header
TOKEN="...your-api-key..."
SCRIPT_NAME="TMG_WORKORDER_OBJ_SAVE_BEFORE"

# Encode script source as base64 (or pass as plain text — depends on your endpoint)
SCRIPT_SOURCE=$(base64 -w 0 < workorder.obj.save.before.py)

curl -X PUT \
  "https://maximo.example.com/maximo/oslc/script/${SCRIPT_NAME}" \
  -H "apikey: ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{
    \"description\": \"Pre-save validations for WORKORDER\",
    \"source\": \"${SCRIPT_SOURCE}\",
    \"scriptlanguage\": \"jython\",
    \"active\": true
  }"
```

### Postman / Newman (bulk)

Postman collections in `UTILITIES/deployment/` group scripts by domain. Each item in
the collection is one PUT to `/maximo/oslc/script/<name>` with the script source
embedded.

```bash
# Run a collection with newman
newman run UTILITIES/deployment/<COLLECTION>.json \
  --env-var "baseUrl=https://maximo.example.com" \
  --env-var "apikey=$TMG_MAXIMO_API_KEY"
```

### Environment variables

```env
# .env (do NOT commit — already in .gitignore)
TMG_MAXIMO_BASE_URL=https://maximo.example.com
TMG_MAXIMO_API_KEY=...
TMG_MAXIMO_USER=apiadmin
```

### Verify deployment

```bash
curl -s -H "apikey: $TMG_MAXIMO_API_KEY" \
  "https://maximo.example.com/maximo/oslc/script/$SCRIPT_NAME" | jq .
```

### Rollback

```bash
curl -X DELETE -H "apikey: $TMG_MAXIMO_API_KEY" \
  "https://maximo.example.com/maximo/oslc/script/$SCRIPT_NAME"
```

---

## Common Imports

```python
# Logging
from psdi.util.logging import MXLoggerFactory       # Option A
# (alternative) use the implicit `service.log()`    # Option B — pick ONE per script

# Exceptions (user-facing errors)
from psdi.util import MXApplicationException

# MBO constants (NOACCESSCHECK, NOVALIDATION, READONLY, REQUIRED)
from psdi.mbo import MboConstants

# Parameterized SQL — never string-concat user values into SQL
from psdi.mbo import SqlFormat

# Server access (cron tasks, cross-MBO opens)
from psdi.server import MXServer

# Java date utilities
from java.util import Date, Calendar

# Java regex (when pattern matching is needed)
from java.util.regex import Pattern

# Java BigDecimal for precise money math
from java.math import BigDecimal

# Java 17 / MAS 9 replacements
from java.util import Base64                  # not sun.misc.BASE64Encoder
from jakarta.xml.bind import ...              # not javax.xml.bind.*

# Integration constants (publish channels / enterprise services)
from psdi.iface.mic import MaxIfaceConstants
```

---

## FAQ

**Q: Can I import other scripts as modules?**
A: Yes — deploy a script with no launch points (like `_utils/tmg_utils.py`) and import
its top-level names from any other script: `from tmg_utils import close_safely`. The
imported script's source is fetched from the AUTOSCRIPT table.

**Q: Why doesn't IntelliJ / VS Code resolve `psdi.*` imports?**
A: `psdi.*` is the Maximo Java runtime, only resolvable when running inside the Maximo
JVM. The repo includes a `pyrightconfig.json` that excludes the script folders from
basedpyright/pyright analysis. Same applies to the implicit variables (`mbo`, `mboset`,
`irData`, `service`).

**Q: Can scripts call other scripts?**
A: Yes — via Python imports (above). For looser coupling, invoke a Maximo Action that
itself triggers another script via an ACTION launch point.

**Q: How do I debug a script in production?**
A: Add `_LOGGER.debug(...)` lines, set the script's `logLevel` to DEBUG in `scriptConfig`,
and watch `maximo.log` (or whatever your environment's logger is configured to write to).
Avoid `print` — it goes nowhere useful.

**Q: How do I prevent the script from blocking the user when something goes wrong?**
A: Wrap the optional side-effects (notifications, audit writes) in `try/except`,
log the error, and continue. Never wrap the **business validation** in a swallowing
try/except — let `MXApplicationException` propagate so Maximo rolls back the
transaction and shows the user the configured error message.

**Q: Where do error messages come from?**
A: `MXApplicationException("group", "key")` references the message template you
register in **Database Configuration → Messages** in Maximo. Group `"tmg"` is
illustrative — define your own group and message keys to match the exception
calls in these samples.

**Q: How do I avoid breaking when a future Maximo upgrade changes an MBO?**
A: Use `mbo.isNull("FIELD")` defensively, prefer relationships (`mbo.getMboSet("REL")`)
over direct table queries, and keep cross-MBO logic in one place (the `_utils/` module
is a good home for shared lookups).

---

## License

Released under the [MIT License](LICENSE) — © 2026 TheMaximoGuys.

Use it commercially, modify it, fork it, redistribute it. The only ask is that
the copyright notice and license text travel with copies or substantial
portions of the work. No warranty.

## Contributing

This is a public reference catalog. Adopt the patterns into your own Maximo work as-is
or adapt the prefixes / object names to your environment. For your own deployment,
fork this repo, swap `TMG_` for your organization's prefix, and treat the `templates/`
and `automation-scripts/` directories as starter material.

Issues and PRs welcome — especially:
- Additional launch-point samples not yet in the catalog
- Naming-convention edge cases the standards doc doesn't cover
- Conversion notes from Java/TRM patterns to Jython
- Corrections to anything that doesn't match real Maximo MAS 9 behaviour
