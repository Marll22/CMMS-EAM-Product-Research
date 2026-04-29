# Field Validators - Automation Scripts

This directory contains Python automation scripts converted from Java field validator classes for the TMGMaximo MAS 9 upgrade project.

## Overview

**Total Validators to Convert:** 1,712  
**Currently Converted:** 10  
**Progress:** 0.6%

These automation scripts replace Java field validator classes (`TMG_Fld*.java`) with Python-based Maximo Automation Scripts, enabling the migration from custom Java extensions to standard Maximo configuration.

---

## Directory Structure

```
field_validators/
├── README.md (this file)
├── workorder.assetnum.validate.py
├── workorder.persongroup.validate.py
├── workorder.schedstart.validate.py
├── wplabor.vendor.validate.py
├── wpmaterial.itemnum.validate.py
├── wpmaterial.vendor.validate.py
├── wpmaterial.linetype.listfilter.py
├── wpservice.itemnum.listfilter.py
├── wptool.itemnum.listfilter.py
└── tmg_functest.tmg_testresults.validate.py
```

---

## Naming Convention

Scripts follow the naming pattern: `{object}.{attribute}.{event}.py`

Examples:
- `workorder.assetnum.validate.py` - WORKORDER.ASSETNUM validation
- `wpmaterial.vendor.validate.py` - WPMATERIAL.VENDOR validation
- `tmg_functest.tmg_testresults.validate.py` - TMG_FUNCTEST.TMG_TESTRESULTS validation

---

## Converted Validators by Module

### Module 1: Work Order Management (10/20 complete - 50%)

#### ✅ Completed
1. **workorder.assetnum.validate.py** - Sets GLACCOUNT readonly
2. **workorder.persongroup.validate.py** - Populates department and lead
3. **workorder.schedstart.validate.py** - Clears support acknowledgments
4. **wplabor.vendor.validate.py** - Labor vendor validation placeholder
5. **wpmaterial.itemnum.validate.py** - Material item status validation
6. **wpmaterial.vendor.validate.py** - Material vendor type validation
7. **wpmaterial.linetype.listfilter.py** - Line type filtering for ORG1
8. **wpservice.itemnum.listfilter.py** - Service item status filtering
9. **wptool.itemnum.listfilter.py** - Tool item status filtering
10. **tmg_functest.tmg_testresults.validate.py** - Test result date/user tracking

#### ⏳ Remaining
- TMG_FldWOJobPlan (Complex)
- TMG_FldWOVendor
- TMG_FldWOWONum
- TMG_FldWOActivityPersonGroup
- TMG_FldWPLaborContract
- TMG_FldWPLaborCraft
- TMG_FldWPLaborSkillLevel
- TMG_FldOraValue
- TMG_FldWOChangeStatus (Virtual)
- TMG_PlusFldWOPlusNewPMDuedate (Virtual)

---

## Usage

### Import into Maximo

1. **Navigate to Automation Scripts:**
   - System Configuration > Platform Configuration > Automation Scripts

2. **Create New Script:**
   - Click "New Script"
   - Enter script name (e.g., `TMG.WOASSETNUM.VALIDATE`)
   - Select Language: Jython
   - Copy/paste script content

3. **Configure Launch Point:**
   - Create new launch point
   - Set type: Attribute Launch Point
   - Configure object, attribute, and event
   - See [LAUNCH_POINT_CONFIGURATION_GUIDE.md](../docs/LAUNCH_POINT_CONFIGURATION_GUIDE.md) for details

4. **Activate:**
   - Set Script Active = Yes
   - Set Launch Point Active = Yes

5. **Test:**
   - Execute functionality in Maximo application
   - Verify validation logic works correctly
   - Check logs for any errors

---

## Script Categories

### Category 1: Field Validation Scripts
Scripts that validate field values and throw errors for invalid data:
- `wpmaterial.itemnum.validate.py` - Validates item status
- `wpmaterial.vendor.validate.py` - Validates vendor type

**Implementation:** Attribute Launch Point with Validate event

### Category 2: Field Action Scripts
Scripts that perform actions when field values change:
- `workorder.assetnum.validate.py` - Sets other fields readonly
- `workorder.persongroup.validate.py` - Populates related fields
- `tmg_functest.tmg_testresults.validate.py` - Auto-populates metadata

**Implementation:** Attribute Launch Point with Run Action or Validate event

### Category 3: List Filter Scripts
Scripts that filter lookup values (getList override attempts):
- `wpmaterial.linetype.listfilter.py` - Filters line types
- `wpservice.itemnum.listfilter.py` - Filters service items
- `wptool.itemnum.listfilter.py` - Filters tool items

**Implementation:** ⚠️ Special handling required - see notes below

---

## Special Notes

### List Filter Scripts

**Challenge:** Maximo automation scripts cannot directly override `getList()` method.

**Solutions:**
1. **Validation Approach:** Implement as Validate event to reject invalid selections
2. **Application Designer:** Configure domain/relationship filtering
3. **Object Launch Point:** Use Initialize event to set list where clause

Scripts marked as "listfilter" include implementation notes for alternative approaches.

