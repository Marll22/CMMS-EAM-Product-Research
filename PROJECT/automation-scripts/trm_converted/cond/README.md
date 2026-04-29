# Condition Monitoring (MEASUREPOINT/MEASUREMENT) Automation Scripts

> **Source TRM File:** cond_rules.xml  
> **Folder:** automation-scripts/trm_converted/cond/  
> **Priority:** 🟢 LOW  
> **Status:** ✅ Complete (4/4 Convertible Rules)

## Summary

| Category | Count | Status |
|----------|-------|--------|
| **Convertible Rules** | 4 | ✅ 4 Converted (100%) |
| **UI-Only Rules** | 2 | ⏭️ Not Implemented |
| **Disabled Rules** | 1 | ⏭️ Not Implemented |
| **Total Scripts Created** | 4 | Object: 2, Attribute: 1 |

---

## Converted Scripts

### Object Launch Point Scripts

| Script | Object | Event | Rule ID | Description | Status |
|--------|--------|-------|---------|-------------|--------|
| `measurepoint.obj.init.py` | MEASUREPOINT | OnInit | 0431507270127209532 | Load fields from ASSETMETER/LOCATIONMETER tables | ✅ |
| `measurepoint.obj.save.py` | MEASUREPOINT | OnSave | 0431605485347425922 | Convert tildes in notes and other fields | ✅ |
| `measurement.obj.init.py` | MEASUREMENT | OnInit | 0431944308016890954 | OPROUNDS readonly logic based on status | ✅ |

### Attribute Launch Point Scripts

| Script | Object | Attribute | Event | Rule ID | Description | Status |
|--------|--------|-----------|-------|---------|-------------|--------|
| `measurepoint.tmg_sequence.validate.py` | MEASUREPOINT | tmg_sequence, tmg_source, tmg_servicein, tmg_serviceout, tmg_turngear | OnValidate | 0431513760618460849 | Validate custom fields before save | ✅ |

---

## Rules Not Converted (UI-Only - Not Implemented)

These rules are UI presentation controls and cannot be converted to server-side automation scripts.

### Hidden Controls/Tabs

| Rule ID | Object | Element | Type | Alternative Implementation |
|---------|--------|---------|------|---------------------------|
| ❌ 0431868715606751947 | MEASUREPOINT | newmaxlsMP_tab | Tab | Sigoption - Hide MAXLS tab based on organization |
| ❌ 0431946546309346846 | MEASUREMENT | main_meas_table_1_wonum, main_meas_table_1_remarks | Controls | Sigoption - Hide controls based on measurement type |

### Disabled Rules

| Rule ID | Object | Event | Description | Status |
|---------|--------|-------|-------------|--------|
| ⏭️ 0431523543555440909 | MEASUREPOINT | OnCreate | Disabled (commented out code) | Not Applicable |

---

## File Statistics

- **TRM File Lines:** 125
- **Total Rules Analyzed:** 7
- **Convertible Events:** 4 (100% converted)
- **UI-Only/Not Convertible:** 3

---

**UI-only rules (Hidden) are not implemented in scripts and require alternative implementations in Sigoption or Application Designer.**

---

## Legend
- ✅ = Script implemented and reviewed
- ❌ = Not implemented (none for this folder)

---

For details, see [AUTOMATION_SCRIPT_INVENTORY.md](../../Knowledge-base/TRM/AUTOMATION_SCRIPT_INVENTORY.md)
