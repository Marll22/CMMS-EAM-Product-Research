# eWorkOrders CMMS — Product Overview & Architecture

**Target @Marll22 Repository:** *(No public GitHub fork yet — staged in `/workspace/cmms-product-research/eworkorders-cmms/`)*
**Category:** Cloud CMMS focused on Audit-Ready Maintenance & Compliance
**Primary Industries:** Manufacturing, Healthcare, Facilities, Food & Beverage, Government, Property Management

## 1. Core Architecture & Data Model
eWorkOrders is a long-standing web & mobile SaaS CMMS emphasizing straightforward usability, rapid onboarding, and audit-ready maintenance records.

### Primary Entities
- **Work Orders & Service Requests:** Configurable request portals, work order lifecycle tracking, labor/cost logging, checklists, and audit history.
- **Assets, Locations & Meters:** Hierarchical assets/equipment, interactive floor plans/GIS mapping, and meter tracking (primary focus of the public REST API).
- **Preventive Maintenance:** Calendar and meter-based recurring PM schedules.
- **Inventory & Purchasing:** Spare parts catalog, storerooms, vendors, and purchase orders.
- **Integrations:** Open REST API (`https://api.eworkorders.com/v1`) plus connectors for ERP/accounting (QuickBooks, SAP), Microsoft Power BI, Zapier, AssetWatch IoT sensors, and BMS platforms.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Scoped Multi-Key API Access:** Accounts can generate multiple API keys with distinct access rights per integration.
2. **Pragmatic Mid-Market Audit Readiness:** Focused on clean compliance documentation, meter-triggered maintenance, and quick ERP/BI/IoT connectivity without enterprise bloat.

## Verified Sources
- https://documenter.getpostman.com/view/3890835/RVnZhy9Z
- https://eworkorders.com/system-integration/