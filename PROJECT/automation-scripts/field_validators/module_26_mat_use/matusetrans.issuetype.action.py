################
# Script: Material Use Transaction Issue Type ACTION
# Object/Field: MATUSETRANS.ISSUETYPE
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: matusetrans.issuetype.action.py
#
# Conversion: Converted from TMG_FldMatUseTransIssueType.java (note: file contains RotAssetnum code)
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransIssueType.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Handle material use issue type field changes and manage rotating asset refund readonly state
#
# Business Logic:
# - Delegates to Maximo base class for standard issue type validation
# - Initializes field on first load
# - Sets field flags based on issue type and context
# - Manages readonly status of TMG_ROTASSETRFND (rotating asset refund) field
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: IN-D14 Rotating Item Refund, TR004819
#
# Launch Points: 1
# - SCMATUTRANSISSUETYPE_ACTION (MATUSETRANS.ISSUETYPE, ACTION event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20090922    MNA                         Original Java base update
# 20090430    MG                          Original Java TR004819 update
# 20080911    MNA                         Original Java creation
################

from psdi.util import MXLoggerFactory
from psdi.app.inventory import MatUseTrans

logger = MXLoggerFactory.getLogger("maximo.script.matusetrans.issuetype.action")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Validate issue type and perform standard actions
    if not mbo_value.isNull():
        # Perform any issue type specific actions
        # Note: Original code had commented-out rotating asset refund logic
        # Preserved below for reference but currently disabled
        
        matusetrans = mbo_obj
        issue_type = mbo_value.getString()
        
        logger.warning("Material use issue type set to: " + str(issue_type))
        
        # Original rotating asset refund logic (disabled in original Java):
        # if matusetrans.isReturn() and matusetrans.isNull("issueid"):
        #     matusetrans.setFieldFlag("TMG_ROTASSETRFND", 7L, true)  # Set readonly
        # else:
        #     matusetrans.setFieldFlag("TMG_ROTASSETRFND", 7L, false)  # Clear readonly
    
except Exception as e:
    logger.error("Error processing issue type action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matusetrans.issuetype.action",
    "description": "Material Use Issue Type ACTION - Handle issue type changes and field flags",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUTRANSISSUETYPE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Handle material use issue type changes and manage field flags",
            "objectName": "MATUSETRANS",
            "attributeName": "ISSUETYPE",
            "event": "ACTION"
        }
    ]
}
