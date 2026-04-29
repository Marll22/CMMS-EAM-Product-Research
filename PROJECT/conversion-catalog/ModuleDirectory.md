# TMG Module Directory Map

| Module | Path | File Count | Primary Patterns |
|--------|------|-----------|-----------------|
| clr | `tmg/app/clr/` | 19 | Contract Labor Rate — timesheet, cost, invoice |
| inventory | `tmg/app/inventory/` | 30 | Inventory management, costs, receipts, transfers |
| workorder | `tmg/app/workorder/` | 16 | Work orders, materials, services |
| invoice | `tmg/app/invoice/` | 16 | Invoice processing, payments |
| contract | `tmg/app/contract/` | 11 | Contract management (labor, purchase, master) |
| po | `tmg/app/po/` | 9 | Purchase orders, receipts |
| common | `tmg/app/common/` + `tmg/common/` | 9 | Shared utilities, AVM, validation |
| mr | `tmg/app/mr/` | 6 | Material requests |
| escalation | `tmg/app/escalation/` | 5 | Escalation rules and actions |
| pm | `tmg/app/pm/` | 3 | Preventive maintenance |
| financial | `tmg/app/financial/` | 2 | GL account validation |
| tmg_jsb | `tmg/app/tmg_jsb/` | 4 | Job Safety Brief |
| ticket | `tmg/app/ticket/` | 2 | Service requests |
| iface | `tmg/iface/` | 65 | Integration layer (MEA, MIF, user exits) |
| workflow | `tmg/workflow/` | 20 | Workflow actions and generators |
| plus | `tmg/plus/` | 74 | PLUS module extensions |
| util | `tmg/util/` | 5 | General utilities |

## Source Directories

| Source | Path | Contents |
|--------|------|----------|
| Java Business Logic | `TMGMaximo/businessobjects/tmg/` | 291 Java files |
| Java UI Beans | `TMGMaximo/maximouiweb/tmg/` | 31 Java files |
| Java Servlets | `TMGMaximo/meaweb/tmg/` | 2 Java files |
| Converted Scripts | `automation-scripts/` | 404 Python scripts |
| Knowledge Base | `Knowledge-base/` | Conversion guides, patterns |
| Utility Library | `GENERAL/maximo_utility_library.py` | 40+ reusable functions |
| Conversion Prompts | `docs/prompts/` | Master conversion guide |
