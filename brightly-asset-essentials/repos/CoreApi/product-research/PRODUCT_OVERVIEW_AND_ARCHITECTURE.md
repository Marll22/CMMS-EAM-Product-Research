# Brightly Asset Essentials (formerly Dude Solutions, now Siemens) — Product Overview & Architecture

**Consolidated location in `Marll22/CMMS-EAM-Product-Research`:** `brightly-asset-essentials/repos/CoreApi/` (alongside `brightly-asset-essentials/repos/AssetApi/`, `brightly-asset-essentials/repos/InventoryApi/`, `brightly-asset-essentials/repos/ReportApi/`, `brightly-asset-essentials/repos/SecurityApi/`, `brightly-asset-essentials/repos/EventApi/`)
**Category:** Cloud CMMS / Public-Sector & Education Enterprise Asset Management (Siemens company)
**Primary Industries:** K-12 School Districts, Higher Education, Municipalities / Local Government, Healthcare Facilities, Manufacturing

## 1. Core Architecture & Data Model
Brightly Asset Essentials (successor to SchoolDude / MaintenanceDirect, acquired by Siemens) is a multi-tenant SaaS CMMS built around clean microservice-style APIs (`brightly-asset-essentials/repos/CoreApi/`, `brightly-asset-essentials/repos/AssetApi/`, `brightly-asset-essentials/repos/InventoryApi/`, `brightly-asset-essentials/repos/ReportApi/`, `brightly-asset-essentials/repos/SecurityApi/`, `brightly-asset-essentials/repos/EventApi/`) and GIS/capital-planning integration.

### Primary Entities (verified from `help.brightlysoftware.com` & `specs/assetessentials-api-docs.html`)
- **Work Orders (`v1` & `v2`):** Work Orders, Work Requests, Work Categories, Priorities, Statuses, Labor/Time entries, and Costs.
- **Assets & Locations:** Sites, Locations, hierarchical Assets, GIS/Esri ArcGIS mapping, condition scores, and lifecycle/capital forecasting.
- **Preventive Maintenance:** Recurring PM schedules, Inspections, and Meter-triggered PMs.
- **Inventory & Purchasing:** Parts, Stockrooms, Purchase Orders, and Vendors.
- **Security & Events:** Role-based access, SSO, and event/facility scheduling integration.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Modular Public .NET Client Libraries:** Brightly published separate official API client repos (`brightly-asset-essentials/repos/CoreApi/`, `brightly-asset-essentials/repos/AssetApi/`, `brightly-asset-essentials/repos/InventoryApi/`, `brightly-asset-essentials/repos/ReportApi/`, `brightly-asset-essentials/repos/SecurityApi/`, `brightly-asset-essentials/repos/EventApi/`) showing clean domain-bounded API design.
2. **K-12 / Municipal Capital Planning + GIS:** Tight coupling between reactive/PM work orders, asset condition scoring, and multi-year capital forecasting.
3. **Self-Contained 522 KB API Documentation Spec:** Full endpoint schemas published openly at `assetessentials.dudesolutions.com/Documents/APIDocuments.html`.

## Verified Sources
- https://help.brightlysoftware.com/Content/API/AssetEssentials/Getting-Started.htm
- https://assetessentials.dudesolutions.com/Documents/APIDocuments.html