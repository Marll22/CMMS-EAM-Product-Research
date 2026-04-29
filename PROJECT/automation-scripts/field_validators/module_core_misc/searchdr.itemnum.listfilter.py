################################################################################
# Script: searchdr.itemnum.listfilter.py
# Description: Field validator for SEARCHDR.ITEMNUM attribute
#              Filters item lookup to exclude PENDING and OBSOLETE items
#
# PWC Business Context:
#   - Business Area: Direct Requisition (DR) Search and Item Management
#   - Module: Material Request (MR) Management - DR Search Dialog
#   - Purpose: Restricts DR item search to active items only
#   - SC-6.15 Item Status Extension implementation
#   - Ensures direct requisitions reference valid, active items
#
# Business Logic:
#   - Restricts item list to exclude items in PENDING or OBSOLETE status
#   - Checks itemorginfo table for organization-specific item status
#   - Uses TMG_ITEMSTATUS synonym domain for status validation
#   - Prevents creation of DRs with invalid items
#
# Launch Points:
#   1. SCSEARCHDRITEMNUM_LIST (SEARCHDR.ITEMNUM, RETRIEVE_LIST)
#
# History:
#   Date       Developer  Description
#   ---------- ---------- -------------------------------------------------------
#   2025-01-18 SDK        Converted from TMG_FldSearchDRItemnum.java
#                         (SC-6.15 Item Status Extension)
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    ############################################################################
    # Main script logic
    ############################################################################
    
    # Get the search DR Mbo
    searchdr = mbo
    
    # Get organization ID from the search DR
    orgid = searchdr.getString("ORGID")
    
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
    logger.error("Error in searchdr.itemnum.listfilter: %s", str(e))
    raise

################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "searchdr.itemnum.listfilter",
    "description": "Filters direct requisition item search to exclude inactive items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSEARCHDRITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter items to exclude PENDING and OBSOLETE status",
            "objectName": "SEARCHDR",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
