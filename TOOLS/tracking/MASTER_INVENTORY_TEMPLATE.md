# Migration Tracking Template
## Master Inventory Spreadsheet

---

## Instructions

This template tracks all Java files through the Java 17 conversion and script migration process. Copy this template to Excel/Google Sheets for actual tracking.

---

## Column Definitions

| Column | Description | Values |
|--------|-------------|--------|
| **ID** | Unique identifier | Sequential number (1-400) |
| **File Name** | Java class name | e.g., TMG_FldWoStatus.java |
| **Full Path** | Relative file path | e.g., TMGMaximo/businessobjects/tmg/app/workorder/ |
| **Type** | Classification | MBO, Field Class, Cron, Integration, Utility, Virtual |
| **Module** | Functional area | TRM, Work Mgmt, Asset, Inventory, Purchasing, etc. |
| **Object** | Maximo object | WOTRACK, ASSET, INVENTORY, etc. |
| **Attribute** | Field/attribute (if applicable) | STATUS, LOCATION, VENDOR, etc. |
| **TRM Flag** | Is this TRM-related? | Yes / No |
| **Complexity** | Effort estimate | Simple (S), Medium (M), Complex (C) |
| **LOC** | Lines of code | Count (for sizing) |
| **Dependencies** | Other classes it depends on | Comma-separated list |
| **Java 17 Status** | Conversion status | Not Started, In Progress, Compiled, Tested, Complete |
| **Java 17 Owner** | Developer assigned | Name |
| **Java 17 Start Date** | When work started | YYYY-MM-DD |
| **Java 17 Completion Date** | When complete | YYYY-MM-DD |
| **Java 17 Issues** | Blockers/notes | Text |
| **Script Conversion** | Needs script conversion? | Yes / No / N/A |
| **Script Status** | Script migration status | Not Started, In Progress, Deployed, Tested, Complete |
| **Script Name** | Automation script name | e.g., WORK_WOTRACK_STATUS_VALIDATE.py |
| **Launch Point** | Launch point name | e.g., WORK.WOTRACK.STATUS.VALIDATE |
| **Script Owner** | Developer assigned | Name |
| **Script Start Date** | When work started | YYYY-MM-DD |
| **Script Completion Date** | When complete | YYYY-MM-DD |
| **Script Issues** | Blockers/notes | Text |
| **Test Status** | Testing outcome | Not Started, In Progress, Passed, Failed |
| **UAT Sign-Off** | Business approval | Pending, Approved, Rejected |
| **UAT Date** | When approved | YYYY-MM-DD |
| **Production Status** | Deployment status | Not Deployed, Deployed, Verified |
| **Production Date** | When deployed | YYYY-MM-DD |
| **Notes** | General notes | Free text |

---

## Sample Data (CSV Format)

```csv
ID,File Name,Full Path,Type,Module,Object,Attribute,TRM Flag,Complexity,LOC,Dependencies,Java 17 Status,Java 17 Owner,Java 17 Start Date,Java 17 Completion Date,Java 17 Issues,Script Conversion,Script Status,Script Name,Launch Point,Script Owner,Script Start Date,Script Completion Date,Script Issues,Test Status,UAT Sign-Off,UAT Date,Production Status,Production Date,Notes
1,TMG_FldWoStatus.java,TMGMaximo/businessobjects/tmg/app/workorder/,Field Class,Work Mgmt,WOTRACK,STATUS,No,M,150,"TMG_CommonFunctions, MXLogger",Complete,John Doe,2025-01-10,2025-01-15,,Yes,Complete,WORK_WOTRACK_STATUS_VALIDATE.py,WORK.WOTRACK.STATUS.VALIDATE,Jane Smith,2025-03-10,2025-03-12,,Passed,Approved,2025-03-15,Deployed,2025-04-01,
2,TMG_Ts.java,TMGMaximo/businessobjects/tmg/app/clr/,MBO,CLR,TMG_TS,,No,C,450,"TMG_TsAddr, TMG_Tsline",Complete,John Doe,2025-01-20,2025-02-05,,No,N/A,,,,,,,,,,,,Complex MBO with multiple sets
3,TMG_FldTRMSafetyCheck.java,TMGMaximo/businessobjects/tmg/app/trm/,Field Class,TRM,WOTRACK,SAFETYCHECK,Yes,M,120,"TRM_Utils, MXLogger",Complete,Jane Smith,2025-02-10,2025-02-15,,Yes,In Progress,TRM_WOTRACK_SAFETYCHECK_VALIDATE.py,TRM.WOTRACK.SAFETYCHECK.VALIDATE,Jane Smith,2025-04-28,,,Not Started,Pending,,,Requires TRM SME review
```

---

## Filtering & Reporting Views

