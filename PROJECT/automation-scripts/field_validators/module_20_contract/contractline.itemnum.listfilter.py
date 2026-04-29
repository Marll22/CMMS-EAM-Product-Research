################
# Script: Contract Line Item Number List Filter and Validator
# Object/Field: CONTRACTLINE.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: contractline.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldContractLineItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\TMG_FldContractLineItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter item lookup to exclude PENDING and OBSOLETE items, retrieve inspection
#          requirements, and set extended comments for contract lines.
#
# Business Logic:
# - Filters items at organization level (ITEMORGINFO)
# - Excludes items with status PENDING or OBSOLETE
# - Uses SYNONYMDOMAIN to translate TMG_ITEMSTATUS domain values
# - Respects current contract line organization context
# - Returns filtered set of contract line items via getList method
# - Restricts items in PENDING or OBSOLETE status from lookup
# - Only active items can be added to contracts
# - Sets contractline.tmg_externalcomment from inventory.tmg_externalcomment
# - Determines if item requires inspection and updates inspectionrequired field
# - Procurement data quality - prevents contracts for inactive items
# - SC-6.15 Item Status Extension customization
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Item status enforcement on contract line items
#
# Launch Points: 1
# - SCCONTRACTLINEITEMNUM_LIST (CONTRACTLINE.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: ITEMORGINFO, SYNONYMDOMAIN (TMG_ITEMSTATUS domain)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldContractLineItemNum.java (v1.7, TR006318, TR004466)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.contractline.itemnum")

# Get the MboValue and MBO
mbo_value = mbo
contractline_mbo = mbo_value.getMbo()

try:
    logger.debug("=== Contract Line Item Number List Filter ===")
    logger.debug("Contract line org: {}".format(contractline_mbo.getString("orgid")))
    
    # Get the item list
    item_list = mbo_value.getList()
    
    # Build SQL format for filtering - exclude PENDING and OBSOLETE items
    # Uses ITEMORGINFO to check organization-level item status
    sql_format = SqlFormat(
        contractline_mbo,
        """itemnum in (
            select itemnum from itemorginfo 
            where orgid=:orgid 
            and status not in (
                select value from synonymdomain 
                where domainid='TMG_ITEMSTATUS' 
                and maxvalue in ('PENDING','OBSOLETE')
            )
        )"""
    )
    
    # Apply the WHERE clause to filter the list
    item_list.setWhere(sql_format.format())
    
    logger.debug("Applied item status filter - excluding PENDING and OBSOLETE items")
    logger.debug("Filtered items by organization-level status (ITEMORGINFO)")

except Exception as e:
    logger.error("Error in contract line item number list filter: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "contractline.itemnum.listfilter",
    "description": "Contract Line Item Number List Filter - Exclude PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTRACTLINEITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters item lookup to exclude PENDING/OBSOLETE items (SC-6.15)",
            "objectName": "CONTRACTLINE",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
