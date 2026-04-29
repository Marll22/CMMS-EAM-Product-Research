# TMG Automation Scripts — Sample Catalog

Generic, reference-quality IBM Maximo MAS 9 Jython automation scripts. Every
script is self-contained, follows TMG coding standards, and demonstrates a
specific launch-point + event combination.

> **Purpose:** Reference patterns for engineers building their own scripts.
> No production business logic from any specific organization. Every example
> uses stock IBM Maximo objects (WORKORDER, PO, ASSET, INVENTORY, etc.) and
> illustrative `TMG_` prefixed custom fields.

## Layout

| Folder | What's in it | Sample count |
|---|---|---|
| `_utils/` | Shared library module imported by other scripts | 1 |
| `field_validators/` | ATTRIBUTE launch points (validate / init / action / listfilter) | 15 |
| `object_scripts/` | OBJECT launch points (init / add / save_before / save_after) | 10 |
| `cron_tasks/` | CRONTASK launch points | 7 |
| `escalation_actions/` | ACTION launch points invoked by Escalations | 2 |
| `workflow_actions/` | ACTION launch points invoked from Workflow nodes | 2 |
| `status_handlers/` | OBJECT validate-event handlers gating status transitions | 2 |
| `integration_scripts/` | All integration exits — PUBLISH / SUBSCRIBE / OBJECTSTRUCTURE; differentiated by filename prefix (`publish.*` / `sync.*` / `os.*`) | 30 |

## Domain index

If you're learning by domain rather than launch-point type:

### WORKORDER (10 scripts)
| Script | Purpose |
|---|---|
| `field_validators/workorder.description.action.py` | Trim + capitalize description |
| `field_validators/workorder.targstartdate.init.py` | Default target start date by priority |
| `field_validators/workorder.assetnum.action.py` | Cascade LOCATION/FAILURECODE/GLACCOUNT from ASSET |
| `object_scripts/workorder.obj.init.py` | UI-flag branching by WORKTYPE |
| `object_scripts/workorder.obj.add.py` | Default REPORTEDBY / WOPRIORITY / WORKTYPE |
| `object_scripts/workorder.obj.save.before.py` | Multi-rule pre-save validation hub |
| `object_scripts/workorder.obj.save.after.py` | Audit row to TMG_WO_AUDIT |
| `object_scripts/workorder.obj.complete.precondition.py` | Block COMP if open SAFETY/ISSUE worklog entries |
| `status_handlers/workorder.status.handler.py` | Allowed status transitions |
| `escalation_actions/workorder.action.escalateaging.py` | Bump priority on aging WO |
| `workflow_actions/workorder.action.notifyapprover.py` | Workflow approval notification |
| `cron_tasks/tmg_dailywoexpiry.cron.action.py` | Notify on WOs expiring within 7 days |
| `cron_tasks/tmg_autoclose_oldcomp.cron.action.py` | Auto-CLOSE WOs in COMP > 30 days |
| `cron_tasks/tmg_archiveoldrecords.cron.action.py` | Archive WOs closed > retention |
| `cron_tasks/tmg_emailnotifications.cron.action.py` | Daily WO digest email |
| `integration_scripts/publish.workorder.processout.py` | Filter + mask outbound WO publish |
| `integration_scripts/publish.workorder.eventfilter.py` | Suppress no-op WO publishes |
| `integration_scripts/publish.workorder.userexitout.py` | Enrich outbound WO with computed fields |
| `integration_scripts/publish.workorder.setuservalue.py` | Per-attribute outbound value transform |
| `integration_scripts/sync.workorder.processin.py` | Inbound WO main processing |
| `integration_scripts/sync.workorder.userexitin.py` | Pre-mapping inbound WO normalization |
| `integration_scripts/sync.workorder.userexitout.py` | Post-save audit row for inbound WO |
| `integration_scripts/os.mxapiwo.processin.py` | REST inbound WO authorization |
| `integration_scripts/os.mxapiwo.processout.py` | REST outbound WO derived fields |

