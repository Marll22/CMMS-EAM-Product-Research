################
# Script: Item Status RETRIEVE_LIST Filter
# Object/Field: ITEM.STATUS, INVENTORY.STATUS, ITEMORGINFO.STATUS
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: item.status.listfilter.py
#
# Conversion: Converted from TMG_FldStatus.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\item\TMG_FldStatus.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter item status list based on object type and valid status transitions
#
# Business Logic:
# - Filters item status lookup using TMG_ITEMSTATUS domain
# - For ORGANIZATION and SETS objects: restrict to PENDING, PLANNING, ACTIVE
# - For ITEM/INVENTORY/ITEMORGINFO: allow PENDING, PLANNING, ACTIVE, PENDOBS, OBSOLETE
# - Maintains business rules for status progression
# - SC-6.15 Item Status Extension requirement
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-6.15 Item Status Extension
#
# Launch Points: 3 (applies to ITEM, INVENTORY, ITEMORGINFO)
# - SCITEMSTATUS_LIST (ITEM.STATUS, RETRIEVE_LIST event)
# - SCINVENTORYSTATUS_LIST (INVENTORY.STATUS, RETRIEVE_LIST event)
# - SCITEMORGINFOSTATUS_LIST (ITEMORGINFO.STATUS, RETRIEVE_LIST event)
#
# Dependencies: SYNONYMDOMAIN (TMG_ITEMSTATUS)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080729    AK                          Original Java creation SC-6.15
################

from psdi.util import MXLoggerFactory
from psdi.app.sets import SetsRemote
from psdi.app.site import OrganizationRemote

logger = MXLoggerFactory.getLogger("maximo.script.item.status.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Determine which statuses to allow based on object type
    # ORGANIZATION and SETS objects get restricted statuses
    if isinstance(mbo_obj, (OrganizationRemote, SetsRemote)):
        sql_where = " and maxvalue in ('PENDING', 'PLANNING', 'ACTIVE')"
    else:
        # ITEM, INVENTORY, ITEMORGINFO get full status list
        sql_where = " and maxvalue in ('PENDING', 'PLANNING', 'ACTIVE', 'PENDOBS', 'OBSOLETE')"
    
    # Get the status list
    type_set = mbo_value.getList()
    
    # Append status restrictions to the relationship where clause
    if type_set:
        relation_where = type_set.getRelationship()
        if relation_where:
            type_set.setRelationship(relation_where + sql_where)
        else:
            type_set.setRelationship(sql_where)
    
    logger.warning("Item status list filtered based on object type")
    
except Exception as e:
    logger.error("Error filtering item status list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "item.status.listfilter",
    "description": "Item Status LIST Filter - Filter based on object type and valid transitions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCITEMSTATUS_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter ITEM status to valid transitions (PENDING, PLANNING, ACTIVE, PENDOBS, OBSOLETE)",
            "objectName": "ITEM",
            "attributeName": "STATUS",
            "event": "RETRIEVE_LIST"
        },
        {
            "launchPointName": "SCINVENTORYSTATUS_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter INVENTORY status to valid transitions (PENDING, PLANNING, ACTIVE, PENDOBS, OBSOLETE)",
            "objectName": "INVENTORY",
            "attributeName": "STATUS",
            "event": "RETRIEVE_LIST"
        },
        {
            "launchPointName": "SCITEMORGINFOSTATUS_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter ITEMORGINFO status to valid transitions (restricted for ORGANIZATION/SETS)",
            "objectName": "ITEMORGINFO",
            "attributeName": "STATUS",
            "event": "RETRIEVE_LIST"
        }
    ]
}
