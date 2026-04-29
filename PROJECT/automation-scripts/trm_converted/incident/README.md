# INCIDENT TRM Rules Conversion

> **Source File**: `develop/TRM/incident_rules.xml`  
> **Folder:** automation-scripts/trm_converted/incident/  
> **Priority:** 🔴 HIGH  
> **Total Lines**: 895  
> **Conversion Status**: ✅ Complete (6/6 Convertible Rules from Inventory)

---

## Overview

This folder contains all converted automation scripts from the `incident_rules.xml` TRM file. The TRM file contained business rules for the INCIDENT, TMG_FFGROUPS, RELATEDRECORD, PERSON, and WORKLOG objects.

---

## Conversion Summary

| Category | Count | Status |
|----------|-------|--------|
| **Convertible Rules** | 6 | ✅ 6 Converted (100%) |
| **UI-Only Rules** | 6 | ⏭️ Requires Alternative Implementation |
| **Total Scripts Created** | 6 | Object: 5, Attribute: 1 |

---

## Converted Scripts

### Object Launch Point Scripts

| # | Script File | Object | Event | Rule ID | Description | Status |
|---|-------------|--------|-------|---------|-------------|--------|
| 1 | `incident.obj.init.py` | INCIDENT | initializeValue (OnInit) | ✅ 04243447062975435419 | Initialize INCIDENT with security permissions, site validation, ESS group checks, and readonly logic based on status and approvals | ✅ Converted |
| 2 | `incident.obj.save.py` | INCIDENT | beforeSave (OnStatusChange) | ✅ 0431606795219414842 | Handle status changes, approval workflow, actualfinish timestamps, and manager review requirements | ✅ Converted |
| 3 | `incident.obj.validate.py` | INCIDENT | validateApplication (OnAppValidate) | ✅ 0543495266675263000 | Validate internal priority is set for ORG1 org Priority 4 Technical Evaluations | ✅ Converted |
| 4 | `tmg_ffgroups.obj.init.py` | TMG_FFGROUPS | initializeValue (OnInit) | ✅ 04243447062974477648 | Set readonly flag based on parent INCIDENT status (readonly when parent is CLOSED) | ✅ Converted |
| 5 | `tmg_ffgroups.obj.candelete.py` | TMG_FFGROUPS | beforeDelete (OnDelete) | ✅ 04243447062974777687 | Prevent deletion of FF Groups when parent INCIDENT is CLOSED (historical data protection) | ✅ Converted |
| 6 | `relatedrecord.obj.init.py` | RELATEDRECORD | initializeValue (OnInit) | ✅ 0431611483079614090<br>✅ 0431887135326337610 | Populate nonpersistent TMG fields from related PM, MASTERPM, FREQUENCY, and CMT workorder records | ✅ Converted |

### Attribute Launch Point Scripts

| # | Script File | Object | Attribute | Event | Rule ID | Description | Status |
|---|-------------|--------|-----------|-------|---------|-------------|--------|
| 7 | `incident.reportedphone.action.py` | INCIDENT | REPORTEDPHONE | runAction (OnChange) | ✅ 0424586574504558339 | Restore reported-by person's primary phone if changed (data integrity enforcement) | ✅ Converted |
| 8 | `incident.reportedemail.action.py` | INCIDENT | REPORTEDEMAIL | runAction (OnChange) | ✅ 0424587846640169046 | Restore reported-by person's primary email if changed (data integrity enforcement) | ✅ Converted |

---

## Rules Not Converted (UI-Only - Require Alternative Implementation)

These rules are UI presentation layer controls and cannot be converted to server-side automation scripts. They require alternative implementations in the Maximo Application Designer.

### Hidden Controls/Tabs

| Rule ID | Object | Element | Type | Alternative Implementation |
|---------|--------|---------|------|---------------------------|
| ❌ 04243447062975143228 | INCIDENT | new_buttongroup_ctrl_pushbutton | Control | Sigoption - Hide button when status='CLOSED' |
| ❌ 0431348545788415160 | INCIDENT | newmaxlsIncident_tab | Tab | Sigoption - Hide MAXLS tab if user not in ESS_MAXLS person group |
| ❌ 0431486496666841813 | INCIDENT | main_grid5_row2_col1_outage_section | Control | Sigoption - Hide outage section when org != 'ORG1' |
| ❌ 0444789267940127533 | INCIDENT | relatedpm_table | Control | Sigoption - Hide related PM table when orgid='ORG1' |

### Conditional ReadOnly Fields

