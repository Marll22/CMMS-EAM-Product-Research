# CMMS / EAM Public Registry Code Discovery (beyond GitHub)

Compiled **December 23, 2026**. Scope: public package registries and code hosts other than GitHub — npm, PyPI, NuGet, Maven Central, Packagist, RubyGems, crates.io, PowerShell Gallery, Terraform Registry, Docker Hub metadata, and GitLab public projects. Only publicly published packages/repositories were used. No live commercial instances were accessed.

Previously captured code (see `README.md`) was not duplicated.

## New verified code added (25 codebases, 6 products)

| Product | Local path | Package / repo | Registry | Version | License | Files | Source URL | What it contains |
|---|---|---|---|---|---|---|---|---|
| SAP EAM | `sap-eam/code/sap-cloud-sdk-s4hana-odata-pm-onpremise/` | `com.sap.cloud.sdk.s4hana:s4hana-api-odata-onpremise` (PM subset) | Maven Central | 4.32.0 | SAP Developer License | 641 | https://repo1.maven.org/maven2/com/sap/cloud/sdk/s4hana/s4hana-api-odata-onpremise/4.32.0/s4hana-api-odata-onpremise-4.32.0-sources.jar | SAP-generated Java VDM client sources for S/4HANA OData V2 PM APIs: Maintenance Order (165 files), Maintenance Plan, Maintenance Item, Maintenance Notification, Maintenance Order Operation Confirmation, Maintenance BOM, Equipment, Functional Location |
| SAP EAM | `sap-eam/code/sap-cloud-sdk-s4hana-odatav4-pm-onpremise/` | `com.sap.cloud.sdk.s4hana:s4hana-api-odata-v4-onpremise` (PM subset) | Maven Central | 4.32.0 | SAP Developer License | 32 | https://repo1.maven.org/maven2/com/sap/cloud/sdk/s4hana/s4hana-api-odata-v4-onpremise/4.32.0/s4hana-api-odata-v4-onpremise-4.32.0-sources.jar | Java VDM client sources for OData V4 PM APIs: Maintenance Task List, Equipment Hierarchy, Functional Location Hierarchy, Measuring Point, Measurement Document |
| SAP EAM | `sap-eam/code/dbt-sap-pm-co-gitlab/` | `pessoal-group8065644/dbt-sap-pm-co` | GitLab | HEAD | none stated | 44 | https://gitlab.com/pessoal-group8065644/dbt-sap-pm-co | dbt star-schema models over SAP PM/CO tables (EQUI, IFLOT, QMEL, AUFK, AFIH, COBK, COEP): equipment, functional location, maintenance order/notification and cost facts; synthetic data |
| TMA Systems / WebTMA | `webtma/code/ucb_tma_interface-packagist/` | `cu-boulder/ucb_tma_interface` | Packagist (source: github.com/CuBoulder/ucb_tma_interface) | dev-main @ c04ac1a | GPL-2.0-or-later | 81 | https://packagist.org/packages/cu-boulder/ucb_tma_interface | Drupal module integrating CU Boulder's "Fix It" request webforms with the WebTMA Platform API v7: JWT platform connector, request controllers, webform handler, facility/building/area/task sync, seed data |
| Fiix CMMS | `fiix-cmms/code/ellipsis-fiix-npm/` | `ellipsis-fiix` | npm | 0.3.0 | MIT | 11 | https://www.npmjs.com/package/ellipsis-fiix | Ellipsis.ai Fiix API helper: SDK wrapper plus work orders, assets, locations, users, files modules |
| Fiix CMMS | `fiix-cmms/code/ruby-fiix-cmms-client-rubygems/` | `ruby-fiix-cmms-client` | RubyGems | 0.2.0 | MIT | 15 | https://rubygems.org/gems/ruby-fiix-cmms-client | Ruby client for Fiix CMMS JSON API: auth/HMAC, API client, configuration, errors, response handling, RBS signatures |
| MaintainX | `maintainx/code/slates-maintainx-npm/` | `@slates-integrations/maintainx` | npm | 0.3.0 | none stated | 9 | https://www.npmjs.com/package/@slates-integrations/maintainx | MaintainX integration (compiled) plus `docs/SPEC.md` describing API auth, org scoping, and work order/request, asset, location, part, meter, PO, vendor workflows |
| MaintainX | `maintainx/code/keystroke-maintainx-npm/` | `@keystrokehq/maintainx` | npm | 0.1.6 | none stated | 274 | https://www.npmjs.com/package/@keystrokehq/maintainx | Keystroke MaintainX integration: compiled action catalog (list/create/update/delete for work orders, assets, categories, locations, vendors, teams, procedure templates, costs) |
| MaintainX | `maintainx/code/maintainx-skill-pack-npm/` | `@intentsolutionsio/maintainx-pack` | npm | 1.0.2 | MIT | 50 | https://www.npmjs.com/package/@intentsolutionsio/maintainx-pack | 24 MaintainX integration skill guides (hello world, data handling, rate limits, RBAC, deploy, observability, etc.) in Markdown |
| IBM Maximo | `ibm-maximo/code/maximo-restclient-maven/` | `com.ibm.maximo:maximo-restclient` | Maven Central | 1.0.2 | Apache-2.0 | 16 | https://repo1.maven.org/maven2/com/ibm/maximo/maximo-restclient/1.0.2/maximo-restclient-1.0.2-sources.jar | Official IBM Java OSLC/REST client sources: MaximoConnector, ResourceSet, Resource, QueryWhere/QuerySelect, attachments, bulk processor, saved queries |
| IBM Maximo | `ibm-maximo/code/ibm-maximo-api-npm/` | `ibm-maximo-api` | npm | 1.0.15 | MIT | 15 | https://www.npmjs.com/package/ibm-maximo-api | High-level Node API for Maximo REST: resource sets/objects, CRUD/fetch/schema/related/auth connectors, attachments |
| IBM Maximo | `ibm-maximo/code/maximo-rest-client-npm/` | `maximo-rest-client` | npm | 2.0.0 | MIT | 19 | https://www.npmjs.com/package/maximo-rest-client | TypeScript REST client for Maximo (MaximoClient, auth schemes, options, errors) |
| IBM Maximo | `ibm-maximo/code/maximodev-cli-npm/` | `maximodev-cli` | npm | 1.0.12 | MIT | 182 | https://www.npmjs.com/package/maximodev-cli | IBM Maximo developer CLI (ibm-maximo-dev): scaffolding add-ons, app extensions/MBOs, domains, DBCs, unit tests, templates |
| IBM Maximo | `ibm-maximo/code/node-red-contrib-ibm-maximo-oslc-api-npm/` | `node-red-contrib-ibm-maximo-oslc-api` | npm | 0.1.5 | Apache-2.0 | 25 | https://www.npmjs.com/package/node-red-contrib-ibm-maximo-oslc-api | Node-RED nodes for Maximo OSLC API: connection, retrieve, create, update, delete |
| IBM Maximo | `ibm-maximo/code/node-red-contrib-ibm-maximo-rest-api-npm/` | `node-red-contrib-ibm-maximo-rest-api` | npm | 0.2.0 | Apache-2.0 | 27 | https://www.npmjs.com/package/node-red-contrib-ibm-maximo-rest-api | Node-RED Maximo REST API nodes (fork of the OSLC nodes); includes a public IBM SSL certificate (no private key) |
| IBM Maximo | `ibm-maximo/code/comp.maximo.common.npm-maximo-calls-npm/` | `comp.maximo.common.npm-maximo-calls` | npm | 1.0.29 | ISC | 8 | https://www.npmjs.com/package/comp.maximo.common.npm-maximo-calls | TypeScript helper (MaximoCalls) for calling the Maximo API |
| IBM Maximo | `ibm-maximo/code/vertigis-workflow-activities-maximo-npm/` | `@vertigis/workflow-activities-maximo` | npm | 2.0.0 | MIT | 5 | https://www.npmjs.com/package/@vertigis/workflow-activities-maximo | VertiGIS Studio Workflow activity pack for Maximo (bundled main.js + activitypack.json) |
| IBM Maximo | `ibm-maximo/code/sks-maximo-utils-npm/` | `sks-maximo-utils` | npm | 1.2.1 | ISC | 54 | https://www.npmjs.com/package/sks-maximo-utils | Maximo helper tools for updating table structures and data: CLI, web UI, import spec |
| IBM Maximo | `ibm-maximo/code/maximo-enterprise-mcp-pypi/` | `maximo-enterprise-mcp` | PyPI | 1.1.0 | Apache-2.0 | 64 | https://pypi.org/project/maximo-enterprise-mcp/ | MCP server for IBM Maximo: OSLC client, object registry, tool catalog, auth/JWT, RBAC, audit, PII masking, tests |
| IBM Maximo | `ibm-maximo/code/maximo-gui-connector-pypi/` | `maximo-gui-connector` | PyPI | 0.7.10 | MIT | 17 | https://pypi.org/project/maximo-gui-connector/ | Python library for scripting/automating the Maximo web UI |
| IBM Maximo | `ibm-maximo/code/maximo-query-packagist/` | `networkrailbusinesssystems/maximo-query` | Packagist (source: github.com/Network-Rail-Business-Systems/maximo-query) | dev-main @ 9d9d811 | MIT | 49 | https://packagist.org/packages/networkrailbusinesssystems/maximo-query | Laravel package for Maximo REST API: query builder (where/select/order/pagination), HTTP/auth, attachments, tests |
| IBM Maximo | `ibm-maximo/code/mas-manage-docs-mcp-npm/` | `mas-manage-docs-mcp` | npm | 1.0.1 | none stated | 8 | https://www.npmjs.com/package/mas-manage-docs-mcp | Unofficial MCP server that searches/reads IBM Maximo Manage documentation (docs lookup only, compiled) |
| IBM Maximo | `ibm-maximo/code/mas-core-docs-mcp-npm/` | `mas-core-docs-mcp` | npm | 1.0.2 | none stated | 8 | https://www.npmjs.com/package/mas-core-docs-mcp | Unofficial MCP server for MAS Core documentation (docs lookup only, compiled) |
| Nuvolo | `nuvolo/code/nuvolo-webpack-config-npm/` | `@nuvolo/webpack-config` | npm | 0.1.4 | GPL-3.0 | 3 | https://www.npmjs.com/package/@nuvolo/webpack-config | Nuvolo webpack build configuration (from nuvolo/dev-env) |
| Nuvolo | `nuvolo/code/nuvolo-eslint-config-npm/` | `@nuvolo/eslint-config` | npm | 0.1.7-alpha.5 | GPL-3.0 | 3 | https://www.npmjs.com/package/@nuvolo/eslint-config | Nuvolo ESLint configuration (from nuvolo/dev-env) |