### View 1: Java 17 Progress by Module
```
Columns: Module, Total Files, Compiled, Tested, Complete, % Complete
Filter: None
Sort: Module
```

### View 2: Script Conversion Backlog
```
Columns: File Name, Module, TRM Flag, Complexity, Script Status, Owner
Filter: Script Conversion = "Yes" AND Script Status != "Complete"
Sort: TRM Flag DESC, Complexity, Module
```

### View 3: TRM-Specific Tracking
```
Columns: File Name, Object, Attribute, Java 17 Status, Script Status, Test Status, UAT Sign-Off
Filter: TRM Flag = "Yes"
Sort: Script Status, Test Status
```

### View 4: Blockers & Issues
```
Columns: File Name, Module, Java 17 Issues, Script Issues, Owner
Filter: Java 17 Issues IS NOT NULL OR Script Issues IS NOT NULL
Sort: Module
```

### View 5: Weekly Status Dashboard
```
Columns: Week Ending, Phase, Files Complete, Scripts Deployed, Tests Passed, Issues Open
Group By: Week
```

---

## Status Definitions

### Java 17 Status
- **Not Started**: No work begun
- **In Progress**: Developer actively working
- **Compiled**: Compiles without errors
- **Tested**: Passed smoke tests in DEV
- **Complete**: Promoted to SIT, no open issues

### Script Status
- **Not Started**: Script not created
- **In Progress**: Script being developed
- **Deployed**: Script in DEV/SIT environment
- **Tested**: Passed functional tests
- **Complete**: In production, verified

### Test Status
- **Not Started**: No testing begun
- **In Progress**: Testing underway
- **Passed**: All test scenarios passed
- **Failed**: One or more failures

### UAT Sign-Off
- **Pending**: Awaiting business review
- **Approved**: Business approved
- **Rejected**: Issues found, rework needed

### Production Status
- **Not Deployed**: Not in production
- **Deployed**: In production environment
- **Verified**: Post-deployment verification complete

---

## Complexity Rating Guidelines

### Simple (S)
- < 100 lines of code
- Single field validation
- No dependencies
- Straightforward logic
- **Estimate**: 0.5-1 day

### Medium (M)
- 100-300 lines of code
- Multiple field interactions
- 1-3 dependencies
- Moderate complexity
- **Estimate**: 1-2 days

### Complex (C)
- > 300 lines of code
- Cross-object dependencies
- Complex business rules
- Performance considerations
- **Estimate**: 2-5 days

---

## Weekly Status Report Template

```
Week Ending: [Date]
Phase: [1/2/3]

### Java 17 Conversion
- Files Compiled This Week: [X]
- Total Files Compiled: [X/400]
- Blockers: [List]

### Script Migration
- Scripts Created This Week: [X]
- Total Scripts Complete: [X/120]
- Blockers: [List]

### Testing
- Tests Passed: [X]
- Tests Failed: [X]
- UAT Sign-Offs: [X]

### Risks & Issues
- [Issue 1]
- [Issue 2]

### Next Week Plan
- [Task 1]
- [Task 2]
```

---

## How to Use This Template

### Step 1: Initial Setup (Week 1)
1. Create Excel/Google Sheet from this template
2. Import file list from `TMG_JAVA_FILES_CATEGORIZED.md`
3. Classify each file (Type, Module, Complexity)
4. Assign initial owners

### Step 2: Daily Updates (Ongoing)
1. Developers update their assigned files
2. Change status as work progresses
3. Log issues in Issues columns
4. Update completion dates

### Step 3: Weekly Reviews (Every Friday)
1. Filter by Module to review progress
2. Generate weekly status report
3. Identify blockers and risks
4. Adjust assignments as needed

### Step 4: Phase Gate Reviews
1. Phase 1 End (Week 8): All Java 17 Status = "Complete"
2. Phase 2 End (Week 15): All non-TRM Script Status = "Complete"
3. Phase 3 End (Week 22): All TRM Script Status = "Complete"

---

## Excel Formulas (for automation)

### Progress Calculation
```excel
=COUNTIF(Java17Status,"Complete")/COUNTA(ID)
```

### Remaining Work
```excel
=COUNTIF(ScriptStatus,"<>Complete")
```

### Average Completion Time
```excel
=AVERAGE(CompletionDate-StartDate)
```

### Risk Indicator
```excel
=IF(AND(Status="In Progress", DAYS(TODAY(), StartDate) > 5), "🔴", "🟢")
```

---

## Document Version

**Version**: 1.0  
**Created**: November 5, 2025  
**Owner**: Solution Architect  
**Location**: `migration-tracking/MASTER_INVENTORY_TEMPLATE.md`

---

## Next Steps

1. Create working Excel/Google Sheet
2. Import initial file list
3. Begin classification (Week 1)
4. Daily updates by team
5. Weekly reviews with stakeholders
