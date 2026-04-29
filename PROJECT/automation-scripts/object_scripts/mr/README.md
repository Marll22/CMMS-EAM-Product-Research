# MR (Material Requisition) Module

## Overview

The MR module handles Material Requisition business logic, including deletion validation, GL account verification, and complex approval workflows with Issue Logic integration.

## Business Purpose

Material Requisitions (MRs) are requests for materials/services that generate Purchase Requisitions (PRs). This module ensures:
- Proper validation before MR deletion
- Complete GL account information
- Issue Logic evaluation for inventory approvals
- Seamless data flow from MR to PR

## Scripts

### 1. mr.obj.candelete.py
**Purpose**: Validate MR can be deleted based on PR status

**Launch Point**: Object (DELETE event)

**Business Rules**:
- Check all associated Purchase Requisitions
- Only allow deletion if ALL PRs are cancelled (CAN status)
- Prevent data integrity issues with active purchasing documents

**Error Messages**:
- Cannot delete MR with active PRs (lists PR numbers)

**Dependencies**: PR object

---

### 2. mr.obj.appvalidate.py
**Purpose**: Validate GL account completeness before saving

**Launch Point**: Object (SAVE event)

**Business Rules** (TR22218):
- Get MAXVARS.GLQUESTION placeholder character (typically '?')
- Check all MRLINE.GLDEBITACCT fields for placeholders
- Build error message listing affected line numbers
- Skip validation for WO close operations (CC5038110-1):
  - PLUSWOTR application
  - WOTRACK application
  - PLUSVWO application

**Error Messages**:
- GL Debit Account incomplete for lines: [list]

**TR/CC References**:
- TR22218: GL account validation requirement
- CC5038110-1: Skip validation for WO close

**Dependencies**: MRLINE, MAXVARS service

---

### 3. mr.action.approvemr.py
**Purpose**: Approve MR with Issue Logic processing and PR field copying

**Launch Point**: Action (APPROVEMR)

**Business Rules** (SC-4/5.1 Issue Logic with 2nd Amendment):

#### Issue Logic Qualification (checkIssueLogicCall):
- Only for ORG1 organization
- Only if site has TMG_ISLOGICSTATE flag enabled
- Part of controlled rollout

#### Issue Logic Execution (callIssueLogic):
- Process only WAPPR or DRAFT status MRs
- Skip lines already in WAPPR issue logic status (CC4872978)
- Handle ITEM lines without STORELOC (find primary storeroom)
- Check evaluation codes:
  - T, J, G = auto-approve (PPM 33237)
  - No code = REVIEW
- Run TMG_IssueLogicAlgo for eligible items

#### Field Copying (copyCustomFieldsToPR):
- **MR → PR**:
  - TMG_DELIVERTO
  - TMG_DELMETHOD
  - TMG_JOBADD
  - TMG_MEMO → TMG_INTERNALCOMMENT (truncated to 30 chars)
  - TMG_PRAPPROVER → TMG_WFAPPRVER

- **MR → PR Line**:
  - TMG_JOBID
  - TMG_OUTAGEID → TMG_OUTAGENUM

#### Issue Logic Crossover (crossoverIssuelogicToPRLine):
- Copy TMG_ISSUELOGIC from MRLINE to PRLINE
- Match by orgid, siteid, mrnum, mrlinenum
- Ensures approval decision flows to purchase documents

**Workflow**:
1. Check Issue Logic qualification
2. Run Issue Logic if applicable
3. Call parent approveMR (handled by Maximo)
4. Crossover Issue Logic to PR lines
5. Copy custom fields to PR

**TR/CC/PPM References**:
- CC4872978: Skip WAPPR lines
- PPM 33237: T, J, G evaluation codes
- PPM 33616: 2nd Amendment to Issue Logic

**Dependencies**: 
- TMG_IssueLogicAlgo utility
- PR, PRLINE objects
- INVENTORY, ASSET objects
- LOCATIONS (STOREROOM)

---

## Issue Logic Algorithm

The Issue Logic algorithm (SC-4/5.1 with 2nd Amendment) evaluates material requests against inventory status:

### Evaluation Codes (PPM 33237):
- **T, J, G**: Auto-approve (new items, job-specific, good condition)
- **No Code**: Route to REVIEW status
- **Other Codes**: Run full Issue Logic evaluation

### States:
- **WAPPR**: Waiting for approval (initial state)
- **APPR**: Approved (can generate PR/PO)
- **REVIEW**: Requires manual review

