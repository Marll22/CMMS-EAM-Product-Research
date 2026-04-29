################
# Script: Job Plan Services Item Number List Filter
# Object/Field: JOBSERVICE.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: jobservice.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldJobServicesItemnum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\jobplan\TMG_FldJobServicesItemnum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filters job plan services item lookup to exclude inactive items.
#          Ensures only active, usable service items appear in job plan service selection.
#
# PWC Business Context:
#   - Business Area: Job Planning – Job Plan Services within IBM Maximo
#   - Module: Job Plan Service Item Selection
#   - Purpose: Restricts service item lookups to exclude PENDING and OBSOLETE status items,
#     ensuring job plans only reference valid, available service items
#   - Part of SC-6.15 Item Status Extension implementation
#   - Critical for service-based work order planning and cost estimation
#
# Business Logic:
# - Extends base job services item number field validation
# - Filters service item lookup to exclude PENDING and OBSOLETE statuses
# - Uses TMG_ITEMSTATUS synonym domain for status mapping
# - Queries itemorginfo for organization-specific item status
# - Ensures job plans reference only active, procurable service items
# - Prevents assignment of discontinued or unavailable services
# - Supports accurate job plan service costing
#
# PWC Recommendation:
# - Complexity: Simple (125 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.JOBSERVICE.ITEMNUM
# - TR004466, TR006318 - Item status filtering fixes
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Event: RETRIEVE_LIST
# - Object: JOBSERVICE
# - Attribute: ITEMNUM
#
# Dependencies:
# - ITEMORGINFO: Item organization info for status checks
# - SYNONYMDOMAIN: TMG_ITEMSTATUS domain for status mapping
#
################################################################################

from psdi.mbo import SqlFormat

def filter_job_service_items():
    """
    Filters job plan service item lookup to exclude PENDING and OBSOLETE items.
    
    Business Logic:
    - Restricts service item list to active items only
    - Uses TMG_ITEMSTATUS synonym domain to map status values
    - Checks itemorginfo table for organization-specific item status
    - Excludes items with PENDING or OBSOLETE status
    - Ensures job plans only reference available service items
    
    Returns:
        Filtered item set with only active service items
    """
    mbo_value = mbo
    
    # Get the service item set list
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
filter_job_service_items()

################################################################################
# Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "jobservice.itemnum.listfilter",
    "description": "Filters job plan service item lookup to exclude inactive items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCJOBSERVICEITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters job plan service item lookup to exclude PENDING and OBSOLETE status items (SC-6.15 Item Status Extension)",
            "objectName": "JOBSERVICE",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
