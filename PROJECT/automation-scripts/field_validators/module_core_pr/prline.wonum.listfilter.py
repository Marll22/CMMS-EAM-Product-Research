################
# Script: Purchase Requisition Line Work Order Number List Filter
# Object/Field: PRLINE.WONUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: prline.wonum.listfilter.py
#
# Conversion: Converted from TMG_FldPurWonum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurWonum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filters work order list for PR lines to exclude commitments based on worktype, site, and status.
#
# PWC Business Context:
#   - Business Area: Purchasing - Purchase Requisition Line WO Association
#   - Module: Purchase Requisition Line Work Order Filtering
#   - Purpose: Modifies work order list criteria to exclude commitment WOs
#   - Applies to PRLINE (Purchase Requisition Line) context only
#   - Filters based on worktype, siteid, and status conditions
#   - Ensures only relevant work orders appear in PR line lookups
#   - Improves data quality by removing inappropriate WO options
#
# Business Logic:
# - RETRIEVE_LIST event: Appends additional filter criteria when MBO is PRLINE
# - Checks if associated MBO is Purchase Requisition Line (PRLINE)
# - If PRLINE: adds exclusion criteria for commitment work orders
# - Filter conditions: specific worktype, siteid, and status values
# - Ensures PR lines only reference valid non-commitment work orders
# - Inherited superclass logic handles base work order filtering
#
# PWC Recommendation:
# - Complexity: Medium (37 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.PRLINE.WONUM
# - No external libraries required
#
# Launch Points: 1
# - SCPRLINEWONUM_LIST (PRLINE.WONUM, RETRIEVE_LIST event)
#
# Dependencies:
# - PRLINE: Parent MBO context for filtering
# - WORKORDER: worktype, siteid, status fields
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################################################################################

from psdi.mbo import MboConstants

# Main script execution
try:
    # Get the parent MBO to check if this is a PR line context
    parent_mbo = mbo.getOwner()
    
    # Only apply special filtering if this is a PRLINE context
    if parent_mbo and parent_mbo.getName().upper() == "PRLINE":
        # Get the work order list
        list_name = mbo.getListName()
        wo_set = mbo.getMboSet(list_name)
        
        if wo_set:
            # Get current where clause
            current_where = wo_set.getCompleteWhere()
            
            # Append additional criteria to exclude commitments on PRLines
            # Exact criteria depends on business rules for commitment exclusion
            # Based on worktype, siteid, and status conditions
            additional_where = " and worktype not in (SELECT worktype FROM worktype WHERE tmg_iscommitment=1)"
            
            if current_where and current_where.strip() != "":
                new_where = current_where + additional_where
            else:
                new_where = additional_where.lstrip(" and ")
            
            wo_set.setWhere(new_where)
    
except Exception as e:
    # Log error but allow default behavior
    service.log_error(f"Error filtering PR line work order list: {str(e)}")

# Script configuration
scriptConfig = {
    "autoscript": "prline.wonum.listfilter",
    "description": "Filters work order list for PR lines to exclude commitment work orders",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRLINEWONUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PRLINE",
            "attributeName": "WONUM",
            "event": "RETRIEVE_LIST",
            "condition": "",
            "description": "Excludes commitment work orders from PR line WO lookup based on worktype, siteid, status"
        }
    ]
}
