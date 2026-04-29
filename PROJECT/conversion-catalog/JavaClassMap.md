# TMG Java Class Map

Complete mapping of all 368 Java classes in the TMGMaximo codebase, organized by conversion category.

---

## Category Summary

| # | Category | Count | Extends/Implements | Convertible | Workflow |
|---|----------|-------|-------------------|-------------|----------|
| 1 | Base MBO Classes | 31 | CustomMbo | Yes — multiple scripts per class | ConvertMBO |
| 2 | MboSet Classes | 13 | CustomMboSet | Limited — getMboInstance only | ConvertMBO |
| 3 | Remote Interfaces | 46 | MboRemote | No — skip entirely | N/A |
| 4 | Field Validators (FldMbo) | 55 | FldMbo*, extends field bases | Yes — 1 script per method | ConvertFieldValidator |
| 5 | Value Adapters | 15 | MboValueAdapter | Yes — same as field validators | ConvertFieldValidator |
| 6 | Cron Tasks | 26 | *CronTask, SimpleCronTask | Yes — 1 cron script each | ConvertCronTask |
| 7 | User Exits | 24 | UserExit | Yes — integration scripts | ConvertIntegration |
| 8 | In/Out Processes | 9 | *InProcess, *OutProcess | Yes — integration scripts | ConvertIntegration |
| 9 | Escalation Actions | 5 | ActionCustomClass | Yes — action scripts | ConvertWorkflow |
| 10 | Workflow Actions | 14 | ActionCustomClass | Yes — action scripts | ConvertWorkflow |
| 11 | Status Handlers | 9 | *StatusHandler | Yes — beforeSave + action scripts | ConvertWorkflow |
| 12 | UI/Web Beans | 39 | DataBean, *Bean | Partial — business logic only | ConvertMBO |
| 13 | Service Classes | 3 | *Service | Case-by-case | ConvertMBO |
| 14 | Servlets | 3 | HttpServlet | No — not automation script candidates | N/A |
| 15 | Utility/Helper Classes | 10 | Static methods | Partial — extract to utility library | N/A |
| 16 | Virtual Table Classes | 8+ | Custom virtual MBOs | Yes — like Base MBO | ConvertMBO |
| 17 | PLUS Module Extensions | 74 | Plus* base classes | Yes — matches base category | Various |

**Total Convertible: ~290 classes → ~500+ automation scripts**

---

## One-to-Many Conversion Examples (TMG)

### TMG_Invoice.java (CustomMbo)
```
TMG_Invoice.java contains:
  - init()           → invoice.obj.init.py
  - add()            → invoice.obj.add.py
  - appValidate()    → invoice.obj.save.before.py  (merged with save pre-super)
  - save() pre-super → invoice.obj.save.before.py
  - save() post-super→ invoice.obj.save.after.py
  - canDelete()      → invoice.obj.candelete.py

  Total: 5 scripts from 1 Java class
```

### TMG_FldFullGLAccount.java (FldMbo)
```
TMG_FldFullGLAccount.java contains:
  - validate()  → glaccount.full.validate.py
  - action()    → glaccount.full.action.py

  Total: 2 scripts from 1 Java class
```

---

## Already Converted (404 scripts)

| Category | Count | Location |
|----------|-------|----------|
| Object Scripts | 161 | `automation-scripts/object_scripts/[module]/` |
| Field Validators | 192 | `automation-scripts/field_validators/module_*/` |
| Cron Tasks | 9 | `automation-scripts/cron_tasks/` |
| Workflow Actions | 1 | `automation-scripts/workflow_actions/` |
| TRM Converted | 41 | `automation-scripts/trm_converted/` |

Search for existing conversions:
```
automation-scripts/**/[objectname]*
```