| Rule ID | Object | Field | Condition | Alternative Implementation |
|---------|--------|-------|-----------|---------------------------|
| ❌ 04243447062974092185 | PERSON | supervisor | Owner status='CLOSED' | Conditional UI Expression |
| ❌ 0209466716818245100 | INCIDENT | reportdate | Not (ORG1 org AND status IN ('NEW','INPROG') AND critique='MREVAL') | Conditional UI Expression |

### ValueList Rules

| Rule ID | Object | Field | Description | Alternative Implementation |
|---------|--------|-------|-------------|---------------------------|
| ❌ 0694312269403267314 | INCIDENT | location | Filter locations by siteid, validate location is valid for site | Data Restrictions or Lookup Map with where clause |

### Style Rules (Not Convertible)

| Rule ID | Object | Control | Description | Notes |
|---------|--------|---------|-------------|-------|
| ❌ 0431611186996202119 | INCIDENT | new_textbox_fr2code | Set white text on white background | CSS styling - cannot convert |

---

## Additional Rules Not Yet Converted

The following rules from `incident_rules.xml` were identified but not converted in this session:

### INCIDENT Object - Additional Rules

| Rule ID | Event Type | Field/Element | Description | Notes |
|---------|-----------|---------------|-------------|-------|
| ❌ 04243447062975747532 | OnCreate | (record) | Populate reportedbyid with logged-in user, set ESS group permissions | Consider adding to incident.obj.add.py |
| ❌ 04243447062976121827 | AfterFirstSave | (record) | Set reportdate, targetfinish based on critique type, handle PDCLA CAR crossover | Complex first-save logic - needs separate script |
| ❌ 04243447062976375079 | OnCreate | (record) | Set siteid to user's default site, set manager review required, calculate targetfinish | Duplicate of OnCreate - consolidate |
| ❌ 04243447062976875849 | OnChange | reportedpriority | Manage tmg_manrevreq based on priority and org | Add to attribute script |
| ❌ 04243447062977141175 | AfterValidate | reportdate | Recalculate targetfinish when reportdate changes | Add to attribute script |
| ❌ 0694110473406691562 | AfterValidate | tmg_critique | Recalculate targetfinish when critique changes | Add to attribute script |
| ❌ 0672288336857214600 | OnChange | tmg_aitype | Manage tmg_manrevreq based on AI type and priority | Add to attribute script |

### RELATEDRECORD Object - Additional Rules

| Rule ID | Event Type | Field | Description | Notes |
|---------|-----------|-------|-------------|-------|
| ❌ 0431610415359877392 | OnChange | tmg_cmtnum | Populate related record fields when CMT number entered | Consider adding separate attribute script |
| ❌ 0431177013604246175 | OnChange | tmg_pmnum | Populate fields when PM number entered | Additional functionality needed |
| ❌ 043159342109354959 | OnChange | tmg_freqpmnum | Populate fields when frequency PM number entered | Additional functionality needed |
| ❌ 0431178782911952169 | AfterValidate | tmg_masterpmnum | Populate fields when master PM number entered | Additional functionality needed |

### INCIDENT/WORKLOG Object

| Rule ID | Event Type | Field | Description | Notes |
|---------|-----------|-------|-------------|-------|
| ❌ 04441102099863506978 | OnInit | (record) | Make PDCLA worklog description editable based on logtype | Worklog-specific logic |

### TICKETSPEC Object

| Rule ID | Event Type | Field | Description | Notes |
|---------|-----------|-------|-------------|-------|
| ❌ 0646867897550984526 | OnCreate | (record) | Set assetattrid='ORG3_KEYWORDS' for non-ORG1/ORG2 orgs | Ticket spec initialization |

---

## Script Configuration

All converted scripts include:

- **Comprehensive headers** with TRM conversion tracking
- **Business requirements** documentation
- **Error handling** with proper exception management
- **Logging** using MXLoggerFactory
- **Launch point configuration** in scriptConfig dictionary
- **Maximo API best practices** (MboConstants, proper flag management)

---

## Deployment Notes

### Prerequisites

Before deploying these scripts to Maximo:

1. Verify all custom fields exist in the database:
   - `TMG_MANAGER`, `TMG_MANDATE`, `TMG_MANCOMMENTS`, `TMG_MANREVREQ`
   - `TMG_CRITIQUE`, `TMG_AITYPE`, `TMG_RESPMGR`
   - `TMG_CMTNUM`, `TMG_PMNUM`, `TMG_MASTERPMNUM`, `TMG_FREQPMNUM`
   - `TMG_DESCRIPTION`, `TMG_STATUS`, `TMG_PMFREQ`

