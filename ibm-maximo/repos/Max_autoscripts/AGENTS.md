# AGENTS.md

This repository contains TMG IBM Maximo MAS 9 automation scripts and conversion assets. This file is the workspace-level entry point for any coding agent, including GitHub Copilot, Codex, Gemini, Claude, and similar tools.

## Purpose

- Generate new Jython automation scripts for Maximo MAS 9.
- Convert legacy Java customizations into automation scripts.
- Convert TRM business rules into automation scripts.
- Preserve TMG naming, deployment, and Maximo runtime constraints.

## Start Here

Before writing or editing any automation script, read these files in this order:

1. `PROJECT/conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md`
2. `CLAUDE.md`
3. The relevant portable skill in `.github/skills/`
4. Existing production examples under `PROJECT/automation-scripts/` (which includes `integration_scripts/`)

If your agent does not natively support skills, manually read the relevant `SKILL.md` file before generating code.

## Portable Skills

Portable skill definitions live here:

- `.github/skills/create-automation-script/SKILL.md`
- `.github/skills/convert-java-to-script/SKILL.md`
- `.github/skills/convert-trm-to-script/SKILL.md`

These `.github/skills/` definitions are the single source of truth for skills — used by every coding agent (Claude, Codex, Copilot, Gemini).

## Project Facts

- Runtime language is Jython compatible with Python 2.7 on the Maximo JVM.
- This is not a normal local Python application. Scripts are deployed to Maximo via REST and Postman collections.
- Production code is under `PROJECT/automation-scripts/`, which includes `integration_scripts/` for integration channel and enterprise service scripts.
- Existing script patterns are more authoritative than generic Python conventions.

## Non-Negotiable Constraints

- Write Jython 2.7 compatible code only.
- Do not use f-strings, async, subprocess, threading, or modern Python-only syntax.
- Use Maximo implicit variables where appropriate: `mbo`, `mboset`, `launchpoint`, `service`, `errorgroup`, `errormsg`.
- Never build SQL by string concatenation. Use `SqlFormat`.
- Always close `MboSet` objects in `finally` blocks.
- Never swallow exceptions. Log and re-raise.
- Do not call `setValue()` during `INIT` events.
- Do not manually commit transactions.
- Do not hardcode site or org values when org-aware logic is required.
- For Java 17 and MAS 9 compatibility, do not use removed packages such as `sun.misc.*` or `javax.xml.bind.*`.
- Choose one logging approach per script: `MXLoggerFactory` or `service`.

## Naming And Consolidation Rules

- Follow the naming patterns in `TMG_AUTOSCRIPT_STANDARDS.md` exactly.
- Before creating a new object script, check whether an existing script already owns that MBO and event.
- Consolidate logic into the existing `[object].obj.[event].py` file instead of creating duplicates for the same MBO and event.
- Organize multi-rule scripts into clearly named helper functions.

## Required Output Shape

Every generated or converted script must include:

1. The correct header format for the script type.
2. Only the imports actually used.
3. Business logic written for Maximo runtime objects.
4. A valid `scriptConfig` block at the bottom.

When converting from Java or TRM, the header should also capture the source artifact being converted.

## Task Routing

Use the matching skill for the task:

- New script from business requirements: `.github/skills/create-automation-script/SKILL.md`
- Java class or method conversion: `.github/skills/convert-java-to-script/SKILL.md`
- TRM rule or XML conversion: `.github/skills/convert-trm-to-script/SKILL.md`

## Reference Map

- `PROJECT/conversion-catalog/TMG_AUTOSCRIPT_STANDARDS.md`: authoritative coding and naming rules
- `PROJECT/docs/patterns/NAMING_CONVENTIONS.md`: filename and launch point patterns
- `PROJECT/docs/patterns/SCRIPT_PATTERNS.md`: implementation examples
- `PROJECT/docs/patterns/LAUNCH_POINTS.md`: launch point and event mapping
- `PROJECT/docs/patterns/ERROR_HANDLING.md`: exception and validation patterns
- `PROJECT/docs/conversions/JAVA_TO_PYTHON.md`: Java conversion guidance
- `PROJECT/docs/conversions/TRM_TO_PYTHON.md`: TRM conversion guidance
- `PROJECT/automation-scripts/`: production examples for field, object, cron, escalation, status-handler, and workflow scripts
- `PROJECT/automation-scripts/integration_scripts/`: production integration channel and enterprise service examples
- `PROJECT/conversion-catalog/templates/`: 28 starter templates by script type (mxlogger and service logging variants)
- `PROJECT/docs/prompts/`: conversion prompt templates for Java, TRM, field-validation, cron, and object scripts
- `REFERENCE/Knowledge-base/`: IBM Maximo reference documentation

## Agent Working Style

- Inspect existing examples before generating new code.
- Preserve the repository's current naming and formatting patterns.
- Prefer minimal edits that align with existing TMG conventions.
- When in doubt, defer to `TMG_AUTOSCRIPT_STANDARDS.md` over older examples or generic coding habits.