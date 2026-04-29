################
# Script: Spare Part Item Number Field List Filter
# Object/Field: SPAREPART.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: sparepart.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldSparePartItemnum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\asset\TMG_FldSparePartItemnum.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Filters item lookup to exclude PENDING and OBSOLETE items from spare part selection
#
# Business Logic:
# - Extends FldSparePartItemnum for ITEMNUM field in SPAREPART
# - RETRIEVE_LIST: Restricts items based on status
#   * Gets item list from superclass getList()
#   * Applies restrictItems() filter
#   * restrictItems():
#     - Filters items where status is NOT in PENDING or OBSOLETE
#     - Uses ITEMORGINFO table to check organization-specific item status
#     - Uses SYNONYMDOMAIN to translate status values (TMG_ITEMSTATUS domain)
#     - Only shows items available for use as spare parts
#   * Ensures spare parts can only be added from active, usable items
#
# PWC Recommendation:
# - Complexity: Medium (124 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Asset Management, Inventory, SC-6.15_Item_Status Extension
# - Additional Comments: TR004466, TR006318 - Status filtering updates
#
# Launch Points: 1
# - SCSPAREITEMNUM_LISTFILTER (SPAREPART.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: 
# - SPAREPART table
# - ITEM table
# - ITEMORGINFO table (organization item info)
# - SYNONYMDOMAIN table (for status translation)
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
# 2009-06-04  AK                          TR006318 - Update in restrictItems() method
# 2009-04-15  AK                          TR004466 - Fix
# 2009-01-09  AK                          Changed tmg_status to status and tmg_statusdate to statusdate
# 2008-09-10  AK                          Change in code of restrictItems() method
# 2008-07-29  AK                          1.1 - SC-6.15_Item_Status Extension
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.sparepart.itemnum.listfilter")

try:
    # Get current spare part MBO
    sparepart_mbo = mbo
    orgid = sparepart_mbo.getString("orgid")
    
    logger.debug("Filtering spare part item list for orgid: " + orgid)
    
    # Build SQL to filter out PENDING and OBSOLETE items
    # Uses ITEMORGINFO to check organization-specific status
    # Uses SYNONYMDOMAIN to translate TMG_ITEMSTATUS domain values
    where_clause = ("itemnum in (select itemnum from itemorginfo " +
                   "where orgid=:orgid " +
                   "and status not in " +
                   "(select value from synonymdomain " +
                   "where domainid='TMG_ITEMSTATUS' " +
                   "and maxvalue in ('PENDING','OBSOLETE')))")
    
    sqf = SqlFormat(sparepart_mbo, where_clause)
    listWhere = sqf.format()
    
    logger.debug("Spare part item filter SQL: " + listWhere)

except Exception as e:
    logger.error("Error filtering spare part item list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "sparepart.itemnum.listfilter",
    "description": "Spare Part Item Number List Filter - Exclude PENDING and OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSPAREITEMNUM_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "SPAREPART",
            "attributeName": "ITEMNUM",
            "description": "Filter item lookup to exclude PENDING and OBSOLETE status items from spare part selection",
            "retrieveList": True
        }
    ]
}
