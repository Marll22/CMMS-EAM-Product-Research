################################################################################
# Script: mrline.itemnum.listfilter.py
# Description: Field validator for MRLINE.ITEMNUM attribute
#              Filters item lookup to exclude PENDING and OBSOLETE items
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) Line Item Management
#   - Module: Material Request (MR) Management
#   - Purpose: Restricts item selection to active items only, preventing
#     selection of items in transitional or end-of-life status
#   - SC-6.15 Item Status Extension implementation
#
# Business Logic:
#   - Restricts item list to exclude items in PENDING or OBSOLETE status
#   - Checks itemorginfo table for organization-specific item status
#   - Uses TMG_ITEMSTATUS synonym domain for status validation
#   - Ensures only active, usable items appear in MR line item lookups
#
# Launch Points:
#   1. SCMRLINEITEMNUM_LIST (MRLINE.ITEMNUM, RETRIEVE_LIST)
#
# History:
#   Date       Developer  Description
#   ---------- ---------- -------------------------------------------------------
#   2025-01-18 SDK        Converted from TMG_FldMRLineItemnum.java
#                         (SC-6.15 Item Status Extension)
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    ############################################################################
    # Main script logic
    ############################################################################
    
    # Get the MR line Mbo
    mrline = mbo
    
    # Get organization ID from the MR line
    orgid = mrline.getString("ORGID")
    
    # Build SQL to restrict items in PENDING or OBSOLETE status
    # Query itemorginfo for items with valid status in the current organization
    sql_where = (
        "itemnum in ("
        "select itemnum from itemorginfo "
        "where orgid = '" + orgid + "' "
        "and status not in ("
        "select value from synonymdomain "
        "where domainid = 'TMG_ITEMSTATUS' "
        "and maxvalue in ('PENDING', 'OBSOLETE')"
        ")"
        ")"
    )
    
    # Apply the filter to the list
    listWhere = sql_where

except Exception as e:
    logger.error("Error in mrline.itemnum.listfilter: %s", str(e))
    raise

################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "mrline.itemnum.listfilter",
    "description": "Filters MR line item lookup to exclude inactive items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINEITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter items to exclude PENDING and OBSOLETE status",
            "objectName": "MRLINE",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
