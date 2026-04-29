################
# Script: Item Master Item Number RETRIEVE_LIST Filter
# Object/Field: ITEMMASTER.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: itemmaster.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldItemMasterItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\item\TMG_FldItemMasterItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter item list in item master table to show only ACTIVE items
#
# Business Logic:
# - Restricts item lookup to only ACTIVE status items
# - Prevents selection of PENDING or OBSOLETE items in item master relationships
# - Uses TMG_ITEMSTATUS domain for status filtering
# - Maintains consistency in item master data
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Item master filtering, status management
#
# Launch Points: 1
# - SCITEMMASTERITEMNUM_LIST (ITEMMASTER.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: ITEM (item master)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080729    AK                          Original Java creation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.itemmaster.itemnum.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get the item list
    item_set = mbo_value.getList()
    
    if item_set:
        # Filter to show only ACTIVE items
        item_set.setWhere("tmg_status = 'ACTIVE'")
    
    logger.warning("Item master item list filtered - ACTIVE items only")
    
except Exception as e:
    logger.error("Error filtering item master item list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "itemmaster.itemnum.listfilter",
    "description": "Item Master Item Number LIST Filter - Show ACTIVE items only",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCITEMMASTERITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter item list to show only ACTIVE status items in item master",
            "objectName": "ITEMMASTER",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
