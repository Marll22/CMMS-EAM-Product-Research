################
# Script: Lease View Line Item Number List Filter
# Object/Field: LEASEVIEWLINE.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: leaseline.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldLeaseViewLineItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\lease\TMG_FldLeaseViewLineItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Low, Status: Good
#
# Purpose: Filters item lookup on Lease Contract lines to exclude items in PENDING
#          or OBSOLETE status. Ensures only active/valid items can be selected.
#
# Business Logic:
# - Filters ITEM lookup based on ITEMORGINFO status
# - Uses synonymdomain to resolve PENDING and OBSOLETE status values
# - Respects organization context (orgid from current record)
# - Only shows items with valid status for the contract organization
# - Lease contracts can only reference items NOT in PENDING or OBSOLETE status
# - Contract integrity - prevents leasing of unavailable items
# - Inventory management - enforces item lifecycle controls
# - Master data governance - status-based access control
#
# PWC Recommendation:
# - Complexity: Low
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Item status restriction for lease contract line items
#
# Launch Points: 1
# - SCLEASELINEITEMNUM_LIST (LEASEVIEWLINE.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: ITEMORGINFO, SYNONYMDOMAIN, TMG_ITEMSTATUS domain
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldLeaseViewLineItemNum.java (SC-6.15, TR004466, TR006318)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.leaseline.itemnum")

try:
    # Get the MboValue and the lease line MBO
    mbo_value = mbo
    leaseline_mbo = mbo_value.getMbo()
    
    logger.debug("=== Lease Line Item Number List Filter ===")
    
    # Get organization ID for filter
    org_id = leaseline_mbo.getString("orgid") if not leaseline_mbo.isNull("orgid") else None
    
    logger.debug("Organization: {}".format(org_id))
    
    # Get the item list from base functionality
    item_set = mbo_value.getList()
    
    if item_set is not None:
        # Build WHERE clause to exclude PENDING and OBSOLETE items
        # Uses SYNONYMDOMAIN to get internal status values for PENDING and OBSOLETE
        where_clause = """
            itemnum in (
                select itemnum from itemorginfo 
                where orgid=:orgid 
                and status not in (
                    select value from synonymdomain 
                    where domainid='TMG_ITEMSTATUS' 
                    and maxvalue in ('PENDING','OBSOLETE')
                )
            )
        """
        
        # Apply the WHERE clause to filter the list
        sqf = SqlFormat(leaseline_mbo, where_clause)
        item_set.setWhere(sqf.format())
        
        logger.debug("Applied item status filter to exclude PENDING/OBSOLETE items")
    else:
        logger.warn("Item list is None - cannot apply filter")
    
except Exception as e:
    logger.error("Error filtering lease line item list: {}".format(str(e)))
    # Don't raise - return unfiltered list

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "leaseline.itemnum.listfilter",
    "description": "Filter lease line item lookup to exclude PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLEASELINEITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Restrict lease line items to active status only",
            "objectName": "LEASEVIEWLINE",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