### Implicit Variables

All scripts use the implicit `mbo` variable provided by Maximo runtime. Lint errors showing `"mbo" is not defined` are **expected and can be ignored**.

### Organization-Specific Logic

Some validators have organization-specific behavior:
- **ORG1 organization:** Special handling in several validators
- **Non-ORG1 organizations:** Different business rules may apply

Ensure testing covers both organization types.

---

## Testing

### Unit Testing
Each script should be tested individually:
1. Normal operation (valid data)
2. Validation errors (invalid data)
3. Null/empty values
4. Edge cases
5. Organization-specific logic

### Integration Testing
Test validators in context:
1. Work order creation workflow
2. Job plan application
3. Material planning
4. Vendor selection
5. Status changes

### Performance Testing
Monitor for:
- Excessive database queries
- Slow validation response
- Memory leaks
- MboSet closure

---

## Documentation

### Per-Script Documentation
Each script includes:
- Header with launch point details
- Original Java source reference
- Business logic description
- Conversion notes
- Revision history

### Project Documentation
- **Field Validator Catalog:** `docs/FIELD_VALIDATORS.md`
- **Conversion Summary:** `docs/CONVERSION_SUMMARY_FIELD_VALIDATORS.md`
- **Session Log:** `docs/FIELD_VALIDATOR_CONVERSION_SESSION_1.md`
- **Launch Point Guide:** `docs/LAUNCH_POINT_CONFIGURATION_GUIDE.md`

---

## Common Patterns

### Pattern 1: Set Field Readonly
```python
from psdi.mbo import MboConstants
mbo.setFieldFlag("FIELDNAME", MboConstants.READONLY, True)
```

### Pattern 2: Validate Item Status
```python
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

sqlFormat = SqlFormat(mbo, 
    "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
    "and status not in (select value from synonymdomain where domainid='TMG_ITEMSTATUS' " +
    "and maxvalue in ('PENDING','OBSOLETE')))")
```

### Pattern 3: Auto-Populate Fields
```python
from psdi.server import MXServer
currentDate = MXServer.getMXServer().getDate()
userId = mbo.getUserInfo().getPersonId()
mbo.setValue("DATEFIELD", currentDate, MboConstants.NOACCESSCHECK)
mbo.setValue("USERFIELD", userId, MboConstants.NOACCESSCHECK)
```

### Pattern 4: Iterate MboSet
```python
mboSet = mbo.getMboSet("RELATIONSHIP")
count = mboSet.count()
for i in range(count):
    relatedMbo = mboSet.getMbo(i)
    # Process relatedMbo
mboSet.close()  # Always close!
```

---

## Deployment Checklist

### Pre-Deployment
- [ ] All scripts tested in development
- [ ] Documentation updated
- [ ] Launch points documented
- [ ] Rollback plan prepared
- [ ] Stakeholders notified

### Deployment
- [ ] Backup current configuration
- [ ] Import automation scripts
- [ ] Configure launch points
- [ ] Activate incrementally
- [ ] Monitor logs
- [ ] Smoke test critical functions

### Post-Deployment
- [ ] Full regression testing
- [ ] Performance monitoring
- [ ] User acceptance testing
- [ ] Document lessons learned
- [ ] Update runbooks

---

## Troubleshooting

### Script Not Executing
1. Check script is Active
2. Check launch point is Active
3. Verify object/attribute names (case-sensitive)
4. Review Maximo system logs

### Validation Not Working
1. Verify event type (Validate vs Run Action)
2. Check for syntax errors in script
3. Enable debug logging
4. Test with simple logic first

### Performance Issues
1. Check for unclosed MboSets
2. Review database query patterns
3. Minimize logging in production
4. Profile script execution time

---

## Knowledge Base

Related documentation:
- `Knowledge-base/maximo_script_patterns_reference.py` - Pattern library
- `Knowledge-base/script_header_template.py` - Template for new scripts
- `Knowledge-base/JAVA_TO_PYTHON_CONVERSION_PROMPTS.md` - Conversion guide
- `Knowledge-base/LAUNCH_POINT_REFERENCE_EXAMPLES.md` - Launch point examples

---

## Contributing

When adding new validators:

1. **Follow naming convention:** `{object}.{attribute}.{event}.py`
2. **Use header template:** Include all required metadata
3. **Document business logic:** Explain what the validator does
4. **Add to tracking:** Update `docs/FIELD_VALIDATORS.md`
5. **Test thoroughly:** Cover all scenarios
6. **Close MboSets:** Always close to prevent leaks

---

## Project Status

**Current Phase:** Module 1 - Work Order Management  
**Completion:** 50% of Module 1, 0.6% overall  
**Next Target:** Complete remaining 10 Work Order validators  
**Timeline:** Ongoing

---

## Support

For questions or issues:
- Review project documentation in `docs/`
- Check knowledge base in `Knowledge-base/`
- Consult IBM Maximo Automation Scripting documentation
- Contact development team

---

**Last Updated:** November 13, 2025  
**Maintained By:** SDK Conversion Tool  
**Project:** TMGMaximo MAS 9 Upgrade
