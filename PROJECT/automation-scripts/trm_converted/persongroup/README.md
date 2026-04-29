# Person Group Automation Scripts

> **Source TRM File:** persongroup_rules.xml  
> **Folder:** automation-scripts/trm_converted/persongroup/  
> **Priority:** 🟢 LOW  
> **Status:** ✅ Complete (4/4 Convertible Rules)

## Summary

| Category | Count | Status |
|----------|-------|--------|
| **Convertible Rules** | 4 | ✅ 4 Converted (100%) |
| **UI-Only Rules** | 2 | ⏭️ Not Implemented |
| **Total Scripts Created** | 4 | Object: 4 |

---

## Converted Scripts

### Object Launch Point Scripts

| Script | Object | Event | Rule ID | Description | Status |
|--------|--------|-------|---------|-------------|--------|
| `persongroup.obj.init.py` | PERSONGROUP | OnInit | 04243447063014911709 | Initialize PERSONGROUP record with readonly/edit logic | ✅ |
| `persongroupteam.obj.init.py` | PERSONGROUPTEAM | OnInit | 04243447063016452654 | Initialize PERSONGROUPTEAM with security/readonly logic | ✅ |
| `persongroupteam.obj.add.py` | PERSONGROUPTEAM | OnCreate | 04243447063017148118 | Set sequence on PERSONGROUPTEAM creation | ✅ |
| `persongroupteam.obj.commit.py` | PERSONGROUPTEAM | OnCommit | 0424282516386784559 | Execute logic after PERSONGROUPTEAM commit (sequence cache cleanup) | ✅ |

---

## Rules Not Converted (UI-Only - Not Implemented)

These rules are UI presentation controls and cannot be converted to server-side automation scripts.

### Hidden Controls/Tabs

| Rule ID | Object | Element | Type | Alternative Implementation |
|---------|--------|---------|------|---------------------------|
| ❌ 0424284219136287571 | PERSONGROUP | main_person_table_2_1, main_alternates_table_2_1 | Controls | Sigoption or Conditional UI Expression |
| ❌ 044496086667585512 | PERSONGROUP | maxlsPGT_tab | Tab | Sigoption - Hide MAXLS tab |

---

## File Statistics

- **TRM File Lines:** 170
- **Total Rules Analyzed:** 6
- **Convertible Events:** 4 (100% converted)
- **UI-Only/Not Convertible:** 2

---

**UI-only rules (Hidden) are not implemented in scripts and require alternative implementations in Sigoption or Application Designer.**

---

## Legend
- ✅ = Script implemented and reviewed
- ❌ = Not implemented (none for this folder)

---

For details, see [AUTOMATION_SCRIPT_INVENTORY.md](../../Knowledge-base/TRM/AUTOMATION_SCRIPT_INVENTORY.md)
