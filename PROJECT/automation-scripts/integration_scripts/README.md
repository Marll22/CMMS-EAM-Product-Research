# TMG Integration Scripts — Sample Catalog

30 generic, reference-quality IBM Maximo MAS 9 Jython integration scripts —
flat folder, naming-convention differentiated. Every Maximo integration
launch-point exit type is represented across stock objects (WORKORDER,
ASSET, PO, INVOICE, ITEM, INVENTORY, PERSON, LABOR, METER, SR).

## Naming convention

```
<prefix>.<object>.<exit-type>.py
```

| Prefix | Launch point type | Direction |
|---|---|---|
| `publish.` | Publish Channel | Outbound |
| `sync.` | Enterprise Service / Subscribe | Inbound |
| `os.` | Object Structure (REST/MIF) | Either |

| Exit-type suffix | Where it runs | Used by |
|---|---|---|
| `processout` | Main outbound processing — most flexible | `publish.` |
| `userexitout` | After MBO → message structure, before queue | `publish.`, `sync.` |
| `setuservalue` | Per-attribute transform during outbound serialization | `publish.` |
| `eventfilter` | Decide whether event triggers a publish | `publish.` |
| `processin` | Main inbound processing — most flexible | `sync.`, `os.` |
| `userexitin` | Pre-mapping payload normalization | `sync.` |
| `userexitout` | Post-save side-effects (audit, notify) | `sync.` |
| `userexit` | Bidirectional OS user exit (script branches on direction) | `os.` |

## Catalog (30 scripts)

### Publish Channel — Outbound (12)

| File | Exit | Pattern demonstrated |
|---|---|---|
| `publish.workorder.processout.py` | PROCESSOUT | Filter by status; mask LEAD field; setStop |
| `publish.workorder.eventfilter.py` | EVENTFILTER | Suppress publish on non-meaningful field changes / WAPPR |
| `publish.workorder.userexitout.py` | USEREXITOUT | Enrich payload with computed labor totals + child-task flag |
| `publish.workorder.setuservalue.py` | SETUSERVALUE | Per-attribute transform: ISO dates, code translation, redaction |
| `publish.asset.processout.py` | PROCESSOUT | Skip decommissioned; enrich with location GL via cross-MBO lookup |
| `publish.asset.eventfilter.py` | EVENTFILTER | Allowlist of meaningful fields (STATUS/LOCATION/PARENT/...) |
| `publish.po.processout.py` | PROCESSOUT | Status gating + skip internal vendors + redact payment terms |
| `publish.po.eventfilter.py` | EVENTFILTER | Only publish on lifecycle status transitions |
| `publish.invoice.processout.py` | PROCESSOUT | Status gate + redact banking fields (BANKACCT/ROUTINGNUM) |
| `publish.item.processout.py` | PROCESSOUT | Skip obsolete/internal-only; uppercase ITEMNUM; add display name |
| `publish.inventory.processout.py` | PROCESSOUT | Skip empty balances; round EA units; add stockout flag |
| `publish.person.processout.py` | PROCESSOUT | Privacy redaction (SSN/DOB/home phone); lowercase email |

### Enterprise Service — Inbound (12)

| File | Exit | Pattern demonstrated |
|---|---|---|
| `sync.workorder.processin.py` | PROCESSIN | Default REPORTDATE; allowlist STATUS; auto-resolve SITEID |
| `sync.workorder.userexitin.py` | USEREXITIN | Pre-mapping: external worktype-code → Maximo code translation |
| `sync.workorder.userexitout.py` | USEREXITOUT | Post-save audit row to TMG_INBOUND_AUDIT |
| `sync.asset.processin.py` | PROCESSIN | Serial-number uniqueness; LOCATION existence check |
| `sync.po.processin.py` | PROCESSIN | Vendor-disabled rejection; auto-BUYER lookup; default ORDERDATE |
| `sync.invoice.processin.py` | PROCESSIN | Vendor existence; compute pretax total from INVOICELINE |
| `sync.person.processin.py` | PROCESSIN | Block DELETE when open WORKORDERs exist; lowercase email |
| `sync.item.processin.py` | PROCESSIN | Keyword-based COMMODITY auto-classification |
| `sync.inventory.processin.py` | PROCESSIN | Physical-count variance → INVADJUSTMENT row |
| `sync.labor.processin.py` | PROCESSIN | HR status sync (ACTIVE/INACTIVE); refresh CRAFT/SKILLLEVEL |
| `sync.meter.processin.py` | PROCESSIN | Out-of-tolerance flagging vs prior reading (no rejection) |
| `sync.sr.processin.py` | PROCESSIN | Keyword-based CLASSSTRUCTUREID + INTERNALPRIORITY assignment |

### Object Structure — REST/MIF (6)

| File | Exit | Pattern demonstrated |
|---|---|---|
| `os.mxapiwo.processin.py` | PROCESSIN | Auth: external IP cannot fast-track; stamp TMG_API_CREATED |
| `os.mxapiwo.processout.py` | PROCESSOUT | Add derived TMG_AGE_DAYS to REST response |
| `os.mxapiasset.processin.py` | PROCESSIN | Site-access authorization via TMG_SITE_ACCESS table |
| `os.mxapiitem.processin.py` | PROCESSIN | Normalize ITEMNUM (uppercase + length cap); reject duplicate UPC |
| `os.mxapiperson.userexit.py` | USEREXIT | Direction-aware: lowercase email IN, redact SSN OUT |
| `os.mxapipo.processout.py` | PROCESSOUT | Redact financial fields; add TMG_LINE_COUNT child-aggregate |

## Implicit variables by exit type

| Variable | PUBLISH | SUBSCRIBE | OBJECTSTRUCTURE | Notes |
|---|---|---|---|---|
| `mbo` | ✓ | ✓ | ✓ | Current row |
| `mboset` | ✓ | ✓ | ✓ | Containing set |
| `irData` | ✓ | ✓ | ✓ | Integration record data — `setAsString`, `setStop`, `getCurrentData`, `isProcessInBound` |
| `attrName` | setuservalue only | — | — | Attribute name being processed |
| `userValue` | setuservalue only | — | — | Current value to transform |
| `service` | ✓ | ✓ | ✓ | Script service (alt logging) |
| `errorgroup` / `errormsg` | ✓ | ✓ | ✓ | For raising MXApplicationException |

## Design notes

- **All scripts use `MXApplicationException("tmg", "<key>")`** — keys map to `tmg` message group entries that you'll define in your Maximo Database Configuration → Messages app.
- **Every MboSet has `try/finally` close** — even when the result is empty.
- **`SqlFormat` is used everywhere user values touch SQL** — never string concatenation.
- **`irData.setStop(True)`** is the conventional way to suppress an outbound message; it works the same way in publish channels and event filters.
- **Event filters can't actually return a value in older Maximo runtimes** — these scripts set `eventResponse` if available and fall back to `irData.setStop` so they work across MAS 9 patch levels.
- **OS user exits run for both directions** — branch on `irData.isProcessInBound()` to handle in vs out.

## Sister catalog

For non-integration scripts (field validators, object scripts, cron tasks,
escalations, workflow actions, status handlers), see the parent
`automation-scripts/README.md` and the other category folders.
