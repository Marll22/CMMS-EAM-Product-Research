################
# Script: Item Structure Item Number LIST Filter
# Object/Field: ITEMSTRUCT.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: itemstruct.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldItemStructItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\item\TMG_FldItemStructItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter item list to exclude PENDING and OBSOLETE status items from structure lookups
#
# Business Logic:
# - Restricts item lookup to exclude PENDING and OBSOLETE statuses
# - Uses TMG_ITEMSTATUS domain to determine invalid statuses
# - Applies where clause to filter available items
# - Prevents structure from being assigned invalid item statuses
# - SC-6.15 Item Status Extension requirement
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-6.15 Item Status Extension
#
# Launch Points: 1
# - SCITEMSTRUCTITEMNUM_LIST (ITEMSTRUCT.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: SYNONYMDOMAIN (TMG_ITEMSTATUS)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080910    AK                          Original Java update SC-6.15
# 20080729    AK                          Original Java creation
################

from psdi.util import MXLoggerFactory
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.itemstruct.itemnum.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get list of invalid item statuses (PENDING, OBSOLETE)
    sqf = SqlFormat(mbo_obj, "domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')")
    valid_status_set = mbo_obj.getMboSet("$itemStatus", "SYNONYMDOMAIN", sqf.format())
    
    # Build where clause with status exclusions
    list_criteria = "tmg_status not in ('"
    
    status_count = valid_status_set.count()
    for i in range(status_count):
        status_mbo = valid_status_set.getMbo(i)
        if status_mbo:
            list_criteria += status_mbo.getString("VALUE")
            if i < status_count - 1:
                list_criteria += "','"
    
    list_criteria += "')"
    
    valid_status_set.close()
    
    # Get the item list and apply filter
    item_set = mbo_value.getList()
    item_set.setWhere(list_criteria)
    
    logger.warning("Item structure item list filtered - excluded PENDING/OBSOLETE status")
    
except Exception as e:
    logger.error("Error filtering item structure item list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "itemstruct.itemnum.listfilter",
    "description": "Item Structure Item Number LIST Filter - Exclude PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCITEMSTRUCTITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter item list to exclude PENDING and OBSOLETE status items",
            "objectName": "ITEMSTRUCT",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
