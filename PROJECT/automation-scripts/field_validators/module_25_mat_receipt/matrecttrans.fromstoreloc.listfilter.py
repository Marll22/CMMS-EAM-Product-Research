################
# Script: Material Receipt Transaction From Store Location List Filter
# Object/Field: MATRECTRANS.FROMSTORELOC
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.fromstoreloc.listfilter.py
#
# Conversion: Converted from TMG_FldMatRecTransFromStoreLoc.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatRecTransFromStoreLoc.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter available from-store locations to only those containing the selected item in ACTIVE status
#
# Business Logic:
# - Restricts location list based on item availability
# - Excludes locations where item has PENDING or OBSOLETE status
# - Only shows locations that contain the specified item number
# - Uses TMG_ITEMSTATUS domain to filter valid item statuses
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: TR004819, TR015588
#
# Launch Points: 1
# - SCMATRECTTRANSFROMSTORELOC_LIST (MATRECTRANS.FROMSTORELOC, RETRIEVE_LIST event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20100205    CMM                         Original Java updates for TR015588
# 20090417    MG                          Original Java implementation TR004819
################

from psdi.util import MXLoggerFactory
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.fromstoreloc.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get item number from parent MATRECTRANS record
    item_num = mbo_obj.getString("ITEMNUM")
    
    # Build list of valid item statuses (exclude PENDING and OBSOLETE)
    sqf = SqlFormat(mbo_obj, "domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')")
    valid_status_set = mbo_obj.getMboSet("$itemStatus", "SYNONYMDOMAIN", sqf.format())
    
    # Build list criteria for status filtering
    list_criteria = "status not in ('"
    
    status_count = valid_status_set.count()
    for i in range(status_count):
        status_mbo = valid_status_set.getMbo(i)
        if status_mbo:
            list_criteria += status_mbo.getString("VALUE")
            if i < status_count - 1:
                list_criteria += "','"
    
    list_criteria += "')"
    
    valid_status_set.close()
    
    # Build where clause to restrict to locations containing this item
    where_clause = "LOCATION in (select location from INVENTORY where ITEMNUM='" + item_num + "' and " + list_criteria + ")"
    
    # Get the store location list and apply the where clause
    storelocset = mbo_value.getList()
    storelocset.setWhere(where_clause)
    
    logger.warning("Store location list filtered for item: " + item_num)
    
except Exception as e:
    logger.error("Error filtering from-store location list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.fromstoreloc.listfilter",
    "description": "Material Receipt From Store Location List Filter - Restrict locations based on item availability",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSFROMSTORELOC_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter store location list to show only locations containing the selected item",
            "objectName": "MATRECTRANS",
            "attributeName": "FROMSTORELOC",
            "event": "RETRIEVE_LIST"
        }
    ]
}
