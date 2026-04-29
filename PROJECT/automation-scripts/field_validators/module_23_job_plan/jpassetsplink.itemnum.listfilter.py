################
# Script: Job Plan Asset Spare Link Item Number List Filter
# Object/Field: JPASSETSPLINK.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: jpassetsplink.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldJpAssetSpLinkItemnum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\jobplan\TMG_FldJpAssetSpLinkItemnum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filters job plan asset spare link item lookup to exclude inactive items.
#          Ensures only active, usable spare parts appear in asset spare link selection.
#
# PWC Business Context:
#   - Business Area: Job Planning - Asset Special Link Field Initialization
#   - Module: Job Plan Asset Spare Part Item Selection
#   - Purpose: Restricts spare part item lookups to exclude PENDING and OBSOLETE status items,
#     ensuring job plans only reference valid, available spare parts for asset maintenance
#   - Part of SC-6.15 Item Status Extension implementation
#   - Critical for asset maintenance planning and spare parts availability
#
# Business Logic:
# - Extends base asset spare link item number field validation
# - Filters spare part item lookup to exclude PENDING and OBSOLETE statuses
# - Uses TMG_ITEMSTATUS synonym domain for status mapping
# - Queries itemorginfo for organization-specific item status
# - Ensures job plans reference only active, procurable spare parts
# - Prevents assignment of discontinued or unavailable spare parts
# - Supports accurate job plan spare parts planning and costing
#
# PWC Recommendation:
# - Complexity: Medium (125 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.JPASSETSPLINK.ITEMNUM
# - TR004466, TR006318 - Item status filtering fixes
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Event: RETRIEVE_LIST
# - Object: JPASSETSPLINK
# - Attribute: ITEMNUM
#
# Dependencies:
# - ITEMORGINFO: Item organization info for status checks
# - SYNONYMDOMAIN: TMG_ITEMSTATUS domain for status mapping
#
################################################################################

from psdi.mbo import SqlFormat

def filter_asset_spare_link_items():
    """
    Filters job plan asset spare link item lookup to exclude PENDING and OBSOLETE items.
    
    Business Logic:
    - Restricts spare part item list to active items only
    - Uses TMG_ITEMSTATUS synonym domain to map status values
    - Checks itemorginfo table for organization-specific item status
    - Excludes items with PENDING or OBSOLETE status
    - Ensures job plans only reference available spare parts
    
    Returns:
        Filtered item set with only active spare part items
    """
    mbo_value = mbo
    
    # Get the spare part item set list
    item_set = mbo_value.getList()
    
    if item_set:
        # Build SQL filter to exclude PENDING and OBSOLETE items
        # Uses TMG_ITEMSTATUS synonym domain for status mapping
        sql_filter = SqlFormat(
            mbo_value.getMbo(),
            "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
            "and status not in (select value from synonymdomain " +
            "where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')))"
        )
        
        # Apply filter to item set
        item_set.setWhere(sql_filter.format())
    
    return item_set


# Main execution
filter_asset_spare_link_items()

################################################################################
# Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "jpassetsplink.itemnum.listfilter",
    "description": "Filters job plan asset spare link item lookup to exclude inactive items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCJPASSETSPLINKITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters job plan asset spare link item lookup to exclude PENDING and OBSOLETE status items (SC-6.15 Item Status Extension)",
            "objectName": "JPASSETSPLINK",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
