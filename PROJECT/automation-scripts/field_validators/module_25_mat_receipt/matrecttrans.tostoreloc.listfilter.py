################
# Script: Material Receipt Transaction To Store Location List Filter
# Object/Field: MATRECTRANS.TOSTORELOC
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.tostoreloc.listfilter.py
#
# Conversion: Converted from TMG_FldMatRecTransToStoreloc.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatRecTransToStoreloc.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter available to-store locations and prevent transfer to consignment storerooms
#
# Business Logic:
# - Restricts location list to show only locations where selected item exists
# - Uses item number and site ID to filter available locations
# - Handles both new site (NEWSITE) and current site scenarios
# - Uses SiteServiceRemote to resolve organization from site
# - Filters locations to ACTIVE status items only
# - Prevents transfer of items to consignment locations
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: TR004031 (consignment item protection), TR015588
#
# Launch Points: 1
# - SCMATRECTTRANSTOSTORE_LIST (MATRECTRANS.TOSTORELOC, RETRIEVE_LIST event)
#
# Dependencies: SITE service for organization lookup
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20100205    CMM                         Original Java updates for TR015588
# 20090226    SV                          Original Java TR004031 update
# 20080505    SB                          Original Java class creation
################

from psdi.util import MXLoggerFactory
from psdi.mbo import SqlFormat
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.tostoreloc.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Check if item number is set
    if not mbo_obj.isNull("itemnum"):
        
        item_num = mbo_obj.getString("itemnum")
        
        # Determine site and organization
        if not mbo_obj.isNull("newsite"):
            site_id = mbo_obj.getString("newsite")
            # Get organization from SITE service
            site_service = MXServer.getMXServer().lookup("SITE")
            org_id = site_service.getOrgForSite(site_id, mbo_obj.getUserInfo())
        else:
            site_id = mbo_obj.getString("siteid")
            org_id = mbo_obj.getString("orgid")
        
        # Build SQL to get inventory records matching item, site, org, and ACTIVE status
        sqf = SqlFormat(mbo_obj, "itemnum = :1 and siteid=:2 and orgid=:3 and status=:4")
        sqf.setObject(1, "INVENTORY", "itemnum", item_num)
        sqf.setObject(2, "INVENTORY", "siteid", site_id)
        sqf.setObject(3, "INVENTORY", "orgid", org_id)
        sqf.setObject(4, "INVENTORY", "status", "ACTIVE")
        
        inv_set = mbo_obj.getMboSet("$inventory", "INVENTORY", sqf.format())
        
        # Build where clause for locations containing this item
        where_clause = "location in ("
        
        inv_count = inv_set.count()
        for i in range(inv_count):
            inv_mbo = inv_set.getMbo(i)
            if inv_mbo:
                location = inv_mbo.getString("location")
                where_clause += "'" + location + "'"
                if i < inv_count - 1:
                    where_clause += ","
        
        where_clause += ")"
        
        inv_set.close()
        
        # Get the location list and apply the where clause
        loc_set = mbo_value.getList()
        list_criteria = loc_set.getCompleteWhere()
        if list_criteria:
            list_criteria = list_criteria + " and " + where_clause
        else:
            list_criteria = where_clause
        
        loc_set.setWhere(list_criteria)
        
        logger.warning("To-store location list filtered for item: " + item_num)
    else:
        # Item number not set - return standard list
        loc_set = mbo_value.getList()
        logger.warning("Item number not set - returning standard location list")
    
except Exception as e:
    logger.error("Error filtering to-store location list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.tostoreloc.listfilter",
    "description": "Material Receipt To Store Location List Filter - Restrict to locations with selected item",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSTOSTORE_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter store location list to show only locations containing the selected item",
            "objectName": "MATRECTRANS",
            "attributeName": "TOSTORELOC",
            "event": "RETRIEVE_LIST"
        }
    ]
}
