# Eptura Asset (formerly Hippo CMMS & ManagerPlus) — Product Overview & Architecture

**Target @Marll22 Repository:** *(No public GitHub fork yet — staged in `/workspace/cmms-product-research/eptura-asset/`)*
**Category:** Cloud Asset, Fleet & Facilities Maintenance Management (Eptura)
**Primary Industries:** Facilities, Fleet, Manufacturing, Healthcare, Hospitality, Commercial Real Estate

## 1. Core Architecture & Data Model
Eptura Asset consolidates the legacy **Hippo CMMS** and **ManagerPlus** platforms into Eptura's modern cloud asset & worktech suite (alongside Eptura Workplace / Archibus / SpaceIQ).

### Primary Entities & Roles (verified from `knowledge.eptura.com`)
- **Role-Based Persona Model:** Explicitly separates `Administrator`, `Asset Manager`, `Inventory Manager`, `Work Order Manager`, `Request Manager`, `Technician`, `Technician - Mobile`, `Operator`, `Requester`, and `Vendor` roles.
- **Assets & Sites/Warehouses:** Multi-site hierarchy, Asset KPIs, equipment/fleet records, preferred Warehouses, and custom fields.
- **Work Orders & Requests:** Work Order Dashboard, preventive maintenance schedules, inspections, and requester portals.
- **Inventory & Vendors:** Multi-warehouse parts inventory, purchasing, and vendor portal/role access.
- **Hippo-to-Eptura Data Mapping:** Official migration mapping covering Facilities, Equipment, Work Orders, PMs, Parts, and Contacts.

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Granular 10-Role Permission Model:** Clean separation between Request Manager, Work Order Manager, Asset Manager, Inventory Manager, Mobile Technician, and External Vendor roles.
2. **Platform Consolidation Blueprint:** Eptura's public *Hippo to Eptura Asset Data Mapping* provides a concrete model for migrating legacy CMMS schemas into a unified enterprise platform.
3. **Fleet + Facilities Convergence:** Strong support for both building/equipment maintenance and fleet/telematics workflows.

## Verified Sources
- https://knowledge.eptura.com/Asset/Product_Information/Evolving_from_Hippo_CMMS_to_Eptura_Asset/Hippo_to_Eptura_Asset_Data_Mapping
- https://knowledge.eptura.com/@api/deki/pages/6005/pdf/ManagerPlus%2BAPI.pdf?stylesheet=default