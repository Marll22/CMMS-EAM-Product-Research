# TMG Conversion Catalog

Client-specific conversion data for the TMG (TMG) IBM Maximo Java-to-Automation-Script migration project.

This folder is referenced by the portable workspace skills in `.github/skills/` and the legacy Claude skill files in `.claude/skills/`. Those skills define HOW to convert; this catalog defines WHAT to convert for TMG.

---

## Contents

### Standards & Guidelines

| File | Purpose |
|------|---------|
| `TMG_AUTOSCRIPT_STANDARDS.md` | Naming conventions, logging options, error handling, consolidation rules, anti-patterns & security |
| `EMAIL_CONVERSION_CATALOG.md` | Team email introducing the catalog (for distribution) |

### Inventories & Tracking

| File | Purpose |
|------|---------|
| `JavaClassMap.md` | All 368 TMG Java classes categorized by type, module, and conversion status |
| `ModuleDirectory.md` | TMG module paths, file counts, and package structure |
| `ConversionProgress.md` | Tracking which classes have been converted (404 done) |
| `TMG_OBJECT_INVENTORY.md` | Per-object inventory — MBO classes, field validators, Remote/Set variants |
| `TMG_INTEGRATION_INVENTORY.md` | Integration layer — UserExits, InProcess, OutProcess, EventFilters |
| `TMG_OBJECT_INVENTORY_TRACKING.csv` | CSV tracking for object-level conversion status |

### Templates

| Directory | Count | Description |
|-----------|-------|-------------|
| `templates/mxlogger/` | 14 | Templates using `MXLoggerFactory` (Java logger import) |
| `templates/service/` | 14 | Templates using `service` implicit variable (no imports needed) |

**Template types (in each folder):**
- Object scripts: save_before, save_after, add, init
- Field validators: validate, action, init, listfilter
- Status handler
- Cron task
- Workflow action
- Escalation action
- Integration: publish channel, enterprise service

---

## How Skills Reference This Catalog

The skills use generic language like "project conversion catalog" and "client source directory." When running from this project, point them to:

- **Java source classes:** `TMGMaximo/businessobjects/tmg/`
- **Already converted scripts:** `automation-scripts/`
- **Knowledge base:** `Knowledge-base/`
- **Utility library:** `GENERAL/maximo_utility_library.py`
- **Conversion prompts:** `docs/prompts/`
- **Standards reference:** `conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md`
