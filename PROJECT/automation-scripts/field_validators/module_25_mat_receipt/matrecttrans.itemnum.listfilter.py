################
# Script: Material Receipt Transaction Item Number RETRIEVE_LIST Validator
# Object/Field: MATRECTRANS.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldMatRecTransItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatRecTransItemNum.java
# PWC Analysis: Convert to AutoScript: Yes
#
# Purpose: Filters item list for material receipt transactions
#
# Business Logic:
# - Excludes PENDING and OBSOLETE status items from lookup
# - Restricts items to those in inventory at receiving storeroom location
# - Uses TMG_ITEMSTATUS synonym domain for status filtering
# - Ensures only valid, available items can be received
# - Prevents receipt of pending or obsolete inventory items
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Inventory receipt validation
#
# Launch Points: 1
# - SCMATRECTTRANSITEMNUM_LIST (MATRECTRANS.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2016-02-23  SK                          Original Java implementation (ALM 4812)
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.itemnum.listfilter")

# Get the current MboValue object
mbo_value = mbo

# Filter item list
try:
    # Get the ITEMNUM field
    item_field = mbo_value.getField('ITEMNUM')
    
    if item_field.hasList():
        item_set = item_field.getList()
        storeroom = mbo_value.getMbo().getString('LOCATION')
        
        if storeroom:
            # Build WHERE clause to exclude PENDING/OBSOLETE status items
            list_criteria = "status not in (select value from synonymdomain where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE'))"
            where_clause = "ITEMNUM in (select itemnum from INVENTORY where LOCATION='" + storeroom + "' and " + list_criteria + ")"
            item_set.setWhere(where_clause)
        
except AttributeError:
    # ITEMNUM field may not exist in this context - silently fail
    pass
except Exception as e:
    logger.warning("Error filtering MATRECTRANS.ITEMNUM list: " + str(e))


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.itemnum.listfilter",
    "description": "Material Receipt Item Number RETRIEVE_LIST - Excludes PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters item list to exclude PENDING and OBSOLETE status items",
            "objectName": "MATRECTRANS",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
