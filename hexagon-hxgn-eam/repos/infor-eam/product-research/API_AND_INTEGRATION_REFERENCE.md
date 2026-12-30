# Hexagon HxGN EAM — API & Integration Reference

## 1. API Surfaces
- **HxGN EAM REST Web Services:** Modern JSON REST API supporting Asset/Equipment CRUD, Work Orders, Checklists, Parts, and Custom Field Extensions. Supports **User API Key authentication mode**, OAuth 2.0 (ION API Gateway), and tenant/organization headers.
- **SOAP Web Services (MP XML):** Comprehensive legacy/enterprise XML web services (`MP0023_AddWorkOrder`, `MP0301_GetAssetEquipment`, etc.) covering virtually 100% of EAM screens.
- **DataBridge / ION BODs:** Asynchronous XML Business Object Documents for ERP integration.

## 2. Imported public code in this repository
- `hexagon-hxgn-eam/repos/infor-eam/` — Infor/HxGN EAM reference repo
- `hexagon-hxgn-eam/repos/eam-wshub-core/` — CERN's Java Web Services Hub wrapping HxGN EAM SOAP/REST
- `hexagon-hxgn-eam/repos/eam-light-backend/` & `hexagon-hxgn-eam/repos/eam-light-frontend/` — CERN's full-stack lightweight EAM web app
- `hexagon-hxgn-eam/repos/eam-components/` — Reusable React EAM UI components

## Verified Sources
- https://apis.io/apis/hexagon/hxgn-eam-api/
- https://github.com/cern-eam/eam-wshub-core