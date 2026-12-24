# Bill maintenance work orders

- **Source URL:** https://docs.oracle.com/en/cloud/saas/readiness/scm/27a/maint27a/27A-maintenance-wn-f51962.htm
- **Source Type:** Third-Party (Partner/Community/Technical)
- **Format:** WebFetch (extracted Markdown)
- **Retrieved:** 2026-12-23

---

Page image: https://docs.oracle.com/en/cloud/saas/readiness/scm/27a/maint27a/images/F51962_1.png

Bill maintenance work orders

# Bill maintenance work orders

Oracle Maintenance Cloud now supports work order billing, enabling maintenance teams to charge internal or external customers for maintenance services.

Charge maintenance services to the internal or external customer receiving the work as defined in Fusion Pricing. Work order billing generates charges and invoices, eliminates the need for manual spreadsheets and journal entries, simplifies reconciliation, improves cost allocation accuracy, and gives stakeholders a clear view of maintenance usage.

Run the Generate Service Charges for Maintenance Work Orders scheduled process for a single work order or a group of completed work orders in a maintenance organization: 

1. Select a maintenance organization. 
2. Enter a work order to process that work order, or select a work order status for bulk processing. When a work order is entered, the process ignores the status, type, and subtype filters, and validates the selected organization.
3. Optionally filter by Work Order Type and Work Order Subtype.

Schedule new process: Generate Service Charges for Maintenance Work Orders

Maintenance work order billing parameters: Work Order Status selected

The process creates a maintenance work order charge header and associated charge lines, and uses the customer and bill-to information from the work order asset. Missing bill-to account or address information is derived from customer records when available.

In the Work Order Charges UI, review, edit and add any additional parts, labor, expense, and fixed charges. Drill down on the document number to open the associated maintenance work order. Select Post Charges and Close to submit charges for invoice creation.

Work Order Charges UI

Improve cost recovery and transparency for maintenance services and reduce manual reconciliation effort.

## Steps to enable and configure

1. Set up internal and external entities as customers in Oracle Trading Community Architecture (TCA).
2. Set up pricing in Fusion Pricing for the items that will be used to create service charges..
3. Assign service billing types (parts, labor, expense,and fixed charge) to the items that will be used to create service charges.
4. Set up service activities for the maintenance billing business process, delivered as Maintenance Work Order Billing, with billing types for the items that will be used along with this service activity to create the charge lines..
5. Set the site-level profile option, Maintenance Work Order Part Usage Charge Service Activity Code (ORA_RCL_DEF_MNT_SAC_ISSUE) to a maintenance service activity with the transaction category of Order. (Default value is null.)
6. Set the site-level profile option, Maintenance Work Order Part Recovery Charge Service Activity Code (ORA_RCL_DEF_MNT_SAC_RECOVER) to a maintenance service activity with the transaction category of Return. (Default value is null.)
7. Create the resource-to-item mappings and resource activity mappings needed to create charge lines from maintenance work order resource transactions.
8. Ensure that the internal or external TCA customer billing information is added to the asset. 

## Tips and considerations

- Charges are generated only once for each maintenance work order. The process doesn’t generate additional charges for transactions added after the initial charge generation.
- Customer bill-to information must be added to the asset.
- Part charges can’t be added in the Work Order Charges UI for a maintenance work order. On an existing part line, only values for Activity, Bill-to Customer, Bill-to Account, and Bill-to Address can be changed.
- The Start Time and End Time are optional when editing generated maintenance labor charges. Enter both dates and times to change the quantity. Both are required when adding a labor line.

## Access requirements

Users need all of the following privileges to access this feature. Privilege marked as New was introduced in this update.

