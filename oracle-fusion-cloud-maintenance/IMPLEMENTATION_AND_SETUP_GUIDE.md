# Oracle Fusion Cloud Maintenance — Implementation & Setup Guide

## 1. Implementation Phases (Oracle Functional Setup Manager)
1. **Enterprise & Organization Setup:** Define Maintenance Organizations (enabled on Inventory Organizations), Work Areas, Work Centers, Resources, Resource Instances, and Cost Organizations.
2. **Asset & Meter Configuration:** Configure Asset Groups/Items, Installed Base Assets, Meter Templates, and Operating/Asset Hierarchies.
3. **Work Definitions & Maintenance Programs:** Build Standard Operations, Maintenance Work Definitions (reusable job plans), and Preventive/Condition-Based Maintenance Programs.
4. **Data Migration (FBDI & REST):** Bulk load Assets, Work Definitions, Maintenance Programs, and open Work Orders using File-Based Data Import (FBDI) spreadsheets or the `/fscmRestApi/` REST APIs.
5. **Security, UAT & Go-Live:** Assign standard job roles (Maintenance Manager, Maintenance Technician, Asset Administrator), test Inventory/Procurement/Costing integration, and cut over.

## Verified Sources
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faumm/how-you-manage-maintenance-work-orders-using-rest-api.html