### ASSET / LOCATIONS (7 scripts)
| Script | Purpose |
|---|---|
| `field_validators/asset.tmg_serialnum.init.py` | Toggle SERIALNUM read-only by ROTATING flag |
| `field_validators/asset.parent.validate.py` | Reject circular ASSET parent hierarchies |
| `field_validators/asset.location.action.py` | Write ASSETTRANS row on location change |
| `field_validators/locations.parent.action.py` | Cascade FAILURECODE / GLACCOUNT from parent |
| `field_validators/locations.parent.validate.py` | Reject circular LOCATION parents + cross-site links |
| `object_scripts/asset.obj.add.py` | Default custom TMG_ fields on new ASSET |
| `cron_tasks/tmg_warrantyexpiry.cron.action.py` | Flag assets within warranty-expiration window |
| `integration_scripts/publish.asset.processout.py` | Filter decommissioned + enrich with location GL |
| `integration_scripts/publish.asset.eventfilter.py` | Allowlist-driven ASSET event filter |
| `integration_scripts/sync.asset.processin.py` | Inbound ASSET serial uniqueness + location check |
| `integration_scripts/os.mxapiasset.processin.py` | REST inbound ASSET site-access auth |

### INVENTORY (8 scripts)
| Script | Purpose |
|---|---|
| `field_validators/inventory.curbal.validate.py` | Reject negative current balance |
| `field_validators/inventory.avgcost.validate.py` | Reject AVGCOST changes > 50% deviation |
| `field_validators/invuse.quantity.validate.py` | Block issue that would drop CURBAL below safety stock |
| `field_validators/item.itemnum.listfilter.py` | Restrict ITEM lookup to in-stock items at site |
| `object_scripts/inventory.obj.save.before.py` | Enforce REORDERPOINT≤MAXLEVEL, SAFETY≤REORDERPOINT |
| `object_scripts/inventory.obj.save.after.py` | Trigger reorder flag when CURBAL ≤ REORDERPOINT |
| `cron_tasks/tmg_inventoryreorder.cron.action.py` | Process reorder flags → create PRs |
| `cron_tasks/tmg_abcclassify.cron.action.py` | A/B/C inventory classification by 12-mo usage |

## Conventions

Every script in this catalog follows these rules — copy them into yours:

1. **File header** with Script Name, Launch Point Name + Type, Object/Field/Event, Active flag.
2. **Imports only what is used.** No wildcard imports.
3. **Implicit variables** (`mbo`, `mboset`, `irData`, `service`, `errorgroup`, `errormsg`) are documented per script with `# noqa: F821` when first referenced.
4. **One logging style per script** — either `MXLoggerFactory` or `service.log()`. Never both.
5. **`SqlFormat` for any user-supplied value in SQL.** Never string-concat.
6. **`try/finally`** around every MboSet open. Always close in finally.
7. **Never swallow exceptions** — log and re-raise, especially for `MXApplicationException`.
8. **`scriptConfig` block** at the bottom of every file with the launch-point definition.
9. **No `setValue()` during `INIT` events** — INIT is read-only setup. Defaults belong in `ADD` or `SAVE_BEFORE`.
10. **No manual transaction commits** — Maximo manages them.

## Naming

| Element | Pattern | Example |
|---|---|---|
| Filename | `[object].[field].[event].py` or `[object].obj.[event].py` | `workorder.obj.save.before.py` |
| Cron filename | `tmg_[name].cron.action.py` | `tmg_dailywoexpiry.cron.action.py` |
| Action filename | `[object].action.[name].py` | `workorder.action.escalateaging.py` |
| Status handler | `[object].status.handler.py` | `workorder.status.handler.py` |
| `autoscript` (DB) | `TMG_[OBJECT]_[EVENT]` (uppercase) | `TMG_WORKORDER_OBJ_SAVE_BEFORE` |
| Launch-point name | matches `autoscript` for object / field scripts | `TMG_WORKORDER_OBJ_SAVE_BEFORE` |