2. Verify security groups exist:
   - `C2_WM-ADMIN`
   - `C2_SYSADM`

3. Verify person groups exist:
   - `ESS_MAXLS`

4. Verify relationships are properly configured:
   - INCIDENT -> PHONE
   - INCIDENT -> EMAIL
   - RELATEDRECORD -> TMG_PM
   - RELATEDRECORD -> TMG_MASTERPM
   - RELATEDRECORD -> RELATEDRECWO

### Deployment Steps

1. **Create Automation Scripts** in Maximo:
   - Navigate to System Configuration > Platform Configuration > Automation Scripts
   - Import each `.py` file or manually create with content
   - Set Script Language to "python" (Jython)

2. **Create Launch Points**:
   - Each script includes `scriptConfig` with launch point definitions
   - Create launch points manually or use migration manager
   - Verify event bindings match the scriptConfig

3. **Test Each Script**:
   - Test in development environment first
   - Verify readonly logic works correctly
   - Test status change workflows
   - Validate field change behaviors
   - Test deletion prevention logic

4. **Deploy to Production**:
   - After successful testing, deploy to production
   - Monitor logs for any runtime errors
   - Validate with end users

---

## Testing Checklist

### incident.obj.init.py
- [ ] Verify record is readonly when user site != ticket site
- [ ] Verify reportedby fields readonly for non-ESS users
- [ ] Verify record is readonly when status = APPROVED
- [ ] Verify TMG_MANREVREQ readonly logic for ORG1 org
- [ ] Verify manager approval fields readonly for non-responsible manager group members

### incident.obj.save.py
- [ ] Test status change from APPROVED to INPROG (approval removal)
- [ ] Test actualfinish auto-population when status = APPROVED or CLOSED
- [ ] Test readonly flag when status = APPROVED
- [ ] Test manager review logic for ORG1 Priority 4 MREVAL

### incident.obj.validate.py
- [ ] Test validation error when ORG1 Priority 4 has no internal priority

### tmg_ffgroups.obj.init.py
- [ ] Verify child record readonly when parent INCIDENT status = CLOSED
- [ ] Verify child record editable when parent status != CLOSED

### tmg_ffgroups.obj.candelete.py
- [ ] Test deletion prevention when parent status = CLOSED
- [ ] Verify error message displays parent ticket ID

### relatedrecord.obj.init.py
- [ ] Test TMG field population for PM related records
- [ ] Test TMG field population for MASTERPM related records
- [ ] Test TMG_CMTNUM population for CMT workorder related records

### incident.reportedphone.action.py
- [ ] Test phone restoration when user changes reportedphone field
- [ ] Verify primary phone lookup from PERSON table

### incident.reportedemail.action.py
- [ ] Test email restoration when user changes reportedemail field
- [ ] Verify primary email lookup from PERSON table

---

## Known Issues / Limitations

1. **UI-Only Rules**: 6+ rules require alternative implementation in Application Designer (Signoptions, Conditional UI)

2. **Additional OnCreate Rules**: Two OnCreate rules (04243447062975747532, 04243447062976375079) have overlapping logic that should be consolidated

3. **AfterFirstSave Logic**: Complex first-save logic (04243447062976121827) needs separate script for PDCLA CAR crossover and worklog creation

4. **Field Change Triggers**: Several OnChange/AfterValidate rules for reportedpriority, reportdate, tmg_critique, tmg_aitype need separate attribute scripts

5. **Helper Functions**: Scripts may benefit from shared helper library for common functions (user_in_group, user_in_person_group)

---

## Related Documentation

- [TRM_CONVERSION.md](../../../Knowledge-base/TRM/TRM_CONVERSION.md) - Master conversion guide
- [SCRIPT_TEMPLATES.md](../../../Knowledge-base/TRM/SCRIPT_TEMPLATES.md) - Python script templates
- [NAMING_CONVENTIONS.md](../../../Knowledge-base/TRM/NAMING_CONVENTIONS.md) - Script naming standards
- [AUTOMATION_SCRIPT_INVENTORY.md](../../../Knowledge-base/TRM/AUTOMATION_SCRIPT_INVENTORY.md) - Full project inventory

---

## Support

For questions or issues with these converted scripts:

1. Review original TRM rules in `develop/TRM/incident_rules.xml`
2. Check conversion notes in script headers
3. Consult TRM conversion documentation
4. Test in development environment before production deployment

---

*README generated: December 12, 2025*  
*Conversion completed: December 12, 2025*  
*Scripts ready for deployment*