### Organization Scope:
- Currently ORG1 organization only
- Site-level enablement via TMG_ISLOGICSTATE flag
- Controlled rollout approach

---

## Configuration Requirements

### Database Changes:
- MR.TMG_DELIVERTO
- MR.TMG_DELMETHOD
- MR.TMG_JOBADD
- MR.TMG_MEMO
- MR.TMG_PRAPPROVER
- MR.TMG_JOBID
- MR.TMG_OUTAGEID
- MRLINE.TMG_ISSUELOGIC
- LOCATIONS.TMG_ISLOGICSTATE (Site flag)
- INVENTORY.TMG_EVALUATIONCODE

### Related Objects:
- PR (Purchase Requisition)
- PRLINE (Purchase Requisition Line)
- INVENTORY
- ASSET
- LOCATIONS (Storerooms)

---

## Testing Scenarios

### 1. Deletion Validation:
```python
# Test Case 1: Delete MR with cancelled PRs
mr_mbo.delete()  # Should succeed

# Test Case 2: Delete MR with active PRs
mr_mbo.delete()  # Should fail with error message
```

### 2. GL Account Validation:
```python
# Test Case 1: Save MR with incomplete GL accounts
mr_mbo.setValue("MRLINE[0].GLDEBITACCT", "1234-?-5678")
mr_mbo.save()  # Should fail listing affected lines

# Test Case 2: Save from WO close
# App = PLUSWOTR, should skip validation
mr_mbo.save()  # Should succeed
```

### 3. Issue Logic Approval:
```python
# Test Case 1: Approve MR in ORG1 org with site enabled
mr_mbo.invokeAction("APPROVEMR")
# Should run Issue Logic, copy fields to PR

# Test Case 2: Approve MR in non-ORG1 org
mr_mbo.invokeAction("APPROVEMR")
# Should skip Issue Logic, still copy fields

# Test Case 3: Approve ITEM line with T evaluation code
# Should auto-approve to APPR status

# Test Case 4: Approve ITEM line without evaluation code
# Should set to REVIEW status
```

---

## Known Issues / Limitations

1. **Issue Logic Scope**: Currently ORG1 organization only
2. **Site Enablement**: Requires TMG_ISLOGICSTATE flag on LOCATIONS
3. **Evaluation Codes**: Limited to T, J, G for auto-approval
4. **MEMO Truncation**: Limited to 30 chars for INTERNALCOMMENT
5. **Status Handler**: TMG_MRStatusHandler remains Java (not converted)

---

## Migration Notes

### Converted from Java:
- Class: `tmg.app.mr.TMG_MR.java` (546 LOC)
- Methods converted:
  - customCanDelete() → mr.obj.candelete.py
  - appValidate() → mr.obj.appvalidate.py
  - enforceMRLineGLAccountCompleteness() → mr.obj.appvalidate.py
  - approveMR() → mr.action.approvemr.py
  - callIssueLogic() → mr.action.approvemr.py
  - copyCustomFieldsToPR() → mr.action.approvemr.py
  - crossoverIssuelogicToPRLine() → mr.action.approvemr.py
  - checkIssueLogicCall() → mr.action.approvemr.py

### Not Converted:
- getStatusHandler() - Returns TMG_MRStatusHandler (Java object)
- init(), add(), modify(), delete(), undelete(), save() - Standard lifecycle methods
- copyMRLine() - Template copying method

---

## References

### TR/CC/PPM:
- **TR22218**: GL account validation requirement
- **CC4872978**: Skip WAPPR lines in Issue Logic
- **CC4932686-1**: Issue Logic algorithm details
- **CC5038110-1**: Skip GL validation for WO close
- **PPM 33237**: T, J, G evaluation codes
- **PPM 33616**: 2nd Amendment to Issue Logic
- **PPM 37104**: Additional Issue Logic enhancements
- **PPM 38299**: Issue Logic state tracking

### Knowledge Base:
- `maximo_script_patterns_reference.md` - Pattern reference
- `LAUNCH_POINT_REFERENCE_EXAMPLES.md` - Launch point examples
- `NAMING_CONVENTIONS.md` - Naming standards

---

## Support

For questions or issues with this module:
1. Review LAUNCH_POINT_CONFIGURATION_GUIDE.md for setup
2. Check SCRIPT_CONFIGURATION.md for deployment steps
3. Verify database schema changes are applied
4. Test in non-production environment first