| Privilege Status | Privilege Name and Code |
| --- | --- |
| New | Create Service Charges for Maintenance Work Orders RCL_MNT_WORK_ORDER_CHARGES_PRIV |
| Previously delivered | Access Account Sites Using Web Service RCL_ACCESS_ACCOUNTSITES_BY_SERVICE_PRIV |
| Previously delivered | Access Accounts Using Web Service RCL_ACCESS_ACCOUNTS_BY_SERVICE_PRIV |
| Previously delivered | Access Activities Using Web Service RCL_ACCESS_ACTIVITIES_BY_SERVICE_PRIV |
| Previously delivered | Access Addresses Using Web Service RCL_ACCESS_ADDRESSES_BY_SERVICE_PRIV |
| Previously delivered | Access Asset Hierarchy Using Web Service RCL_ACCESS_ASSET_HIERARCHIES_BY_SERVICE_PRIV |
| Previously delivered | Access Billing Types Using Web Service RCL_ACCESS_BILLING_TYPES_BY_SERVICE_PRIV |
| Previously delivered | Access Manual Adjustments Basis Using Web Service RCL_ACCESS_MANUAL_ADJUSTMENTS_BASIS_BY_SERVICE_PRIV |
| Previously delivered | Access Service Activities Using Web Service RCL_ACCESS_SERVICE_ACTIVITIES_BY_SERVICE_PRIV |
| Previously delivered | Access Work Order Charges Details for Administrator RCL_ADMIN_CREATE_EDIT_DEBRIEF_DETAILS_PRIV |
| Previously delivered | Access Work Order Charges Header for Administrator RCL_ADMIN_CREATE_EDIT_DEBRIEF_HEADER_PRIV |
| Previously delivered | Access Work Order Charges Search RCL_WORK_ORDER_CHARGES_PRIV |
| Previously delivered | Create Sales Order Requests Using REST Services FOM_SALES_ORDER_REQUEST_REST_POST_PRIV |
| Previously delivered | Create Sales Orders Using REST Services FOM_SALES_ORDER_REST_POST_PRIV |
| Previously delivered | Get Maintenance Work Orders By Service MNT_GET_MAINTENANCE_WORK_ORDER_MATERIALS_BY_SERVICE_PRIV |
| Previously delivered | Import Order FOM_IMPORT_ORDER_PRIV |
| Previously delivered | Manage Auto Processing Rule RCL_AUTO_PROCESSING_RULES_PRIV |
| Previously delivered | Manage Manual Price Adjustments Using Web Service RCL_MANUAL_PRICE_ADJUSTMENTS_BY_SERVICE_PRIV |
| Previously delivered | Manage Resource to Item Mapping RCL_RESOURCE_ITEM_MAPS_PRIV |
| Previously delivered | Manage Trading Partner Item Reference EGP_MANAGE_TRADING_PARTNER_ITEM_REFERENCE_PRIV |
| Previously delivered | Review Maintenance Dispatch List MNT_REVIEW_MAINTENANCE_DISPATCH_LIST_PRIV |
| Previously delivered | Setup Billing Types RCL_BILLING_TYPES_SETUP_PRIV |
| Previously delivered | Setup Service Activities RCL_SERVICE_ACTIVITIES_SETUP_PRIV |
| Previously delivered | Submit Automatic Posting of Debrief Charges RCL_AUTOPROCEES_DEBRIEF_CHARGES_PRIV |
| Previously delivered | Update Sales Orders Using REST Services FOM_SALES_ORDER_REST_PATCH_PRIV |
| Previously delivered | View Global Inventory Organizations List of Values by Web Service RCS_GLOBAL_VIEW_INV_ORG_LOV_WEB_SERVICE_PRIV |
| Previously delivered | View Inventory Organizations List of Values by Web Service RCS_VIEW_INV_ORG_LOV_WEB_SERVICE_PRIV |
| Previously delivered | View Item Lot and Item Serial List of Values by Web Service INV_VIEW_LOT_SERIAL_LOV_WEB_SERVICE_PRIV |
| Previously delivered | View Orders FOM_VIEW_ORDERS_PRIV |
| Previously delivered | View Subinventory and Locator List of Values by Web Service INV_VIEW_SUBINVENTORY_LOCATOR_LOV_WEB_SERVICE_PRIV |
| Previously delivered | View Trading Community Organization HZ_VIEW_TRADING_COMMUNITY_ORGANIZATION_PRIV |
| Previously delivered | View Trading Community Person HZ_VIEW_TRADING_COMMUNITY_PERSON_PRIV |