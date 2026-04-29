################
# Script: PO Line Item Number LIST Filter
# Object/Field: POLINE.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: poline.itemnum.listfilter.py
#
# Conversion: Converted from TMG_PlusFldItemNum.java (getList + restrictItems methods)
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldItemNum.java
# PWC Analysis: Convert (8 methods, 204 lines)
#
# Purpose: Filters item lookup to exclude PENDING and OBSOLETE items
#
# Business Logic:
# - Excludes items with status PENDING or OBSOLETE
# - Uses SYNONYMDOMAIN lookup for TMG_ITEMSTATUS domain values
# - Filters via ITEMORGINFO table for organization-specific item status
# - Only shows items valid for the PO line's organization
#
# SQL Logic:
# - WHERE itemnum in (
#     SELECT itemnum FROM itemorginfo 
#     WHERE orgid=:orgid 
#     AND status NOT IN (
#       SELECT value FROM synonymdomain 
#       WHERE domainid='TMG_ITEMSTATUS' 
#       AND maxvalue IN ('PENDING','OBSOLETE')
#     )
#   )
#
# PWC Recommendation:
# - Complexity: High (8 methods, 204 lines total)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-6.15, TR004466, TR006318
#
# Launch Points: 1
# - SCPOLINEITEMNUM_LIST (POLINE.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies:
# - ITEMORGINFO table with status field
# - SYNONYMDOMAIN table with TMG_ITEMSTATUS domain
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion - LIST portion
# 2009-06-04  AK                          TR006318 update in restrictItems()
# 2009-04-15  AK                          TR004466 fix
# 2009-02-05  AK                          SC-6.15 code added
################

from psdi.util import MXLoggerFactory
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.poline.itemnum.listfilter")

# Get the current MboValue object
mbo_value = mbo

try:
    # Get the item list
    item_set = mbo_value.getList()
    
    # Build where clause to exclude PENDING/OBSOLETE items
    poline_mbo = mbo_value.getMbo()
    
    sqlf = SqlFormat(poline_mbo, 
        "itemnum in (select itemnum from itemorginfo " +
        "where orgid=:orgid " +
        "and status not in (select value from synonymdomain " +
        "where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')))")
    
    # Apply filter
    item_set.setWhere(sqlf.format())
    
except Exception as e:
    logger.error("Error in POLINE.ITEMNUM list filter: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "poline.itemnum.listfilter",
    "description": "PO Line Item Number LIST Filter - Excludes PENDING and OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINEITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters item lookup to show only valid items (not PENDING/OBSOLETE)",
            "objectName": "POLINE",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
