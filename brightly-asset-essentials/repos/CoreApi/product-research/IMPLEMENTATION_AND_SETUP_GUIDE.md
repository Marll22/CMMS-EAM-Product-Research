# Brightly Asset Essentials — Implementation & Setup Guide

## 1. Implementation Phases
1. **Organization & Site Setup:** Configure Organization tenant URL (`https://assetessentials.dudesolutions.com/<CompanyName>`), Sites, Buildings, Locations, and Work Categories.
2. **User Roles & Requester Portal:** Configure Admin, Technician, Supervisor, and Public/Internal Requester roles (with SSO/AD integration).
3. **Asset & PM Import:** Bulk-import Assets (with optional Esri GIS coordinates), Parts/Inventory, and PM Schedules.
4. **API Integration:** Authenticate via `POST /api/login` to obtain an Authentication Token; integrate ERP/Finance/GIS using `/api/v2/workorders`, `/search` endpoints, and pagination (`PageNumber`, `PageSize`).
5. **Training & Go-Live:** Train technicians on mobile offline app, launch requester portal district/city-wide, and review KPI dashboards.

## Verified Sources
- https://help.brightlysoftware.com/Content/API/AssetEssentials/Getting-Started.htm