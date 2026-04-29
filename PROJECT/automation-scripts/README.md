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
| `field_validators/` | ATTRIBUTE launch points (validate / init / action / listfilter) | 8 |
| `object_scripts/` | OBJECT launch points (init / add / save_before / save_after) | 8 |
| `cron_tasks/` | CRONTASK launch points | 4 |
| `escalation_actions/` | ACTION launch points invoked by Escalations | 2 |
| `workflow_actions/` | ACTION launch points invoked from Workflow nodes | 2 |
| `status_handlers/` | OBJECT validate-event handlers gating status transitions | 2 |
| `publish_channels/` | Outbound integration — PUBLISH channel user-exit scripts | 2 |
| `enterprise_services/` | Inbound integration — SUBSCRIBE / enterprise service exits | 2 |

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

### `publish_channels/` (outbound integration)
- **publish.workorder.outbound.py** — Filter (skip CAN/WAPPR), mask LEAD field, `irData.setStop`
- **publish.asset.outbound.py** — Filter decommissioned, enrich with location GL via cross-MBO lookup

### `enterprise_services/` (inbound integration)
- **sync.invoice.inbound.py** — Validate vendor exists, compute pretax total from INVOICELINE
- **sync.person.inbound.py** — Normalize email; block DELETE when open WORKORDERs exist

## Integration patterns demonstrated

| Pattern | Where |
|---|---|
| Skip an outbound message (`irData.setStop(True)`) | publish.workorder.outbound, publish.asset.outbound |
| Mask outbound field (`irData.setAsString`) | publish.workorder.outbound |
| Enrich outbound message via cross-MBO lookup | publish.asset.outbound |
| Reject inbound via `MXApplicationException` | sync.invoice.inbound |
| Compute defaults from child rows on inbound | sync.invoice.inbound |
| Branch on inbound action code (Add/Change/Delete) | sync.person.inbound |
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
