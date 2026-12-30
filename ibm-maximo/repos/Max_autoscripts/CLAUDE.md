# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Project Purpose

IBM Maximo Automation Script Conversion Platform for TMG. The goal is to generate, convert, and maintain **Jython automation scripts** deployed into IBM Maximo MAS 9. Scripts run as server-side Jython (Python 2.7 syntax on the Java JVM) inside Maximo's automation script engine.

This is **not** a locally-runnable Python project. There are no test commands, build commands, or linters to run locally — scripts are deployed to a Maximo instance via the automation script REST API.

---

## Repository Structure

```
TMG_MAX_CODE/
├── AGENTS.md                        # Workspace entry point for all coding agents
├── CLAUDE.md                        # This file — Claude Code project guide
├── README.md  LICENSE  .env.example  pyrightconfig.json
├── .github/skills/                  # Portable agent skills (single source)
│   ├── create-automation-script/SKILL.md
│   ├── convert-java-to-script/SKILL.md
│   └── convert-trm-to-script/SKILL.md
├── PROJECT/
│   ├── automation-scripts/          # 69 production Jython scripts
│   │   ├── field_validators/        # Attribute launch points (15 scripts)
│   │   ├── object_scripts/          # Object launch points (10 scripts)
│   │   ├── cron_tasks/              # Cron task scripts (7 scripts)
│   │   ├── escalation_actions/      # Escalation action scripts (2 scripts)
│   │   ├── status_handlers/         # Status change handler scripts (2 scripts)
│   │   ├── workflow_actions/        # Workflow action scripts (2 scripts)
│   │   ├── integration_scripts/     # Integration channel/service scripts (30 scripts)
│   │   └── _utils/                  # Shared utility module (1 script)
│   ├── conversion-catalog/
│   │   ├── TMG_AUTOSCRIPT_STANDARDS.md   # THE authoritative coding standard
│   │   └── templates/                    # 28 starter templates by script type
│   │       ├── mxlogger/                 # 14 templates — MXLoggerFactory logging
│   │       └── service/                  # 14 templates — service.log() logging
│   └── docs/
│       ├── patterns/                # SCRIPT_PATTERNS, NAMING_CONVENTIONS, LAUNCH_POINTS, ERROR_HANDLING
│       ├── conversions/             # JAVA_TO_PYTHON.md, TRM_TO_PYTHON.md
│       ├── guides/                  # ARCHITECTURE.md, GETTING_STARTED.md, AGENTS.md
│       ├── diagrams/                # PROJECT_DIAGRAMS.md
│       └── prompts/                 # Conversion prompt templates (full + compact)
└── REFERENCE/
    └── Knowledge-base/              # IBM Maximo reference documentation
```

Field validators and object scripts are organized into **modules** (subdirectories per object or domain group), not flat files. Shared utility code lives in `automation-scripts/_utils/` (e.g. `tmg_utils.py`).

---

## Script Language: Jython

All scripts are **Jython** — Python 2.7 syntax running on the Java JVM. Key implications:

- Use `print` as a statement (`print "message"`) — no `print()` function
- String formatting: `"Hello %s" % name` — no f-strings
- Use `xrange()` for large loops, not `range()`
- No async/await, no threading, no subprocess
- You can import Java classes directly: `from psdi.mbo import MboConstants`
- Division is integer division by default: `5 / 2 == 2`

Scripts execute inside Maximo's JVM. The following **implicit variables** are injected automatically — do not declare them:

| Variable | Type | When Available |
|----------|------|----------------|
| `mbo` | MboRemote | All script types except cron (use `mbo`) |
| `mboset` | MboSetRemote | Object scripts |
| `launchpoint` | LaunchPoint | Field validators |
| `service` | ScriptService | All scripts (logging, MXServer access) |
| `errorgroup` / `errormsg` | String | For throwing validation errors |

---

## Naming Conventions

**The authoritative source is `PROJECT/conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md`.**

| Script Type | Filename Pattern | Launch Point Name (DB) |
|-------------|-----------------|----------------------|
| Field validator | `[object].[field].[event].py` | `TMG[OBJECT][FIELD]_[EVENT]` |
| Object script | `[object].obj.[event].py` | `TMG_[OBJECT]_OBJ_[EVENT]` |
| Cron task | `tmg_[name].cron.action.py` | `TMG_[NAME].CRON.ACTION` |
| Workflow action | `[object].action.[actionname].py` | `[OBJECT].ACTION.[ACTIONNAME]` |
| Integration (publish) | `PUBLISH.[CHANNEL].[EXITTYPE].OUT.py` | — |
| Integration (sync) | `SYNC.[SERVICE].[EXITTYPE].IN.py` | — |

- All filenames: lowercase, dot-separated, `.py` extension
- DB identifiers (launch point names, script names): UPPERCASE with underscores
- `TMG_` prefix on all TMG launch point names

