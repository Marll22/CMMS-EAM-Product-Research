# Claude Skills Index

## Available Skills for Maximo Automation Script Development

This directory contains reusable Claude Skills for IBM Maximo automation script development and conversions.

---

## 1. **Create Automation Script** (/create-automation-script)

**Purpose:** Generate new IBM Maximo automation scripts from scratch with proper structure and conventions.

**When to Use:**
- Building new field validators, object scripts, cron tasks, or workflow actions
- Starting fresh without existing Java or TRM source code
- Implementing new business logic requirements

**Input Required:**
- Script type (field_validator, object_script, cron_task, workflow_action)
- Target object/field name
- Event type (validate, save, init, action, etc.)
- Business requirements and logic to implement
- Complexity level (simple, medium, complex)

**Output Provided:**
- Complete Python automation script with standard header
- Proper imports and error handling
- scriptConfig metadata block
- Comments and logging
- Examples for each script type

**Key Features:**
- 5 script template types
- Standard header format with metadata
- Error handling patterns
- MboSet iteration patterns
- Field validation patterns
- Script metadata configuration

**Typical Workflow:**
```
Requirements → /create-automation-script → Complete script ready for deployment
```

---

## 2. **Convert Java to Automation Script** (/convert-java-to-script)

**Purpose:** Convert existing Java MBO classes and business logic to Python automation scripts.

**When to Use:**
- Migrating existing Java customizations to automation scripts
- Converting legacy Java classes to modern scripting platform
- Translating Java patterns to Maximo automation script equivalents

**Input Required:**
- Java source code (complete class or method)
- Target object name (if not in Java code)
- Target launch point type (object, attribute, action)
- Any special requirements or context

**Output Provided:**
- Converted Python automation script
- Mapping notes showing translations
- Original source references in header
- Updated error handling
- Proper imports and structure

**Key Features:**
- 20+ Java-to-Python pattern mappings
- Type conversion tables
- Common pattern examples
- Exception handling conversion
- MBO method call conversion
- Database query conversion

**Typical Workflow:**
```
Java Code → /convert-java-to-script → Python automation script
```

---

## 3. **Convert TRM to Automation Script** (/convert-trm-to-script)

**Purpose:** Convert IBM Maximo TRM (Transaction Rules) XML configurations to Python automation scripts.

**When to Use:**
- Modernizing TRM-based customizations to automation scripts
- Converting TRM business rules to Python scripts
- Migrating TRM event handlers to launch points

**Input Required:**
- TRM rule name or ID
- TRM XML configuration (if available)
- Target object and event type
- Business logic description
- Any special requirements

**Output Provided:**
- Converted Python automation script
- TRM-to-launch-point mappings
- JavaScript/SCL to Python conversion
- Original rule references
- Proper error handling

**Key Features:**
- TRM event-to-launch point mapping table
- 5+ conversion pattern examples
- JavaScript/SCL function mappings
- Complex business rule patterns
- Multi-object validation patterns
- Testing guidance

**Typical Workflow:**
```
TRM Rule → /convert-trm-to-script → Python automation script
```

---

## Workflow Examples

### Workflow 1: Create New Field Validator

```
1. Start with /create-automation-script
   - Script type: field_validator
   - Object: company
   - Field: status
   - Event: validate
   - Logic: Ensure status is one of active/inactive/suspended
   - Complexity: simple

2. Skill generates: company.status.validate.py

3. Script includes:
   - Standard header with metadata
   - Validation logic
   - Error handling
   - Logging statements
   - Launch point configuration

4. Ready to deploy!
```

### Workflow 2: Migrate Legacy Java Class

```
1. Have Java class: POVendorValidator.java
2. Start with /convert-java-to-script
   - Paste java code
   - Indicate target: PO object
   - Event: validate (from method name)

3. Skill:
   - Identifies all method calls
   - Maps Java patterns to Python
   - Converts exception handling
   - Updates imports
   - Adds original reference

4. Output: po.vendor.validate.py (with conversion notes)

5. Review mapping notes
6. Test in non-production environment
```

### Workflow 3: Modernize TRM Rule

