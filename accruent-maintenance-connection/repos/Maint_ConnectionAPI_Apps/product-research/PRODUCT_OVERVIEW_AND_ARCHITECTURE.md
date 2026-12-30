# Accruent Maintenance Connection & FAMIS 360 — Product Overview & Architecture

**Consolidated location in `Marll22/CMMS-EAM-Product-Research`:** `accruent-maintenance-connection/repos/Maint_ConnectionAPI_Apps/` (alongside `accruent-maintenance-connection/repos/FAMIS360Integration/`, `accruent-maintenance-connection/repos/facility360_nodesdk/`)
**Category:** Enterprise CMMS & IWMS (Accruent / Fortive)
**Primary Industries:** Healthcare (HTM/Biomed), Manufacturing, Higher Education, Government, Life Sciences, Commercial Facilities

## 1. Core Architecture & Data Model
Accruent operates a portfolio spanning **Maintenance Connection** (multi-site CMMS/EAM), **FAMIS 360** (higher-ed/government IWMS & facilities), **Meridian** (engineering docs), **EMS** (space/room scheduling), and **Observe** (IoT condition monitoring).

### Primary Entities (verified from `api.maintenanceconnection.com/v7/help/docs`)
- **Assets & Classifications:** Hierarchical Assets, Asset Classifications (`ClassificationDocs`), Asset Specifications (`SpecificationDocs`), and multi-site Repair Centers.
- **Work Orders & Requests:** Work Orders (`WorkOrderDocs`), Service Requests (`RequestDocs`), Preventive Maintenance procedures/schedules, and Labor records (`LaborDocs`).
- **Inventory & Purchasing:** Parts/Inventory (`InventoryDocs`), Storerooms, Purchase Orders (`PurchaseOrderDocs`), and Companies/Vendors (`CompanyDocs`).
- **Lookup Values & Metadata:** Configurable Lookup Values (`LookupValuesDocs`), failure/problem/reason codes, and custom fields.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **255-Operation Swagger 2.0 Web API (Maintenance Connection):** Unusually comprehensive REST surface covering Assets, Specifications, Classifications, Work Orders, Labor, Inventory, POs, Requests, and Lookup Values.
2. **Repair Center Partitioning:** Multi-department/multi-facility isolation via Repair Centers (used heavily in healthcare HTM vs. facilities teams sharing one instance).
3. **Portfolio Breadth (FAMIS 360 + Meridian + Observe):** Combining CMMS with CAD/engineering document management and IoT monitoring.

## Verified Sources
- https://api.maintenanceconnection.com/v7/help/docs
- https://apis.io/providers/accruent/