---

## Standard Script Structure

**Every script requires:**

1. **Header block** — varies by type; see `TMG_AUTOSCRIPT_STANDARDS.md` for the exact format per type
2. **Imports** — only what is used; place at top after header
3. **Business logic** — using Maximo implicit variables
4. **`scriptConfig` block** — required metadata at the end of every file

```python
scriptConfig = {
    "autoscript": "TMG_OBJECT.OBJ.EVENT",    # Uppercase DB name
    "description": "Human-readable description",
    "version": "1.0.0",
    "active": True,
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_OBJECT_OBJ_EVENT",
        "launchPointType": "OBJECT",          # OBJECT | ATTRIBUTE | ACTION | CRONTASK
        "objectName": "OBJECTNAME",
        "description": "Launch point details"
    }]
}
```

**Common imports:**
```python
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory  # Option A logging
```

**Logging — choose one approach per script, do not mix:**
```python
# Option A: MXLoggerFactory
logger = MXLoggerFactory.getLogger("maximo.script.scriptname")
logger.debug("message")

# Option B: service implicit variable
service.log("message")
service.log_warn("message")
service.log_error("message")
```

---

## Critical Coding Constraints

These are enforced by `TMG_AUTOSCRIPT_STANDARDS.md`. Violations cause runtime failures or security issues in Maximo:

1. **SQL injection**: Never concatenate user values into SQL. Always use `SqlFormat`:
   ```python
   sf = SqlFormat(mbo, "vendor = :vendor and siteid = :siteid")
   sf.setObject(1, "COMPANIES", "COMPANY", vendor)
   ```

2. **MboSet must always be closed** — use `try/finally`:
   ```python
   mbo_set = mbo.getMboSet("RELATIONSHIP")
   try:
       # process
   finally:
       mbo_set.close()
   ```

3. **No `print()` or `System.out`** — use MXLoggerFactory or `service.log()`

4. **Never swallow exceptions** — always log and re-raise; re-raise `MXApplicationException` directly

5. **No `setValue()` during INIT event** — INIT is read-only setup only; values in ADD/SAVE

6. **No manual `conn.commit()`** — Maximo manages transactions

7. **No threading** — use cron tasks or escalations instead

8. **Null-check before field access**:
   ```python
   if not mbo.isNull("FIELDNAME"):
       value = mbo.getString("FIELDNAME")
   ```

9. **Java 17 / MAS 9 imports** — `sun.misc.*` and `javax.xml.bind.*` are removed:
   ```python
   from java.util import Base64          # Not sun.misc.BASE64Encoder
   from jakarta.xml.bind import ...      # Not javax.xml.bind.*
   ```

10. **No hardcoded site/org values** — use org-based branching with `mbo.getString("ORGID")`

---

## Deployment

Scripts are deployed to IBM Maximo MAS 9 via the automation script REST API. The target instance URL and deployment credentials are supplied through a local `.env` file — see `.env.example` for the required variables.

Authentication uses an API key (`{{apikey}}` variable). The base URL is `{{baseUrl}}/maximo`.

---

## Claude Skills

Three skills automate script generation and conversion. Invoke them with the Skill tool:

| Task | Skill |
|------|-------|
| Generate new script | `create-automation-script` |
| Convert Java class to Jython | `convert-java-to-script` |
| Convert TRM business rule to Jython | `convert-trm-to-script` |

Skill definitions live in `.github/skills/<skill-name>/SKILL.md` — the single, portable source used by all coding agents (Claude, Codex, Copilot, Gemini). Read the relevant `SKILL.md` before generating any script to ensure correct patterns.

---

## Key Reference Files

| Need | File |
|------|------|
| Coding standards (authoritative) | `PROJECT/conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md` |
| Naming conventions detail | `PROJECT/docs/patterns/NAMING_CONVENTIONS.md` |
| Script patterns & examples | `PROJECT/docs/patterns/SCRIPT_PATTERNS.md` |
| Launch point types & events | `PROJECT/docs/patterns/LAUNCH_POINTS.md` |
| Error handling patterns | `PROJECT/docs/patterns/ERROR_HANDLING.md` |
| Java → Jython conversion guide | `PROJECT/docs/conversions/JAVA_TO_PYTHON.md` |
| TRM → Jython conversion guide | `PROJECT/docs/conversions/TRM_TO_PYTHON.md` |
| Existing field validators | `PROJECT/automation-scripts/field_validators/` |
| Existing object scripts | `PROJECT/automation-scripts/object_scripts/` |
| Starter templates by script type | `PROJECT/conversion-catalog/templates/` |
| Conversion prompt templates | `PROJECT/docs/prompts/` |
| IBM Maximo reference docs | `REFERENCE/Knowledge-base/` |
