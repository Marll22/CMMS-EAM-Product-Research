# TMA Systems (WebTMA 7) — Product Overview & Architecture

**Consolidated location in `Marll22/CMMS-EAM-Product-Research`:** `webtma/repos/WebTMAIntegration/`
**Category:** Enterprise CMMS / IWMS / Campus & Healthcare Facilities Management
**Primary Industries:** Higher Education, Healthcare (HTM/Biomed & Facilities), Corporate Campuses, Government, Manufacturing

## 1. Core Architecture & Data Model
WebTMA 7 (by TMA Systems, *The Maintenance Authority*) is a cloud/on-prem enterprise CMMS & IWMS widely deployed across universities, hospitals, and large corporate/government campuses.

### Primary Entities
- **Facilities & Space Management:** Facilities, Buildings, Floors, Rooms/Areas, CAD/BIM floor plans, and Space/Key Management.
- **Equipment / Assets & Biomed:** Equipment records, parent-child assemblies, biomedical risk/inspection classifications, and warranties.
- **Work Orders & Requests:** Service Requests, Work Orders, Tasks, Trades/Shops, Labor/Timecards, Project Management, and Preventive Maintenance Schedules.
- **Materials, Purchasing & Chargebacks:** Warehouses, Parts, Purchase Orders, Invoices, and departmental billing/chargeback accounting (heavily used in higher-ed).
- **Platform API (Integration Suite):** Licensed REST API with per-tenant Swagger UI (`https://[client].webtma.com/platformapi/swagger/index.html`) and explicit API Role governance.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Dedicated API Role Governance:** API access is explicitly granted per user under `Admin -> User Management -> Records -> API Roles Tab` with granular API role selection.
2. **Campus & Higher-Ed Depth:** Native key management, custodial, motor pool, space management, and departmental chargeback billing.
3. **Healthcare & Joint Commission Readiness:** Strong HTM/biomed inspection and compliance tracking alongside facilities.

## Verified Sources
- https://knowledgebase.tmasystems.net/hc/en-us/articles/32889398977933-About-Platform-API
- https://knowledgebase.tmasystems.net/hc/en-us/articles/11376691053581-Platform-API-Authorization-and-Authentication
- https://www.tmasystems.com/products/webtma/services/implementation