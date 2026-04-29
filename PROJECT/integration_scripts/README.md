# TMG Integration Scripts — Sample Catalog

Sample IBM Maximo MAS 9 integration scripts: publish-channel exits and
enterprise-service (subscribe) exits. Each script is a self-contained Jython
file demonstrating the user-exit pattern for a different integration shape.

## Layout

| Folder | Pattern | Sample count |
|---|---|---|
| `publish_channels/` | Outbound — runs as Maximo publishes a record to an external system | 2 |
| `enterprise_services/` | Inbound — runs as an external system pushes a record into Maximo | 2 |

## Sample index

### `publish_channels/`
- **publish.workorder.outbound.py** — Filter (skip CAN/WAPPR), mask LEAD field
- **publish.asset.outbound.py** — Filter decommissioned, enrich with location GL

### `enterprise_services/`
- **sync.invoice.inbound.py** — Validate vendor exists, compute pretax total
- **sync.person.inbound.py** — Normalize email; block DELETE when open WOs exist

## Patterns demonstrated

| Pattern | Where |
|---|---|
| Skip the message via `irData.setStop(True)` | publish.workorder.outbound, publish.asset.outbound |
| Mask outbound field via `irData.setAsString` | publish.workorder.outbound |
| Enrich outbound message via cross-MBO lookup | publish.asset.outbound |
| Reject inbound via `MXApplicationException` | sync.invoice.inbound |
| Compute defaults from child rows on inbound | sync.invoice.inbound |
| Branch on inbound action code (Add/Change/Delete) | sync.person.inbound |
| Block delete via cross-MBO precondition | sync.person.inbound |

## Conventions

All integration scripts follow the same TMG coding standards as object/field
scripts (see `PROJECT/conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md`):

- `MboSet` close in `finally`
- `SqlFormat` for any user-supplied SQL value
- One logging style per script
- `scriptConfig` block at the bottom

## Launch-point types

| Type | Use for |
|---|---|
| `PUBLISH` | Outbound publish-channel exits (processing, user-exit) |
| `SUBSCRIBE` | Inbound enterprise-service exits (processing, user-exit) |

## How to use these as templates

1. Copy the script that matches your direction (in/out) and shape (filter, enrich, validate).
2. Rename `autoscript` and `launchPointName` to match your channel/service.
3. Update the `publishChannel` or `enterpriseService` field in `scriptLaunchPoints`.
4. Replace the business logic.
5. Deploy via REST or Postman.
