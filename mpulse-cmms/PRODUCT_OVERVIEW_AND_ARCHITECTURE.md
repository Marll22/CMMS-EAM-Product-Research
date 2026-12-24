# MPulse CMMS (MPACT CMMS) — Product Overview & Architecture

**Target @Marll22 Repository:** *(No public GitHub fork yet — staged in `/workspace/cmms-product-research/mpulse-cmms/`)*
**Category:** Cloud & On-Premise CMMS / Maintenance Management Software
**Primary Industries:** Manufacturing, Facilities, Fleet, Healthcare, Government, Agriculture

## 1. Core Architecture & Data Model
MPulse Software (evolving its cloud offering under **MPACT CMMS**) provides modular CMMS capabilities spanning Work Orders, Preventive Maintenance, Inventory, Fleet, and condition-based sensor triggers, with a clear architectural philosophy: *ERP owns the money, machines own the data, maintenance owns the work.*

### Primary Entities & Modules
- **Assets, Equipment, Buildings & Fleet:** Hierarchical asset records, meters, warranty/depreciation tracking, and fleet maintenance.
- **Work Orders & Scheduled Maintenance:** Reactive work orders, service requests, calendar/meter/condition-based PMs, tasks/checklists, and labor/cost tracking.
- **Inventory & Purchasing:** Multi-storeroom parts, requisitions, purchase orders, and vendor management.
- **Integration Layer:** **Enterprise Add-On REST API** connections plus **MPulse DataLink Integration Tools** for ERP/accounting, SCADA/machine sensors, and BMS data exchange.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Clear System-of-Record Boundaries:** Clean separation between ERP financial ownership, OT/sensor telemetry, and CMMS work execution.
2. **DataLink + REST API Hybrid:** Supports both scheduled/utility-based DataLink syncs for legacy on-prem systems and modern REST API integrations in MPACT.

## Verified Sources
- https://mpulsesoftware.com/software/integrations/
- https://mpulsesoftware.com/blog/cmms/cmms-api-guide/
- https://mpulsesoftware.com/blog/cmms/cmms-rest-api/