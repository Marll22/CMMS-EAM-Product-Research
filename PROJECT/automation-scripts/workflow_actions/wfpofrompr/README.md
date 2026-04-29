# PR Workflow Action - WFPOFROMPR

## Overview
Workflow action script that automatically creates Purchase Orders from approved Purchase Requisitions, bypassing the standard CREATEPO dialog.

**Module**: Workflow Actions  
**Object**: PR (Purchase Requisition)  
**Action**: WFPOFROMPR

---

## Scripts

### pr.action.wfpofrompr.py
- **Launch Point**: PR.ACTION.WFPOFROMPR
- **Type**: ACTION
- **Purpose**: Create PO from PR when approved via workflow
- **Event**: Invoked by workflow process node

---

## Business Requirements

### TR4551 (2009-03-31)
- Fix for PO creation from PR workflow
- Ensure seamless PO generation when PR reaches APPR status

### Original Implementation (2008-08-27)
- Bypass CREATEPO dialog in workflow context
- Use PR description as PO description
- Only process approved PRs (status = APPR)

---

## Workflow Integration

### Workflow Node Configuration
```
Process: PR Approval Workflow
Node: Create PO from Approved PR
Action: WFPOFROMPR
Object: PR
```

### Workflow Behavior
1. PR reaches APPR status
2. Workflow node invokes WFPOFROMPR action
3. Script checks PR status (must be APPR)
4. Script calls `createPOsFromPR()` method
5. PO(s) created automatically with PR description
6. Workflow continues to next node

---

## Technical Details

### Key Method
- **createPOsFromPR(vendor, description)**
  - `vendor`: None (system selects vendor from PR lines)
  - `description`: PR description carried to PO

### Status Check
- Only processes PRs with status = APPR
- Skips processing for other statuses (safety check)

### Logging
- DEBUG: PR number and status
- INFO: PO creation start/complete
- ERROR: Any failures during PO creation

---

## Testing Checklist

### Pre-Deployment
- [ ] Script deployed to automation scripts
- [ ] Launch point PR.ACTION.WFPOFROMPR created
- [ ] Launch point type = ACTION
- [ ] Launch point active = Yes

### Workflow Testing
- [ ] PR with single vendor, single line → Creates 1 PO
- [ ] PR with multiple vendors → Creates multiple POs
- [ ] PR with status != APPR → Skips PO creation
- [ ] PR description carried to PO description
- [ ] PO numbers logged correctly

### Error Scenarios
- [ ] Invalid PR → Error logged and raised
- [ ] Missing PR description → PO created with blank description
- [ ] Workflow node failure → Check error logs

---

## Deployment Notes

### Launch Point Setup
1. Open Automation Scripts application
2. Create new script: PR.ACTION.WFPOFROMPR
3. Upload `pr.action.wfpofrompr.py`
4. Create ACTION launch point:
   - Object: PR
   - Action: WFPOFROMPR
   - Active: Yes
5. Save and test

### Workflow Configuration
1. Open Workflow Designer
2. Locate PR approval workflow
3. Add process node or update existing:
   - Action: WFPOFROMPR
   - Object: PR
4. Save and test workflow

---

## Known Issues / Limitations

- **Vendor Selection**: Uses vendors from PR lines (cannot override)
- **Description**: Always uses PR description (cannot customize)
- **Status Check**: Redundant check (workflow should only trigger on APPR)

---

## Converted From
- **Java Class**: `tmg.workflow.TMG_WFPOFromPR`
- **Java Path**: `TMGMaximo/businessobjects/tmg/workflow/TMG_WFPOFromPR.java`
- **Original Author**: SS (2008-08-27)
- **Last Update**: AK (2009-03-31) - TR4551 fix

---

## Support & Troubleshooting

### Common Issues

**Issue**: PO not created from PR  
**Solution**: Check PR status = APPR, check workflow node configuration

**Issue**: Multiple POs created unexpectedly  
**Solution**: Check PR lines - multiple vendors create multiple POs

**Issue**: PO description incorrect  
**Solution**: Verify PR description field is populated correctly

### Log Locations
- **Script Logs**: System Logs > Automation Scripts
- **Workflow Logs**: Workflow Designer > Process Details
- **Error Logs**: System Logs > ERROR level

---

## Related Scripts
- None (standalone workflow action)

## Related Objects
- PR (Purchase Requisition)
- PO (Purchase Order)
- PRLINE (PR Line Items)
