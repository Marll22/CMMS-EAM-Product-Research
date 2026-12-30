# CMMS / EAM Product Research (consolidated)

This repository is the single consolidated home for all CMMS/EAM product research, code, docs, and knowledge bases covering the 20 products below.

All new research, documentation, specs, and harvested code for these products goes into **this repository** going forward.

The previous per-product `Marll22` forks were merged into this repository on 2026-12-30 and are retired. Their full default-branch contents, including LICENSE/NOTICE files, now live under each product's `repos/` folder. Inventory, upstream URLs, licenses, import method, and file counts are in [`REPOS.md`](REPOS.md) and [`repos-manifest.json`](repos-manifest.json).

Bots and other consumers that previously read those forks should use this repository and the paths in `REPOS.md`.

`Marll22/Nuvolo-Implementation` was **not** imported and remains in place. The 14 Nuvolo documentation files added by [PR #7](https://github.com/Marll22/Nuvolo-Implementation/pull/7) were copied into [`nuvolo/docs/`](nuvolo/docs/).

## Structure per Product

Each product folder uses the existing slug naming (`maintainx/`, `upkeep/`, `limble-cmms/`, and so on).

- Imported forks: `<product-slug>/repos/<repo-name>/`
- Product research harvested into a primary fork: `<product-slug>/repos/<primary-fork>/product-research/`
  - `PRODUCT_OVERVIEW_AND_ARCHITECTURE.md`
  - `IMPLEMENTATION_AND_SETUP_GUIDE.md`
  - `API_AND_INTEGRATION_REFERENCE.md`
  - `specs/`, `code/`, `docs/`
- Oracle, Eptura, eWorkOrders, and MPulse research that was already in this repository remains at `<product-slug>/`
- Nuvolo harvested docs from PR #7: `nuvolo/docs/`

Catalogs:

- [`DOCS_AND_KB_CATALOG.md`](DOCS_AND_KB_CATALOG.md)
- [`REGISTRY_CODE_DISCOVERY.md`](REGISTRY_CODE_DISCOVERY.md)
- [`REPOS.md`](REPOS.md)

## Master Index (All 20 Products)

| # | Product | Local Folder | Research docs | Imported repos | Collected Specs & Public Code Highlights |
|---|---|---|---|---|---|
| 1 | **MaintainX** | `maintainx/` | `maintainx/repos/maintainx-mcp/product-research/` | `maintainx/repos/maintainx-mcp/`, `maintainx/repos/maintainx-api/`, `maintainx/repos/nodered-flow-ncd-to-maintainx/` | `product-research/code/pipedream-maintainx/` (npm), `product-research/code/corsair-maintainx/` (npm) |
| 2 | **UpKeep** | `upkeep/` | `upkeep/repos/upkeep-mcp/product-research/` | `upkeep/repos/upkeep-mcp/`, `upkeep/repos/pyupkeep/`, `upkeep/repos/upkeep-py/`, `upkeep/repos/UpKeep_Automation/` | `product-research/specs/upkeep-api-reference.html` (965 KB), `product-research/code/pipedream-upkeep/` (npm) |
| 3 | **Limble CMMS** | `limble-cmms/` | `limble-cmms/repos/limble-tree/product-research/` | `limble-cmms/repos/limble-tree/`, `limble-cmms/repos/LimbleConnector/`, `limble-cmms/repos/limble-mcp/`, `limble-cmms/repos/LimbleAPIIntegration/` | Verified API V2 Postman docs (regional + 21 CFR Part 11 base URLs, webhooks) |
| 4 | **Fiix CMMS** | `fiix-cmms/` | `fiix-cmms/repos/fiix-cmms-api/product-research/` | `fiix-cmms/repos/fiix-cmms-api/`, `fiix-cmms/repos/fiix-cmms-client-js/`, `fiix-cmms/repos/fiix-cmms-client-java/`, `fiix-cmms/repos/fiix-cmms-api-java-examples/`, `fiix-cmms/repos/serial-port-reader/`, `fiix-cmms/repos/node-JS-meter-reading-handler/`, `fiix-cmms/repos/python-fiix-cmms-client/`, `fiix-cmms/repos/FiixCmms.Client.Net/` | `product-research/specs/fiix-nosdk-guide.html` (74 KB), `product-research/code/fiix-cmms-client-npm/` (`fiix-cmms-client@2.41.0`) |
| 5 | **eMaint CMMS** | `emaint-cmms/` | `emaint-cmms/repos/eMaintAPIClient/product-research/` | `emaint-cmms/repos/eMaintAPIClient/` | Verified eMaint X4 API v2 docs (JWT + `Xt-UserAgent`, `/GetAnyData` joins) |
| 6 | **IBM Maximo Application Suite** | `ibm-maximo/` | `ibm-maximo/repos/maximo-scripting/product-research/` | `ibm-maximo/repos/maximo-scripting/`, `ibm-maximo/repos/cli/`, `ibm-maximo/repos/ansible-devops/`, `ibm-maximo/repos/vscode-autoscript-deploy/`, `ibm-maximo/repos/maximo-api-client-public/`, `ibm-maximo/repos/Max_autoscripts/` | `product-research/code/maximo-api-cookbook/` (incl. Postman collection), `product-research/code/openfn-language-maximo/` (npm), `product-research/code/maximo-mcp-server-npm/` (npm) |
| 7 | **SAP EAM (S/4HANA)** | `sap-eam/` | `sap-eam/repos/abap-platform-rap-products-for-maintenance-operations/product-research/` | `sap-eam/repos/abap-platform-rap-products-for-maintenance-operations/` | `product-research/specs/sap-eam-fiori-impl-guide-extracted.txt` (165 KB / 112-page 2025 Fiori Implementation Guide) |
| 8 | **Hexagon HxGN EAM** | `hexagon-hxgn-eam/` | `hexagon-hxgn-eam/repos/infor-eam/product-research/` | `hexagon-hxgn-eam/repos/infor-eam/`, `hexagon-hxgn-eam/repos/eam-light-backend/`, `hexagon-hxgn-eam/repos/eam-light-frontend/`, `hexagon-hxgn-eam/repos/eam-wshub-core/`, `hexagon-hxgn-eam/repos/eam-components/` | REST Web Services + SOAP (`MP` XML) + CERN EAM Light ecosystem |
| 9 | **Oracle Fusion Cloud Maintenance** | `oracle-fusion-cloud-maintenance/` | `oracle-fusion-cloud-maintenance/` | *(no imported fork)* | Verified Oracle 26D SCM Maintenance Work Orders REST API (`/fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders`) |
| 10 | **IFS Ultimo** | `ifs-ultimo/` | `ifs-ultimo/repos/HelloID-Conn-Prov-Target-Ultimo/product-research/` | `ifs-ultimo/repos/HelloID-Conn-Prov-Target-Ultimo/` | `product-research/specs/developer-ultimo-llms.txt` (11 KB), `product-research/specs/ultimo-rest-api-guide.md`, `product-research/code/UltimoSDK-nuget/` (NuGet `1.5.1`) |
| 11 | **Accruent Maintenance Connection / FAMIS 360** | `accruent-maintenance-connection/` | `accruent-maintenance-connection/repos/Maint_ConnectionAPI_Apps/product-research/` | `accruent-maintenance-connection/repos/Maint_ConnectionAPI_Apps/`, `accruent-maintenance-connection/repos/FAMIS360Integration/`, `accruent-maintenance-connection/repos/facility360_nodesdk/` | `product-research/specs/maintenance-connection-swagger.json` (**171 KB official Swagger 2.0 JSON**), `product-research/specs/mc-v7-help-docs.html` |
| 12 | **Brightly Asset Essentials** | `brightly-asset-essentials/` | `brightly-asset-essentials/repos/CoreApi/product-research/` | `brightly-asset-essentials/repos/CoreApi/`, `brightly-asset-essentials/repos/AssetApi/`, `brightly-asset-essentials/repos/InventoryApi/`, `brightly-asset-essentials/repos/ReportApi/`, `brightly-asset-essentials/repos/SecurityApi/`, `brightly-asset-essentials/repos/EventApi/` | `product-research/specs/assetessentials-api-docs.html` (**522 KB official API docs**) |
| 13 | **FMX** | `fmx/` | `fmx/repos/example-api-attachment-download/product-research/` | `fmx/repos/example-api-attachment-download/` | Verified tenant REST API docs (`/api/docs`) & attachment download pattern |
| 14 | **ServiceChannel** | `servicechannel/` | `servicechannel/repos/ServiceChannel.Api/product-research/` | `servicechannel/repos/ServiceChannel.Api/`, `servicechannel/repos/sc-workorders-mcp/`, `servicechannel/repos/FieldAdv.ServiceChannel.Webhooks/`, `servicechannel/repos/tap-servicechannel/` | `product-research/specs/servicechannel-swagger-index.html`, `product-research/code/n8n-nodes-servicechannel/` (npm), `product-research/code/servicechannel-python-gitlab/` (GitLab) |
| 15 | **Fracttal One** | `fracttal-one/` | `fracttal-one/repos/Integrations/product-research/` | `fracttal-one/repos/Integrations/` | Verified 123 API contracts / 15 domain APIs, Fracttal IoT & HUB docs |
| 16 | **Eptura Asset (Hippo / ManagerPlus)** | `eptura-asset/` | `eptura-asset/` | *(no imported fork)* | `specs/managerplus-api-extracted.txt` (official API v2 PDF), Hippo-to-Eptura data mapping |
| 17 | **TMA Systems (WebTMA 7)** | `webtma/` | `webtma/repos/WebTMAIntegration/product-research/` | `webtma/repos/WebTMAIntegration/` | Verified WebTMA 7 Platform API Swagger path & API Role governance |
| 18 | **Nuvolo** | `nuvolo/` | `nuvolo/docs/` | `nuvolo/repos/sincronia/`, `nuvolo/repos/servicenow-types/`, `nuvolo/repos/sn-socket/` | PR #7 docs in `nuvolo/docs/`. `Marll22/Nuvolo-Implementation` stays separate and was not imported. |
| 19 | **eWorkOrders CMMS** | `eworkorders-cmms/` | `eworkorders-cmms/` | *(no imported fork)* | Verified official Postman REST API v1 (`https://api.eworkorders.com/v1`, `Authorization: Apikey`) |
| 20 | **MPulse CMMS (MPACT)** | `mpulse-cmms/` | `mpulse-cmms/` | *(no imported fork)* | Verified MPACT Enterprise Add-On REST API & DataLink integration architecture |

## Retired forks and new paths

These 52 forks were imported and are retired. Full metadata is in [`REPOS.md`](REPOS.md).

| Product | Retired fork | New path |
| --- | --- | --- |
| MaintainX | [`Marll22/maintainx-mcp`](https://github.com/Marll22/maintainx-mcp) | [`maintainx/repos/maintainx-mcp/`](maintainx/repos/maintainx-mcp/) |
| MaintainX | [`Marll22/maintainx-api`](https://github.com/Marll22/maintainx-api) | [`maintainx/repos/maintainx-api/`](maintainx/repos/maintainx-api/) |
| MaintainX | [`Marll22/nodered-flow-ncd-to-maintainx`](https://github.com/Marll22/nodered-flow-ncd-to-maintainx) | [`maintainx/repos/nodered-flow-ncd-to-maintainx/`](maintainx/repos/nodered-flow-ncd-to-maintainx/) |
| UpKeep | [`Marll22/upkeep-mcp`](https://github.com/Marll22/upkeep-mcp) | [`upkeep/repos/upkeep-mcp/`](upkeep/repos/upkeep-mcp/) |
| UpKeep | [`Marll22/pyupkeep`](https://github.com/Marll22/pyupkeep) | [`upkeep/repos/pyupkeep/`](upkeep/repos/pyupkeep/) |
| UpKeep | [`Marll22/upkeep-py`](https://github.com/Marll22/upkeep-py) | [`upkeep/repos/upkeep-py/`](upkeep/repos/upkeep-py/) |
| UpKeep | [`Marll22/UpKeep_Automation`](https://github.com/Marll22/UpKeep_Automation) | [`upkeep/repos/UpKeep_Automation/`](upkeep/repos/UpKeep_Automation/) |
| Limble CMMS | [`Marll22/limble-tree`](https://github.com/Marll22/limble-tree) | [`limble-cmms/repos/limble-tree/`](limble-cmms/repos/limble-tree/) |
| Limble CMMS | [`Marll22/LimbleConnector`](https://github.com/Marll22/LimbleConnector) | [`limble-cmms/repos/LimbleConnector/`](limble-cmms/repos/LimbleConnector/) |
| Limble CMMS | [`Marll22/limble-mcp`](https://github.com/Marll22/limble-mcp) | [`limble-cmms/repos/limble-mcp/`](limble-cmms/repos/limble-mcp/) |
| Limble CMMS | [`Marll22/LimbleAPIIntegration`](https://github.com/Marll22/LimbleAPIIntegration) | [`limble-cmms/repos/LimbleAPIIntegration/`](limble-cmms/repos/LimbleAPIIntegration/) |
| Fiix CMMS | [`Marll22/fiix-cmms-client-js`](https://github.com/Marll22/fiix-cmms-client-js) | [`fiix-cmms/repos/fiix-cmms-client-js/`](fiix-cmms/repos/fiix-cmms-client-js/) |
| Fiix CMMS | [`Marll22/fiix-cmms-client-java`](https://github.com/Marll22/fiix-cmms-client-java) | [`fiix-cmms/repos/fiix-cmms-client-java/`](fiix-cmms/repos/fiix-cmms-client-java/) |
| Fiix CMMS | [`Marll22/fiix-cmms-api`](https://github.com/Marll22/fiix-cmms-api) | [`fiix-cmms/repos/fiix-cmms-api/`](fiix-cmms/repos/fiix-cmms-api/) |
| Fiix CMMS | [`Marll22/fiix-cmms-api-java-examples`](https://github.com/Marll22/fiix-cmms-api-java-examples) | [`fiix-cmms/repos/fiix-cmms-api-java-examples/`](fiix-cmms/repos/fiix-cmms-api-java-examples/) |
| Fiix CMMS | [`Marll22/serial-port-reader`](https://github.com/Marll22/serial-port-reader) | [`fiix-cmms/repos/serial-port-reader/`](fiix-cmms/repos/serial-port-reader/) |
| Fiix CMMS | [`Marll22/node-JS-meter-reading-handler`](https://github.com/Marll22/node-JS-meter-reading-handler) | [`fiix-cmms/repos/node-JS-meter-reading-handler/`](fiix-cmms/repos/node-JS-meter-reading-handler/) |
| Fiix CMMS | [`Marll22/python-fiix-cmms-client`](https://github.com/Marll22/python-fiix-cmms-client) | [`fiix-cmms/repos/python-fiix-cmms-client/`](fiix-cmms/repos/python-fiix-cmms-client/) |
| Fiix CMMS | [`Marll22/FiixCmms.Client.Net`](https://github.com/Marll22/FiixCmms.Client.Net) | [`fiix-cmms/repos/FiixCmms.Client.Net/`](fiix-cmms/repos/FiixCmms.Client.Net/) |
| eMaint CMMS | [`Marll22/eMaintAPIClient`](https://github.com/Marll22/eMaintAPIClient) | [`emaint-cmms/repos/eMaintAPIClient/`](emaint-cmms/repos/eMaintAPIClient/) |
| IBM Maximo | [`Marll22/maximo-scripting`](https://github.com/Marll22/maximo-scripting) | [`ibm-maximo/repos/maximo-scripting/`](ibm-maximo/repos/maximo-scripting/) |
| IBM Maximo | [`Marll22/cli`](https://github.com/Marll22/cli) | [`ibm-maximo/repos/cli/`](ibm-maximo/repos/cli/) |
| IBM Maximo | [`Marll22/ansible-devops`](https://github.com/Marll22/ansible-devops) | [`ibm-maximo/repos/ansible-devops/`](ibm-maximo/repos/ansible-devops/) |
| IBM Maximo | [`Marll22/vscode-autoscript-deploy`](https://github.com/Marll22/vscode-autoscript-deploy) | [`ibm-maximo/repos/vscode-autoscript-deploy/`](ibm-maximo/repos/vscode-autoscript-deploy/) |
| IBM Maximo | [`Marll22/maximo-api-client-public`](https://github.com/Marll22/maximo-api-client-public) | [`ibm-maximo/repos/maximo-api-client-public/`](ibm-maximo/repos/maximo-api-client-public/) |
| IBM Maximo | [`Marll22/Max_autoscripts`](https://github.com/Marll22/Max_autoscripts) | [`ibm-maximo/repos/Max_autoscripts/`](ibm-maximo/repos/Max_autoscripts/) |
| SAP EAM | [`Marll22/abap-platform-rap-products-for-maintenance-operations`](https://github.com/Marll22/abap-platform-rap-products-for-maintenance-operations) | [`sap-eam/repos/abap-platform-rap-products-for-maintenance-operations/`](sap-eam/repos/abap-platform-rap-products-for-maintenance-operations/) |
| Hexagon HxGN EAM / Infor EAM | [`Marll22/eam-light-backend`](https://github.com/Marll22/eam-light-backend) | [`hexagon-hxgn-eam/repos/eam-light-backend/`](hexagon-hxgn-eam/repos/eam-light-backend/) |
| Hexagon HxGN EAM / Infor EAM | [`Marll22/eam-light-frontend`](https://github.com/Marll22/eam-light-frontend) | [`hexagon-hxgn-eam/repos/eam-light-frontend/`](hexagon-hxgn-eam/repos/eam-light-frontend/) |
| Hexagon HxGN EAM / Infor EAM | [`Marll22/eam-wshub-core`](https://github.com/Marll22/eam-wshub-core) | [`hexagon-hxgn-eam/repos/eam-wshub-core/`](hexagon-hxgn-eam/repos/eam-wshub-core/) |
| Hexagon HxGN EAM / Infor EAM | [`Marll22/eam-components`](https://github.com/Marll22/eam-components) | [`hexagon-hxgn-eam/repos/eam-components/`](hexagon-hxgn-eam/repos/eam-components/) |
| Hexagon HxGN EAM / Infor EAM | [`Marll22/infor-eam`](https://github.com/Marll22/infor-eam) | [`hexagon-hxgn-eam/repos/infor-eam/`](hexagon-hxgn-eam/repos/infor-eam/) |
| IFS Ultimo | [`Marll22/HelloID-Conn-Prov-Target-Ultimo`](https://github.com/Marll22/HelloID-Conn-Prov-Target-Ultimo) | [`ifs-ultimo/repos/HelloID-Conn-Prov-Target-Ultimo/`](ifs-ultimo/repos/HelloID-Conn-Prov-Target-Ultimo/) |
| Accruent Maintenance Connection / FAMIS 360 | [`Marll22/Maint_ConnectionAPI_Apps`](https://github.com/Marll22/Maint_ConnectionAPI_Apps) | [`accruent-maintenance-connection/repos/Maint_ConnectionAPI_Apps/`](accruent-maintenance-connection/repos/Maint_ConnectionAPI_Apps/) |
| Accruent Maintenance Connection / FAMIS 360 | [`Marll22/FAMIS360Integration`](https://github.com/Marll22/FAMIS360Integration) | [`accruent-maintenance-connection/repos/FAMIS360Integration/`](accruent-maintenance-connection/repos/FAMIS360Integration/) |
| Accruent Maintenance Connection / FAMIS 360 | [`Marll22/facility360_nodesdk`](https://github.com/Marll22/facility360_nodesdk) | [`accruent-maintenance-connection/repos/facility360_nodesdk/`](accruent-maintenance-connection/repos/facility360_nodesdk/) |
| Brightly Asset Essentials | [`Marll22/CoreApi`](https://github.com/Marll22/CoreApi) | [`brightly-asset-essentials/repos/CoreApi/`](brightly-asset-essentials/repos/CoreApi/) |
| Brightly Asset Essentials | [`Marll22/AssetApi`](https://github.com/Marll22/AssetApi) | [`brightly-asset-essentials/repos/AssetApi/`](brightly-asset-essentials/repos/AssetApi/) |
| Brightly Asset Essentials | [`Marll22/InventoryApi`](https://github.com/Marll22/InventoryApi) | [`brightly-asset-essentials/repos/InventoryApi/`](brightly-asset-essentials/repos/InventoryApi/) |
| Brightly Asset Essentials | [`Marll22/ReportApi`](https://github.com/Marll22/ReportApi) | [`brightly-asset-essentials/repos/ReportApi/`](brightly-asset-essentials/repos/ReportApi/) |
| Brightly Asset Essentials | [`Marll22/SecurityApi`](https://github.com/Marll22/SecurityApi) | [`brightly-asset-essentials/repos/SecurityApi/`](brightly-asset-essentials/repos/SecurityApi/) |
| Brightly Asset Essentials | [`Marll22/EventApi`](https://github.com/Marll22/EventApi) | [`brightly-asset-essentials/repos/EventApi/`](brightly-asset-essentials/repos/EventApi/) |
| FMX | [`Marll22/example-api-attachment-download`](https://github.com/Marll22/example-api-attachment-download) | [`fmx/repos/example-api-attachment-download/`](fmx/repos/example-api-attachment-download/) |
| ServiceChannel | [`Marll22/sc-workorders-mcp`](https://github.com/Marll22/sc-workorders-mcp) | [`servicechannel/repos/sc-workorders-mcp/`](servicechannel/repos/sc-workorders-mcp/) |
| ServiceChannel | [`Marll22/ServiceChannel.Api`](https://github.com/Marll22/ServiceChannel.Api) | [`servicechannel/repos/ServiceChannel.Api/`](servicechannel/repos/ServiceChannel.Api/) |
| ServiceChannel | [`Marll22/FieldAdv.ServiceChannel.Webhooks`](https://github.com/Marll22/FieldAdv.ServiceChannel.Webhooks) | [`servicechannel/repos/FieldAdv.ServiceChannel.Webhooks/`](servicechannel/repos/FieldAdv.ServiceChannel.Webhooks/) |
| ServiceChannel | [`Marll22/tap-servicechannel`](https://github.com/Marll22/tap-servicechannel) | [`servicechannel/repos/tap-servicechannel/`](servicechannel/repos/tap-servicechannel/) |
| Fracttal One | [`Marll22/Integrations`](https://github.com/Marll22/Integrations) | [`fracttal-one/repos/Integrations/`](fracttal-one/repos/Integrations/) |
| TMA Systems (WebTMA) | [`Marll22/WebTMAIntegration`](https://github.com/Marll22/WebTMAIntegration) | [`webtma/repos/WebTMAIntegration/`](webtma/repos/WebTMAIntegration/) |
| Nuvolo | [`Marll22/sincronia`](https://github.com/Marll22/sincronia) | [`nuvolo/repos/sincronia/`](nuvolo/repos/sincronia/) |
| Nuvolo | [`Marll22/servicenow-types`](https://github.com/Marll22/servicenow-types) | [`nuvolo/repos/servicenow-types/`](nuvolo/repos/servicenow-types/) |
| Nuvolo | [`Marll22/sn-socket`](https://github.com/Marll22/sn-socket) | [`nuvolo/repos/sn-socket/`](nuvolo/repos/sn-socket/) |
