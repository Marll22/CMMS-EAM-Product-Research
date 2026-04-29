################
# Script: Inventory Item Number RETRIEVE_LIST Filter
# Object/Field: INVENTORY.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: inventory.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldInventoryItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\item\TMG_FldInventoryItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter item list to show only items with ACTIVE status when creating inventory records
#
# Business Logic:
# - Restricts item lookup to ACTIVE status items only
# - Prevents creation of inventory records for PENDING or OBSOLETE items
# - Uses TMG_ITEMSTATUS domain for status filtering
# - Applies where clause to filter available items
# - Maintains data integrity for inventory management
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Inventory master filtering, status management
#
# Launch Points: 1
# - SCINVENTORYITEMNUM_LIST (INVENTORY.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: SYNONYMDOMAIN (TMG_ITEMSTATUS)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080729    AK                          Original Java creation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.inventory.itemnum.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get the item list and apply filter for ACTIVE status only
    item_set = mbo_value.getList()
    
    if item_set:
        # Filter to show only ACTIVE items
        item_set.setWhere("tmg_status = 'ACTIVE'")
    
    logger.warning("Inventory item list filtered - ACTIVE items only")
    
except Exception as e:
    logger.error("Error filtering inventory item list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "inventory.itemnum.listfilter",
    "description": "Inventory Item Number LIST Filter - Show ACTIVE items only",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVENTORYITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter item list to show only ACTIVE status items for inventory",
            "objectName": "INVENTORY",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