```
1. Have TRM Rule: InvoiceValidation.xml
2. Start with /convert-trm-to-script
   - Provide rule name and XML
   - Target object: INVOICE
   - Target event: beforeSave

3. Skill:
   - Maps TRM events to launch points
   - Converts conditions to if statements
   - Converts actions to Python calls
   - Handles relationships
   - Adds error handling

4. Output: invoice.obj.save.py (with TRM references)

5. Review and test
6. Deploy to production
```

### Workflow 4: Complex Multi-Step Development

```
Create new inventory balancing script:

1. Review existing patterns: /automation-scripts/object_scripts/
2. Use /create-automation-script for new script
3. Reference /convert-java-to-script for related Java logic
4. Check /convert-trm-to-script for business rule patterns
5. Combine patterns and create complete solution
6. Test and deploy
```

---

## Skills Decision Matrix

| Scenario | Skill to Use | Why |
|----------|-------------|-----|
| New script from requirements | create_automation_script | Generate from scratch |
| Java class to script | convert_java_to_script | Translate existing logic |
| TRM rule to script | convert_trm_to_script | Modernize TRM |
| Unsure about patterns | create_automation_script | Generates examples |
| Complex calculation logic | convert_java_to_script | Reference Java patterns |
| Business rule validation | convert_trm_to_script | Use TRM patterns |
| Multiple conversions needed | All three | Use for different parts |

---

## Key Resources

### Quick Navigation
- **CLAUDE.md** - Master project guide and entry point
- **Automation Scripts** - Production scripts at `/automation-scripts/`
- **Documentation** - Full guides at `/docs/`
- **Patterns** - Reference patterns at `/docs/patterns/`
- **Examples** - Real examples in `/automation-scripts/`

### Essential Files
- `/docs/patterns/NAMING_CONVENTIONS.md` - Naming standards
- `/docs/patterns/SCRIPT_PATTERNS.md` - Common patterns
- `/docs/patterns/LAUNCH_POINTS.md` - Launch point types
- `/docs/patterns/ERROR_HANDLING.md` - Error handling patterns
- `/automation-scripts/` - ~460 production scripts as reference

---

## Common Questions

**Q: Which skill should I use?**
A: Start with the skill that matches your input:
- Have requirements → create_automation_script
- Have Java code → convert_java_to_script
- Have TRM rule → convert_trm_to_script

**Q: Can I combine outputs from multiple skills?**
A: Yes! Each skill's output is a complete, standalone script. You can:
- Generate a script skeleton with create_automation_script
- Add logic converted from Java with convert_java_to_script
- Reference patterns from convert_trm_to_script
- Combine to create complete solution

**Q: How do I know the script is correct?**
A: Each skill includes:
- Standard header with metadata
- Error handling and logging
- Consistent naming conventions
- Comments explaining logic
- scriptConfig for deployment
- Cross-references to documentation

**Q: What if my requirement is complex?**
A: Review existing production scripts at `/automation-scripts/` for patterns, then:
1. Use relevant skill as starting point
2. Adapt examples from production scripts
3. Add complex logic step by step
4. Test in non-production environment

**Q: Can skills be used together in one conversation?**
A: Yes! You can switch between skills:
```
1. /create-automation-script to generate skeleton
2. /convert-java-to-script to add specific logic
3. /convert-trm-to-script for business rule patterns
4. Final script combines all parts
```

---

## Support & Documentation

For detailed help with any skill, use the following:

- **Creating Scripts**: Read `/claude/skills/create_automation_script.md`
- **Java Conversion**: Read `/claude/skills/convert_java_to_script.md`
- **TRM Conversion**: Read `/claude/skills/convert_trm_to_script.md`
- **Patterns**: Check `/docs/patterns/` directory
- **Examples**: Browse `/automation-scripts/` for real examples
- **Standards**: Review `/docs/patterns/NAMING_CONVENTIONS.md`

---

## Skill Status

✅ All three skills are production-ready and available for use.

Each skill includes:
- Comprehensive documentation
- Multiple examples
- Pattern templates
- Error handling guidance
- Best practices
- Quick reference tables

---

**Ready to use?** Start with `/create-automation-script` to generate your first script!
