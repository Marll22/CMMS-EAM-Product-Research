# Brightly Asset Essentials — API & Integration Reference

## 1. URL Structure, Auth & Pagination (verified from official Getting Started doc)
- **Base URL:** `https://assetessentials.dudesolutions.com/<CompanyName>/api/...`
- **Authentication:** `POST /api/login` with credentials -> returns an Authentication Token used on subsequent JSON requests.
- **Format:** Strictly JSON request & response payloads.
- **Pagination:** Query parameters `PageNumber` & `PageSize`; responses include pagination metadata (`HasNextPage`, `HasPreviousPage`, etc.).
- **Rate Limits:** No hard rate limits currently documented (subject to future enforcement).

## 2. Key Endpoints
- `POST /login` — Authenticate and retrieve token
- `/workorders` (`GET, POST, PUT, DELETE`) — Legacy v1 endpoint
- `/v2/workorders` (`POST, PUT, DELETE`) — v2 endpoint (paired with `/search` endpoints for querying)
- Full 522 KB API endpoint & model reference saved in `specs/assetessentials-api-docs.html`.

## 3. Imported public code in this repository
- `brightly-asset-essentials/repos/CoreApi/`, `brightly-asset-essentials/repos/AssetApi/`, `brightly-asset-essentials/repos/InventoryApi/`, `brightly-asset-essentials/repos/ReportApi/`, `brightly-asset-essentials/repos/SecurityApi/`, `brightly-asset-essentials/repos/EventApi/`.

## Verified Sources
- https://help.brightlysoftware.com/Content/API/AssetEssentials/Getting-Started.htm
- https://assetessentials.dudesolutions.com/Documents/APIDocuments.html