## Sample index

### `_utils/`
- **tmg_utils.py** — `close_safely`, `get_string_safe`, `get_int_safe`, `fetch_first`, `count_where`, etc.

### `field_validators/`
- **poline.unitcost.validate.py** — VALIDATE: numeric range
- **workorder.description.action.py** — ACTION: string normalization + `setValue`
- **asset.tmg_serialnum.init.py** — INIT: `setFieldFlag` only (no setValue)
- **item.itemnum.listfilter.py** — LISTFILTER with SqlFormat
- **inventory.curbal.validate.py** — VALIDATE with logging on failure
- **companies.tmg_taxid.validate.py** — VALIDATE with `java.util.regex.Pattern`
- **locations.parent.action.py** — ACTION with related-MBO cascade
- **person.tmg_email.validate.py** — VALIDATE with `service.log` style

### `object_scripts/`
- **workorder.obj.init.py** — INIT: setFieldFlag branching by WORKTYPE
- **workorder.obj.add.py** — ADD: default values via setValue
- **workorder.obj.save.before.py** — SAVE_BEFORE: multi-rule validation hub
- **workorder.obj.save.after.py** — SAVE_AFTER: audit-row write
- **asset.obj.add.py** — ADD: default custom fields (TMG_CRITICALITY, etc.)
- **po.obj.save.before.py** — SAVE_BEFORE: cross-MBO threshold check
- **inventory.obj.save.after.py** — SAVE_AFTER: trigger reorder flag
- **sr.obj.init.py** — INIT: setFieldFlag based on PERSON lookup, `service.log`

### `cron_tasks/`
- **tmg_dailywoexpiry.cron.action.py** — Scan & notify
- **tmg_inventoryreorder.cron.action.py** — Process flags, create PRs
- **tmg_archiveoldrecords.cron.action.py** — Retention + batched commits
- **tmg_emailnotifications.cron.action.py** — Group + dispatch digests

### `escalation_actions/`
- **workorder.action.escalateaging.py** — Bump priority on aging WO
- **pr.action.notifybuyer.py** — Notify buyer on aging PR

### `workflow_actions/`
- **workorder.action.notifyapprover.py** — Workflow-node notification
- **po.action.autoapprove.py** — Conditional auto-approval (`changeStatus`)

### `status_handlers/`
- **workorder.status.handler.py** — Allowed transition map
- **po.status.handler.py** — Transition map + POLINE precondition

### `integration_scripts/` (all integration exits, flat folder)

30 scripts covering every Maximo integration launch-point exit type, differentiated by filename prefix:
- `publish.*` — Publish Channel (outbound) — 12 scripts: processout, eventfilter, userexitout, setuservalue
- `sync.*` — Enterprise Service (inbound) — 12 scripts: processin, userexitin, userexitout
- `os.*` — Object Structure (REST/MIF) — 6 scripts: processin, processout, userexit

See `integration_scripts/README.md` for the full naming-convention table and per-script catalog.
| Block delete via cross-MBO precondition | sync.person.inbound |

## How to use these as templates

1. Pick the file whose pattern matches your task.
2. Copy it to a new filename per the naming convention.
3. Update `autoscript`, `launchPointName`, and the `scriptLaunchPoints` block.
4. Replace the business logic — keep the boilerplate (header, scriptConfig, try/finally).
5. Deploy via the Postman collections in `UTILITIES/deployment/`.

## Related documentation

- `PROJECT/conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md` — authoritative coding rules
- `PROJECT/docs/patterns/` — pattern reference (LAUNCH_POINTS, SCRIPT_PATTERNS, ERROR_HANDLING, NAMING_CONVENTIONS)
- `PROJECT/conversion-catalog/templates/` — bare templates with placeholder logic (28 variants)
