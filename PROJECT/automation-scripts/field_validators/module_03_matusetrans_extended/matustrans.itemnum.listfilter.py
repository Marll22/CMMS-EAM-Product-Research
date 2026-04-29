################
# Script: Material Use Transaction Item Number RETRIEVE_LIST Validator
# Object/Field: MATUSETRANS.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: matustrans.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldMatUseTransItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransItemNum.java
# PWC Analysis: Convert to AutoScript: Yes
#
# Purpose: Filters item list for material use transactions
#
# Business Logic:
# - Excludes PENDING and OBSOLETE status items from lookup
# - Restricts items to those in inventory at issue storeroom location
# - Uses TMG_ITEMSTATUS synonym domain for status filtering
# - For RETURN type transactions, prevents consigned item selection
# - Prevents return of consignment items from their consignment location
# - Applies to material issues, transfers, and returns
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Inventory issue/return validation
#
# Launch Points: 1
# - SCMATUSTRANSITEMNUM_LIST (MATUSETRANS.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2009-04-30  MG                          Original Java implementation (TR004819)
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.matustrans.itemnum.listfilter")

# Get the current MboValue object
mbo_value = mbo

# Filter item list
try:
    # Get the ITEMNUM field
    item_field = mbo_value.getField('ITEMNUM')
    
    if item_field.hasList():
        item_set = item_field.getList()
        mbo_obj = mbo_value.getMbo()
        storeroom = mbo_obj.getString('LOCATION')
        
        if storeroom:
            # Build WHERE clause to exclude PENDING/OBSOLETE status items
            list_criteria = "status not in (select value from synonymdomain where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE'))"
            where_clause = "ITEMNUM in (select itemnum from INVENTORY where LOCATION='" + storeroom + "' and " + list_criteria + ")"
            
            # For RETURN transactions, prevent consigned item selection
            issue_type = mbo_obj.getString('ISSUETYPE')
            if issue_type == 'RETURN':
                where_clause += " and ITEMNUM not in (select itemnum from INVENTORY where LOCATION='" + storeroom + "' and CONSIGNED=1)"
            
            item_set.setWhere(where_clause)
        
except AttributeError:
    # ITEMNUM field may not exist in this context - silently fail
    pass
except Exception as e:
    logger.warning("Error filtering MATUSETRANS.ITEMNUM list: " + str(e))


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matustrans.itemnum.listfilter",
    "description": "Material Use Item Number RETRIEVE_LIST - Excludes PENDING/OBSOLETE items and consigned returns",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUSTRANSITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters item list to exclude PENDING/OBSOLETE items and prevent consigned returns",
            "objectName": "MATUSETRANS",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
