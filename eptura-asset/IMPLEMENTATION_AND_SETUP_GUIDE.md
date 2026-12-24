# Eptura Asset — Implementation & Setup Guide

## 1. Implementation Phases
1. **Site, Warehouse & Role Setup:** Configure Sites, preferred Warehouses, and assign the 10 standard Eptura Asset roles (`Administrator`, `Asset Manager`, `Work Order Manager`, `Inventory Manager`, `Request Manager`, `Technician`, `Technician - Mobile`, `Operator`, `Requester`, `Vendor`).
2. **Data Migration:** Map and import Sites, Assets, Warehouses/Inventory, Vendors, and PM Schedules (using Eptura's *Hippo to Eptura Asset Data Mapping* when migrating from Hippo CMMS).
3. **API & BI Connector Setup:** Create a dedicated API-enabled service account (database name, email, password), coordinate with Eptura technical support to enable connectors, and authenticate with API Version 2 headers.
4. **Training & Go-Live:** Train role groups using Eptura Knowledge Center quick-start tracks, deploy mobile technician app, and track Asset KPIs.

## Verified Sources
- https://knowledge.eptura.com/Asset/Product_Information/Evolving_from_Hippo_CMMS_to_Eptura_Asset/Hippo_to_Eptura_Asset_Data_Mapping
- https://knowledge.eptura.com/@api/deki/pages/6005/pdf/ManagerPlus%2BAPI.pdf?stylesheet=default