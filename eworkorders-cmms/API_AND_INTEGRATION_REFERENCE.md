# eWorkOrders CMMS — API & Integration Reference

## 1. Endpoint & Authentication (verified from official eWorkOrders Postman Docs)
- **Base URL:** `https://api.eworkorders.com/v1`
- **Authentication:** Custom API Key header format: `Authorization: Apikey {Username:APIKey}`.
- **Access Scoping:** Multiple API keys can be generated per account with different permission levels.
- **Capabilities:** Query database entities (e.g., meters, assets, work orders) and write/ingest operational data (e.g., meter readings, IoT/BMS triggers).

## Verified Sources
- https://documenter.getpostman.com/view/3890835/RVnZhy9Z
- https://eworkorders.com/system-integration/