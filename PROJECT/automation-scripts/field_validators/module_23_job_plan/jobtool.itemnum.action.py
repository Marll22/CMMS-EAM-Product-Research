################
# Script: Job Plan Tool Item Number Action Handler
# Object/Field: JOBTOOL.ITEMNUM
# Event: RETRIEVE_LIST + ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: jobtool.itemnum.action.py
#
# Conversion: Converted from TMG_FldJobToolToolNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\jobplan\TMG_FldJobToolToolNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filters job plan tool item lookup and populates tool level field.
#          Ensures only active tools appear and sets tool level based on item selection.
#
# PWC Business Context:
#   - Business Area: Job Plan Tool Management within IBM Maximo
#   - Module: Job Plan Tool Item Selection and Configuration
#   - Purpose: Restricts tool item lookups to exclude PENDING and OBSOLETE status items,
#     automatically populates TMG_TOOLLEVEL field based on selected tool item,
#     ensuring job plans reference valid tools with correct skill level requirements
#   - Part of SC-6.15 Item Status Extension implementation
#   - Critical for tool planning and skill level requirements in work orders
#
# Business Logic:
# - RETRIEVE_LIST event: Filters tool item lookup to exclude PENDING and OBSOLETE
# - Uses TMG_ITEMSTATUS synonym domain for status mapping
# - ACTION event: Updates TMG_TOOLLEVEL field based on selected ITEMNUM
# - Retrieves tool level from TMG_TOOLITEM relationship set
# - Clears TMG_TOOLLEVEL when ITEMNUM is cleared or invalid
# - Supports proper tool skill level assignment in job plans
#
# PWC Recommendation:
# - Complexity: Medium (143 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.JOBTOOL.ITEMNUM
# - TR004466, TR006318 - Item status filtering fixes
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Events: RETRIEVE_LIST + ACTION
# - Object: JOBTOOL
# - Attribute: ITEMNUM
#
# Dependencies:
# - ITEMORGINFO: Item organization info for status checks
# - SYNONYMDOMAIN: TMG_ITEMSTATUS domain for status mapping
# - TMG_TOOLITEM: Tool item relationship for tool level lookup
#
################################################################################

from psdi.mbo import SqlFormat, MboConstants

def filter_tool_items():
    """
    Filters job plan tool item lookup to exclude PENDING and OBSOLETE items.
    
    Business Logic:
    - Restricts tool item list to active items only
    - Uses TMG_ITEMSTATUS synonym domain to map status values
    - Checks itemorginfo table for organization-specific item status
    - Excludes items with PENDING or OBSOLETE status
    - Ensures job plans only reference available tool items
    
    Returns:
        Filtered item set with only active tool items
    """
    mbo_value = mbo
    
    # Get the tool item set list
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


def update_tool_level():
    """
    Updates TMG_TOOLLEVEL field based on selected tool ITEMNUM.
    
    Business Logic:
    - Retrieves tool item details from TMG_TOOLITEM relationship
    - Sets TMG_TOOLLEVEL from tool item record when ITEMNUM is valid
    - Clears TMG_TOOLLEVEL when ITEMNUM is null or empty
    - Uses NOACCESSCHECK and NOVALIDATION flags for efficient update
    
    Returns:
        None
    """
    jobtool = mbo
    
    # Get ITEMNUM value
    itemnum = jobtool.getString("ITEMNUM")
    
    # Check if ITEMNUM is populated
    if itemnum and itemnum.strip() != "":
        # Get TMG_TOOLITEM relationship set
        toolitem_set = jobtool.getMboSet("TMG_TOOLITEM")
        
        if toolitem_set and toolitem_set.count() > 0:
            # Get first tool item record
            toolitem = toolitem_set.getMbo(0)
            
            if toolitem:
                # Get tool level from tool item
                tool_level = toolitem.getString("TMG_TOOLLEVEL")
                
                if tool_level:
                    # Set TMG_TOOLLEVEL on job tool with NOACCESSCHECK
                    jobtool.setValue("TMG_TOOLLEVEL", tool_level, MboConstants.NOACCESSCHECK)
    else:
        # Clear TMG_TOOLLEVEL when ITEMNUM is cleared
        jobtool.setValue(
            "TMG_TOOLLEVEL", 
            False, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION
        )


# Main execution logic based on event type
if launchpoint is not None:
    event_type = launchpoint.getEventType()
    
    if event_type == "RETRIEVE_LIST":
        # RETRIEVE_LIST event: Filter tool items
        filter_tool_items()
    
    elif event_type == "ACTION":
        # ACTION event: Update tool level
        update_tool_level()

################################################################################
# Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "jobtool.itemnum.action",
    "description": "Filters job plan tool item lookup and populates tool level field",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCJOBTOOLITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters job plan tool item lookup to exclude PENDING and OBSOLETE status items (SC-6.15 Item Status Extension)",
            "objectName": "JOBTOOL",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        },
        {
            "launchPointName": "SCJOBTOOLITEMNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Updates TMG_TOOLLEVEL field based on selected tool ITEMNUM",
            "objectName": "JOBTOOL",
            "attributeName": "ITEMNUM",
            "event": "ACTION"
        }
    ]
}
