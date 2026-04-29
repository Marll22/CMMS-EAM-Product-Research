################
# Script: Location Status Field Action Handler
# Object/Field: LOCATIONS.STATUS
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: locations.status.action.py
#
# Conversion: Converted from TMG_FldStatus.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\location\TMG_FldStatus.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Set PLUSMRULE flag based on location status and LOCOPER.TMG_TRR value
#
# Business Logic:
# - Extends FldLocationStatus to add custom action logic
# - Retrieves LOCOPER record for current location
# - Defines list of inactive statuses: NOT READY, REMOVED, RIP, INACTIVE
# - If location status is NOT in inactive list:
#   * Checks LOCOPER.TMG_TRR flag
#   * If TMG_TRR is true, sets PLUSMRULE to true
#   * If TMG_TRR is false, sets PLUSMRULE to false
# - If location status IS in inactive list:
#   * Always sets PLUSMRULE to false
# - Ensures maintenance rules only apply to active/operational locations
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Location management, maintenance rule enforcement
#
# Launch Points: 1
# - SCSTATUS_ACTION (LOCATIONS.STATUS, ACTION event)
#
# Dependencies: 
# - LOCOPER table (location operations)
# - LOCOPER.TMG_TRR field (Train Rule flag)
# - LOCATIONS.PLUSMRULE field (Maintenance Rule flag)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20091215    CM                          Performance optimization and cleanup (TR13964)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.locations.status.action")

try:
    # Get the current location Mbo
    location_mbo = mbo
    location_str = location_mbo.getString("LOCATION")
    status = location_mbo.getString("STATUS")
    
    # Build query for LOCOPER record
    where_clause = "LOCATION = :1"
    sql_format = SqlFormat(location_mbo, where_clause)
    sql_format.setObject(1, "LOCOPER", "LOCATION", location_str)
    
    # Get LOCOPER record
    loc_oper_set = location_mbo.getMboSet("$locoper", "LOCOPER", sql_format.format())
    
    try:
        # Define inactive statuses
        inactive_statuses = ["NOT READY", "REMOVED", "RIP", "INACTIVE"]
        
        # Check if status is in inactive list
        if status and status.upper() not in [s.upper() for s in inactive_statuses]:
            # Status is active/operational
            if not loc_oper_set.isEmpty():
                loc_oper_mbo = loc_oper_set.getMbo(0)
                
                # Check TMG_TRR flag
                if loc_oper_mbo.getBoolean("TMG_TRR"):
                    location_mbo.setValue("PLUSMRULE", True)
                    logger.debug("PLUSMRULE set to true for location: " + location_str)
                else:
                    location_mbo.setValue("PLUSMRULE", False)
                    logger.debug("PLUSMRULE set to false for location: " + location_str)
            else:
                # No LOCOPER record found, default to false
                location_mbo.setValue("PLUSMRULE", False)
        else:
            # Status is inactive - always set PLUSMRULE to false
            location_mbo.setValue("PLUSMRULE", False)
            logger.debug("PLUSMRULE set to false (inactive status) for location: " + location_str)
    
    finally:
        loc_oper_set.close()
    
except Exception as e:
    logger.error("Error in location status action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "locations.status.action",
    "description": "Location Status Action - Set PLUSMRULE based on status and TMG_TRR flag",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSTATUS_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCATIONS",
            "attributeName": "STATUS",
            "description": "Set PLUSMRULE flag based on location status and LOCOPER TMG_TRR value",
            "runAction": True
        }
    ]
}
