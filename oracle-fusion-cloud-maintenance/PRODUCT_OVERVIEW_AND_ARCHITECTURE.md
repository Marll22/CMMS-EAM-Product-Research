# Oracle Fusion Cloud Maintenance — Product Overview & Architecture

**Target @Marll22 Repository:** *(No public GitHub fork yet — staged in `/workspace/cmms-product-research/oracle-fusion-cloud-maintenance/`)*
**Category:** Enterprise Cloud CMMS/EAM embedded in Oracle Fusion Cloud SCM & ERP
**Primary Industries:** Manufacturing, Aerospace & Defense, High-Tech, Utilities, Healthcare, Enterprise Asset-Intensive Organizations

## 1. Core Architecture & Data Model
Oracle Fusion Cloud Maintenance is a native SaaS module inside **Oracle Fusion Cloud Supply Chain & Manufacturing (SCM)**, sharing a unified data model with Oracle Inventory, Procurement, Cost Management, Project Management, Fixed Assets, and IoT Asset Monitoring.

### Primary Entities (verified from Oracle 26D SCM REST API Docs)
- **Installed Base Assets:** Unified asset repository supporting both internal maintenance assets and customer-owned field service assets, with parent-child hierarchies, meters, and warranties.
- **Maintenance Work Orders (`maintenanceWorkOrders`):** Supports single-asset or item-level (multi-asset) work orders, return-to-inventory, out-of-sequence operation completion, **Operations**, **Operation Materials**, **Operation Resources / Resource Instances**, **Document References**, and **Descriptive Flexfields (DFFs)** at header, project, operation, and material levels.
- **Maintenance Programs & Work Definitions:** Calendar, meter, and condition-based maintenance programs (`createConditionBasedWorkOrders` action).
- **Supply Chain & Costing:** Direct material reservations/issues from Fusion Inventory, outside processing (OSP) via Fusion Procurement, and automatic work order cost roll-up to Fusion Cost Accounting.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Action-Oriented REST Endpoints:** Dedicated domain actions (`/action/createConditionBasedWorkOrders`, `/action/copyWorkOrder`, `/action/manageResourceAssignment`) alongside standard REST CRUD.
2. **Multi-Level Descriptive Flexfields (DFFs):** First-class custom attribute extensibility exposed cleanly via REST at WO header, project, operation, and material levels.
3. **Unified Installed Base + ERP Costing:** Single asset record bridges Fixed Assets, Maintenance, Inventory, and IoT Asset Monitoring.

## Verified Sources
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faumm/how-you-manage-maintenance-work-orders-using-rest-api.html
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/fasrp/api-maintenance-maintenance-work-orders.html