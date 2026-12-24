# CMMS / EAM Product Research & Public Code Archive (20 Products)

Compiled on **December 23, 2026** for `@Marll22` and **Nuvolo Bot** to study architectures, data models, implementation playbooks, APIs, OpenAPI/Swagger specs, and public SDK/connector code across 20 leading CMMS/EAM products.

## Structure per Product
Every product folder under `/workspace/cmms-product-research/<product-slug>/` contains:
- `PRODUCT_OVERVIEW_AND_ARCHITECTURE.md` — Core architecture, entities, workflows, and standout differentiators for Nuvolo Bot.
- `IMPLEMENTATION_AND_SETUP_GUIDE.md` — Phased rollout plan, roles/permissions, data migration, and go-live checklist.
- `API_AND_INTEGRATION_REFERENCE.md` — Auth, base URLs, endpoints, webhooks, and links to collected specs & code.
- `specs/` — Downloaded raw OpenAPI/Swagger specs, official HTML/Markdown API references, `llms.txt` indexes, and extracted official PDF guides (where publicly available).
- `code/` — Unpacked public SDKs, connectors, and API cookbooks from npm, NuGet, GitLab, and GitHub (where publicly available).

## Master Index (All 20 Products)

| # | Product | Local Folder | Target `@Marll22` Repo | Collected Specs & Public Code Highlights |
|---|---|---|---|---|
| 1 | **MaintainX** | `maintainx/` | `Marll22/maintainx-mcp` | `code/pipedream-maintainx/` (npm), `code/corsair-maintainx/` (npm) |
| 2 | **UpKeep** | `upkeep/` | `Marll22/upkeep-mcp` | `specs/upkeep-api-reference.html` (965 KB), `code/pipedream-upkeep/` (npm) |
| 3 | **Limble CMMS** | `limble-cmms/` | `Marll22/limble-tree` | Verified API V2 Postman docs (regional + 21 CFR Part 11 base URLs, webhooks) |
| 4 | **Fiix CMMS** | `fiix-cmms/` | `Marll22/fiix-cmms-api` | `specs/fiix-nosdk-guide.html` (74 KB), `code/fiix-cmms-client-npm/` (`fiix-cmms-client@2.41.0`) |
| 5 | **eMaint CMMS** | `emaint-cmms/` | `Marll22/eMaintAPIClient` | Verified eMaint X4 API v2 docs (JWT + `Xt-UserAgent`, `/GetAnyData` joins) |
| 6 | **IBM Maximo Application Suite** | `ibm-maximo/` | `Marll22/maximo-scripting` | `code/maximo-api-cookbook/` (incl. Postman collection), `code/openfn-language-maximo/` (npm), `code/maximo-mcp-server-npm/` (npm) |
| 7 | **SAP EAM (S/4HANA)** | `sap-eam/` | `Marll22/abap-platform-rap-products-for-maintenance-operations` | `specs/sap-eam-fiori-impl-guide-extracted.txt` (165 KB / 112-page 2025 Fiori Implementation Guide) |
| 8 | **Hexagon HxGN EAM** | `hexagon-hxgn-eam/` | `Marll22/infor-eam` | REST Web Services + SOAP (`MP` XML) + CERN EAM Light ecosystem |
| 9 | **Oracle Fusion Cloud Maintenance** | `oracle-fusion-cloud-maintenance/` | *(Staged for companion repo)* | Verified Oracle 26D SCM Maintenance Work Orders REST API (`/fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders`) |
| 10 | **IFS Ultimo** | `ifs-ultimo/` | `Marll22/HelloID-Conn-Prov-Target-Ultimo` | `specs/developer-ultimo-llms.txt` (11 KB), `specs/ultimo-rest-api-guide.md`, `code/UltimoSDK-nuget/` (NuGet `1.5.1`) |
| 11 | **Accruent Maintenance Connection / FAMIS 360** | `accruent-maintenance-connection/` | `Marll22/Maint_ConnectionAPI_Apps` | `specs/maintenance-connection-swagger.json` (**171 KB official Swagger 2.0 JSON**), `specs/mc-v7-help-docs.html` |
| 12 | **Brightly Asset Essentials** | `brightly-asset-essentials/` | `Marll22/CoreApi` | `specs/assetessentials-api-docs.html` (**522 KB official API docs**) |
| 13 | **FMX** | `fmx/` | `Marll22/example-api-attachment-download` | Verified tenant REST API docs (`/api/docs`) & attachment download pattern |
| 14 | **ServiceChannel** | `servicechannel/` | `Marll22/ServiceChannel.Api` | `specs/servicechannel-swagger-index.html`, `code/n8n-nodes-servicechannel/` (npm), `code/servicechannel-python-gitlab/` (GitLab) |
| 15 | **Fracttal One** | `fracttal-one/` | `Marll22/Integrations` | Verified 123 API contracts / 15 domain APIs, Fracttal IoT & HUB docs |
| 16 | **Eptura Asset (Hippo / ManagerPlus)** | `eptura-asset/` | *(Staged for companion repo)* | `specs/managerplus-api-extracted.txt` (official API v2 PDF), Hippo-to-Eptura data mapping |
| 17 | **TMA Systems (WebTMA 7)** | `webtma/` | `Marll22/WebTMAIntegration` | Verified WebTMA 7 Platform API Swagger path & API Role governance |
| 18 | **Nuvolo** | `nuvolo/` | `Marll22/Nuvolo-Implementation` | `specs/nuvolo-product-overview-extracted.txt` (15 KB official PDF), `specs/servicenow-sdk-llms.txt` (80 KB), `code/nuvolo-babel-preset-sn-ts/` (npm) |
| 19 | **eWorkOrders CMMS** | `eworkorders-cmms/` | *(Staged for companion repo)* | Verified official Postman REST API v1 (`https://api.eworkorders.com/v1`, `Authorization: Apikey`) |
| 20 | **MPulse CMMS (MPACT)** | `mpulse-cmms/` | *(Staged for companion repo)* | Verified MPACT Enterprise Add-On REST API & DataLink integration architecture |