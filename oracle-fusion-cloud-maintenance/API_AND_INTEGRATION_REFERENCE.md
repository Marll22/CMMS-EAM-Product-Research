# Oracle Fusion Cloud Maintenance — API & Integration Reference

## 1. Base Path & Authentication
- **Base URL Pattern:** `https://<pod-hostname>/fscmRestApi/resources/11.13.18.05/...`
- **Authentication:** OAuth 2.0 (Bearer JWT via Oracle IDCS / OCI IAM) or HTTP Basic Auth for integration users.
- **Query Capabilities:** Oracle ADF REST conventions (`q=...` finder/filter expressions, `fields=...`, `expand=...`, `limit`, `offset`, `onlyData=true`).

## 2. Verified Maintenance Work Orders REST Endpoints (26D)
- `GET /fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders` — List work orders
- `POST /fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders` — Create work order
- `GET/PATCH /fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders/{WorkOrderId}` — Read/update work order
- `POST /fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders/action/createConditionBasedWorkOrders` — Trigger condition-based WOs
- `POST /fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders/action/copyWorkOrder` — Clone an existing WO
- `POST /fscmRestApi/resources/11.13.18.05/maintenanceWorkOrders/action/manageResourceAssignment` — Assign/unassign users to operation resources
- Child resources: Operations, Operation Materials, Operation Resources, Resource Instances, Document References, and Header/Project/Operation/Material Flexfields.

## Verified Sources
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/fasrp/api-maintenance-maintenance-work-orders.html
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faumm/how-you-manage-maintenance-work-orders-using-rest-api.html