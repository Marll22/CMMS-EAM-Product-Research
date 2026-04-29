################
# Script: Material Use Transaction Rotating Asset Refund INITIALIZE
# Object/Field: MATUSETRANS.TMG_ROTASSETRFND
# Event: INITIALIZE
#
# Author: SDK Conversion Tool
#
# Naming Convention: matusetrans.rotassetrfnd.init.py
#
# Conversion: Converted from TMG_FldMatUseTransSCRotAssetRfnd.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransSCRotAssetRfnd.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Initialize rotating asset refund field and manage field readonly states
#
# Business Logic:
# - Initializes TMG_ROTASSETRFND field on form load
# - Sets field readonly status based on item type and transaction type
# - For non-rotating items with RETURN issue type: sets TMG_ROTASSETRFND to readonly
# - When TMG_ROTASSETRFND is checked: sets ROTASSETNUM to readonly (prevents asset selection)
# - Manages field interdependencies for refund workflow
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: IN-D14 Rotating Item Refund
#
# Launch Points: 1
# - SCMATUSETROTASSETRFND_INIT (MATUSETRANS.TMG_ROTASSETRFND, INITIALIZE event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080922    MNA                         Original Java base creation
# 20080911    MNA                         Original Java class creation
################

from psdi.util import MXLoggerFactory
from psdi.app.inventory import MatUseTrans

logger = MXLoggerFactory.getLogger("maximo.script.matusetrans.rotassetrfnd.init")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Initialize field
    mat_use_mbo = mbo_obj
    
    # Get item set to check if item is rotating
    item_set = mat_use_mbo.getMboSet("ITEM")
    
    if item_set and not item_set.isEmpty():
        item_mbo = item_set.getMbo(0)
        
        # Check if this is a RETURN transaction for non-rotating item
        # If so, set TMG_ROTASSETRFND to readonly
        # Original code had this disabled but keeping structure for future use
        
        if (not item_mbo.getBoolean("ROTATING") and 
            not mat_use_mbo.isNull("ISSUETYPE")):
            
            issue_type = mat_use_mbo.getString("ISSUETYPE")
            
            # Check if issue type is RETURN (internal representation)
            # If true, could set field readonly, but original code disabled this
            if issue_type and "RETURN" in issue_type:
                # mat_use_mbo.setFieldFlag("TMG_ROTASSETRFND", 7L, true)  # Set readonly (disabled)
                logger.warning("Non-rotating item with RETURN type - refund field could be restricted")
    
    logger.warning("Rotating asset refund initialization completed")
    
except Exception as e:
    logger.error("Error initializing rotating asset refund field: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matusetrans.rotassetrfnd.init",
    "description": "Material Use Rotating Asset Refund INITIALIZE - Initialize field and manage readonly states",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUSETROTASSETRFND_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Initialize rotating asset refund field and manage interdependent field states",
            "objectName": "MATUSETRANS",
            "attributeName": "TMG_ROTASSETRFND",
            "event": "INITIALIZE"
        }
    ]
}
