################
# Script: Labor Vendor Field Action Handler
# Object/Field: LABOR.TMG_VENDOR
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: labor.tmg_vendor.action.py
#
# Conversion: Converted from TMG_FldLaborVendor.java (action method)
# Original: TMGMaximo_MAS\businessobjects\tmg\app\labor\TMG_FldLaborVendor.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Creates LaborCraftRate record when labor code starts with X2
#
# Business Logic:
# - ACTION: Triggered when TMG_VENDOR field changes
#   * Gets laborcode from labor MBO
#   * Checks first 2 characters of laborcode
#   * If laborcode starts with "X2":
#     - Creates temporary MboSet for new laborcraftrate record
#     - Adds new LaborCraftRate record
#     - Sets laborcode field (from labor MBO)
#     - Sets orgid field (from labor MBO)
#     - Sets vendor field (from tmg_vendor)
#     - Sets defaultcraft to true
#     - All setValue calls use NOVALIDATION flag (2L)
#   * X2 prefix indicates external labor requiring automatic craft rate setup
#
# PWC Recommendation:
# - Complexity: Medium (50 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Labor Management, X2 labor code handling
#
# Launch Points: 1
# - SCLABORVENDOR_ACTION (LABOR.TMG_VENDOR, ACTION event)
#
# Dependencies: 
# - LABOR table
# - LABORCRAFTRATE table
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.labor.tmg_vendor.action")

try:
    labor_mbo = mbo
    laborcode = labor_mbo.getString("laborcode")
    
    # Check if laborcode starts with X2
    if laborcode and len(laborcode) >= 2:
        labor_initial = laborcode[0:2]
        
        logger.debug("Processing labor vendor action for laborcode: " + laborcode + 
                    ", initial: " + labor_initial)
        
        if labor_initial.upper() == "X2":
            # Create new LaborCraftRate record for X2 labor codes
            logger.info("Creating LaborCraftRate for X2 labor code: " + laborcode)
            
            # Create temporary MboSet with condition that returns no records (1=2)
            laborcraftrate_set = labor_mbo.getMboSet("$new", "laborcraftrate", "1=2")
            
            try:
                # Add new record
                labcraftremote = laborcraftrate_set.add()
                
                # Set values with NOVALIDATION flag (2L)
                labcraftremote.setValue("laborcode", laborcode, 
                                      MboConstants.NOVALIDATION)
                labcraftremote.setValue("orgid", labor_mbo.getString("orgid"), 
                                      MboConstants.NOVALIDATION)
                labcraftremote.setValue("vendor", labor_mbo.getString("tmg_vendor"), 
                                      MboConstants.NOVALIDATION)
                labcraftremote.setValue("defaultcraft", True, 
                                      MboConstants.NOVALIDATION)
                
                logger.info("LaborCraftRate record created successfully for: " + laborcode)
            finally:
                laborcraftrate_set.close()
    
except Exception as e:
    logger.error("Error in labor vendor action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "labor.tmg_vendor.action",
    "description": "Labor Vendor Action - Create LaborCraftRate for X2 labor codes",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLABORVENDOR_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LABOR",
            "attributeName": "TMG_VENDOR",
            "description": "Create LaborCraftRate record when vendor is set for X2 labor codes",
            "runAction": True
        }
    ]
}
