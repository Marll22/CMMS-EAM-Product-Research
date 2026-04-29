# Maximo Automation Scripts: desktopreq (TRM)

> **Source TRM File:** desktopreq_rules.xml  
> **Folder:** automation-scripts/trm_converted/desktopreq/  
> **Priority:** 🟢 LOW (Complex)  
> **Status:** ✅ Complete (13/13 Convertible Rules)

## Summary

| Category | Count | Status |
|----------|-------|--------|
| **Convertible Rules** | 13 | ✅ 13 Converted (100%) |
| **UI-Only Rules** | 5 | ⏭️ Not Implemented |
| **Total Scripts Created** | 13 | Object: 4, Attribute: 9 |

---

## Converted Scripts

### Object Launch Point Scripts (MR/MRLINE)

| Script | Object | Event | Rule ID | Description | Status |
|--------|--------|-------|---------|-------------|--------|
| `mr.obj.init.py` | MR | OnInit | 0424771708473597452 | Initialize MR record with defaults and security permissions | ✅ |
| `mr.obj.add.py` | MR | OnCreate | 0424771708472035980 | Set initial values on MR creation | ✅ |
| `mr.obj.save.py` | MR | OnSave | 0424771708475977240 | Execute business logic before saving MR | ✅ |
| `mr.obj.statuschange.py` | MR | OnStatusChange | 0424771708474994113 | Handle MR status change workflows | ✅ |
| `mrline.obj.init.py` | MRLINE | OnInit | 0424771708510265024 | Initialize MRLINE record with defaults | ✅ |
| `mrline.obj.add.py` | MRLINE | OnCreate | 0424771708510597060 | Set initial values on MRLINE creation | ✅ |

### Attribute Launch Point Scripts (MR)

| Script | Object | Attribute | Event | Rule ID | Description | Status |
|--------|--------|-----------|-------|---------|-------------|--------|
| `mr.wonum.validate.py` | MR | wonum | OnValidate | 0424771708500216426 | Validate work order number exists and is valid | ✅ |
| `mr.gldebitacct.validate.py` | MR | gldebitacct | OnValidate | 020083642454752400 | Validate general ledger debit account | ✅ |
| `mr.tmg_delmethod.action.py` | MR | tmg_delmethod | OnChange | 0424771708499561713 | Handle delivery method change logic | ✅ |

### Attribute Launch Point Scripts (MRLINE)

| Script | Object | Attribute | Event | Rule ID | Description | Status |
|--------|--------|-----------|-------|---------|-------------|--------|
| `mrline.storeloc.validate.py` | MRLINE | storeloc | OnValidate | 0424771708497080503 | Validate store location is valid | ✅ |
| `mrline.storeloc.aftervalidate.py` | MRLINE | storeloc | AfterValidate | 0424771708498712608 | Execute logic after storeloc validation | ✅ |
| `mrline.tmg_mfgpartnum.action.py` | MRLINE | tmg_mfgpartnum | OnChange | 0424771708505042711 | Handle manufacturing part number change | ✅ |
| `mrline.manufacturer.action.py` | MRLINE | manufacturer | OnChange | 0424771708513042651 | Handle manufacturer change logic | ✅ |

---

## Rules Not Converted (UI-Only - Not Implemented)

These rules are UI presentation controls and cannot be converted to server-side automation scripts.

### ValueList Rules

| Rule ID | Object | Field | Type | Alternative Implementation |
|---------|--------|-------|------|---------------------------|
| ❌ 0424771708505634036 | MRLINE | tmg_mfgpartnum | ValueList | Data Restrictions - Filter by part type |
| ❌ 0424771708511992514 | MRLINE | linetype | ValueList | Data Restrictions - Filter by MR type |

### ReadOnly Rules

| Rule ID | Object | Field | Condition | Alternative Implementation |
|---------|--------|-------|-----------|---------------------------|
| ❌ 0424771708502188415 | MRLINE | itemnum | Conditional | Conditional UI Expression |
| ❌ 0424771708512346584 | MRLINE | description | Conditional | Conditional UI Expression |

---

## File Statistics

- **TRM File Lines:** 1343
- **Total Rules Analyzed:** 18
- **Convertible Events:** 13 (100% converted)
- **UI-Only/Not Convertible:** 5

---

**For complete details, see [AUTOMATION_SCRIPT_INVENTORY.md](../../Knowledge-base/TRM/AUTOMATION_SCRIPT_INVENTORY.md)**