## Found but deliberately NOT added
- `@themaximoguys/maximo-mcp` (npm 2.0.0): proprietary license that forbids copying and redistribution.
- `MasonWest/maintainx-dash` (GitLab): "recovered" internal customer dashboard containing a committed admin password hash; not a clean SDK.
- `dmaciul/limble-takehome` (GitLab): DevOps take-home (EKS/WordPress Terraform), unrelated to the Limble product.
- `ripndip121/MaintDataGrabber` (GitLab): only README + LICENSE, no code.
- `mcc-cms` (npm): marketing-site CMS for maintenanceconnection.ca, not the CMMS.
- `accruent_ems_node` (npm): Accruent EMS (event/space scheduling), a different product from Maintenance Connection/FAMIS 360.
- `@dudesolutions/autodude-webdriver`, `@dudesolutions/dudewind` (npm): Dude Solutions test framework / CSS utilities, not Asset Essentials.
- `eptura-jira-mcp-server` (npm): Jira MCP server that happens to target eptura.atlassian.net; not Eptura Asset.
- `AutocoreEmaint*` (NuGet): compiled AutoCore DLLs, no source, not eMaint CMMS.
- `Goffo.OracleFusion.Api.*`, CData Oracle Fusion drivers (NuGet): generic Fusion HTTP helpers / commercial compiled drivers, not Maintenance.
- Oracle Fusion ERP/HCM connectors (npm n8n, Activepieces, Slates, Rytass) and `mcp-oraclefusion`, `oracle-fusion-purchasing-mcp` (PyPI): ERP/HCM/Purchasing only; none reference Maintenance.
- Generic SAP connectors (`@pipedream/sap_s_4hana_cloud`, `n8n-nodes-sap*`, Prismatic SAP ECC): no maintenance content.
- Name collisions ignored: Akamai/SOASTA mPulse, MPACT compilers, Delphi FMX, FAMIS (Texas A&M), Hippo CMS/Aptos, Telegram TMA, Brightly CMS, WP Ultimo, Ultimo Rust framework, Nuvolos.

## Products still with zero unpacked public code
Limble CMMS (npm only has `@limble/limble-tree`, the same UI library already forked from GitHub), eMaint CMMS, Hexagon HxGN EAM / Infor EAM, Oracle Fusion Cloud Maintenance, Accruent Maintenance Connection / FAMIS 360, Brightly Asset Essentials, FMX, Fracttal One, Eptura Asset, eWorkOrders CMMS, MPulse CMMS.

## Coverage gaps
- GitLab API/web and Codeberg API returned HTTP 429 (rate limited) for part of the session; GitLab projects were checked by `git clone` where possible, but `apiopenstudio/processors/connector-maintain-x` and `jaime.cabezas/prototipo-sappm` could not be retrieved (clone asked for credentials or the project is gone).
- Bitbucket's public repository listing API returned 404 (retired); Bitbucket was only checked via web search.
- PowerShell Gallery search returned unfiltered listings; no product-specific modules surfaced.
