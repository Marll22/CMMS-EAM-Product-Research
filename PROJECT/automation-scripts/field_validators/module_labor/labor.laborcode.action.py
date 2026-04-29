################
# Script: Labor Code Field Action Handler
# Object/Field: LABOR.LABORCODE
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: labor.laborcode.action.py
#
# Conversion: Converted from TMG_FldLaborLaborcode.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\labor\TMG_FldLaborLaborcode.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Sets TMG_VENDOR field as required when labor code starts with X2
#
# Business Logic:
# - Extends FldLaborLaborcode for LABORCODE field in LABOR
# - ACTION: Triggered when LABORCODE field changes
#   * Gets first 2 characters of laborcode (user initials)
#   * If initials are "X2":
#     - Sets TMG_VENDOR field flag to REQUIRED
#     - External labor codes (X2) must have vendor specified
#   * Otherwise:
#     - Sets TMG_VENDOR field flag to NOT REQUIRED
#     - Internal labor codes don't require vendor
#   * Uses setFieldFlag with REQUIRED flag
#   * Dynamic field requirement based on labor code prefix
#
# PWC Recommendation:
# - Complexity: Medium (30 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Labor Management, dynamic field requirements
#
# Launch Points: 1
# - SCLABORCODE_ACTION (LABOR.LABORCODE, ACTION event)
#
# Dependencies: 
# - LABOR table
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.labor.laborcode.action")

try:
    labor_mbo = mbo
    laborcode = getMboValue().getString()
    
    logger.debug("Processing labor code action for: " + laborcode)
    
    # Check if laborcode starts with X2
    if laborcode and len(laborcode) >= 2:
        user_initial = laborcode[0:2]
        
        if user_initial.upper() == "X2":
            # X2 labor codes require vendor
            labor_mbo.setFieldFlag("tmg_vendor", MboConstants.REQUIRED, True)
            logger.info("Set TMG_VENDOR as required for X2 labor code: " + laborcode)
        else:
            # Non-X2 labor codes don't require vendor
            labor_mbo.setFieldFlag("tmg_vendor", MboConstants.REQUIRED, False)
            logger.debug("Set TMG_VENDOR as not required for labor code: " + laborcode)
    else:
        # Empty or too short laborcode, make vendor not required
        labor_mbo.setFieldFlag("tmg_vendor", MboConstants.REQUIRED, False)
        logger.debug("Labor code too short or empty, vendor not required")
    
except Exception as e:
    logger.error("Error in labor code action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "labor.laborcode.action",
    "description": "Labor Code Action - Set vendor as required for X2 labor codes",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLABORCODE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LABOR",
            "attributeName": "LABORCODE",
            "description": "Set TMG_VENDOR field as required when labor code starts with X2",
            "runAction": True
        }
    ]
}
