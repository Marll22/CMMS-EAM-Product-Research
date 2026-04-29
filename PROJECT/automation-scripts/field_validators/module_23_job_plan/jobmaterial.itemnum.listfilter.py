################
# Script: Job Plan Material Item Number List Filter
# Object/Field: JOBMATERIAL.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: jobmaterial.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldJobMaterialItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\jobplan\TMG_FldJobMaterialItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filters job plan material item lookup to exclude inactive items.
#          Ensures only active, usable items appear in job plan material selection.
#
# PWC Business Context:
#   - Business Area: Job Planning – Job Plan Material Management
#   - Module: Job Plan Material Item Selection
#   - Purpose: Restricts item lookups to exclude PENDING and OBSOLETE status items,
#     ensuring job plans only reference valid, available items for material requirements
#   - Part of SC-6.15 Item Status Extension implementation
#   - Critical for maintaining job plan accuracy and preventing scheduling issues
#
# Business Logic:
# - Extends base job material item number field validation
# - Filters item lookup to exclude PENDING and OBSOLETE statuses
# - Uses TMG_ITEMSTATUS synonym domain for status mapping
# - Queries itemorginfo for organization-specific item status
# - Ensures job plans reference only active, procurable items
# - Prevents assignment of items that cannot be sourced or are discontinued
# - Supports proper job plan costing and material availability
#
# PWC Recommendation:
# - Complexity: Medium (124 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.JOBMATERIAL.ITEMNUM
# - TR004466, TR006318 - Item status filtering fixes
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Event: RETRIEVE_LIST
# - Object: JOBMATERIAL
# - Attribute: ITEMNUM
#
# Dependencies:
# - ITEMORGINFO: Item organization info for status checks
# - SYNONYMDOMAIN: TMG_ITEMSTATUS domain for status mapping
#
################################################################################

from psdi.mbo import SqlFormat

def filter_job_material_items():
    """
    Filters job plan material item lookup to exclude PENDING and OBSOLETE items.
    
    Business Logic:
    - Restricts item list to active items only
    - Uses TMG_ITEMSTATUS synonym domain to map status values
    - Checks itemorginfo table for organization-specific item status
    - Excludes items with PENDING or OBSOLETE status
    - Ensures job plans only reference procurable items
    
    Returns:
        Filtered item set with only active items
    """
    mbo_value = mbo
    
    # Get the item set list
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
filter_job_material_items()

################################################################################
# Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "jobmaterial.itemnum.listfilter",
    "description": "Filters job plan material item lookup to exclude inactive items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCJOBMATERIALITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters job plan material item lookup to exclude PENDING and OBSOLETE status items (SC-6.15 Item Status Extension)",
            "objectName": "JOBMATERIAL",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
