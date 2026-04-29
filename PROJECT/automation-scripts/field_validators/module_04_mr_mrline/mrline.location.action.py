################################################################################
# Script: mrline.location.action.py
# Description: Field validator for MRLINE.LOCATION attribute
#              Handles location selection and updates GL account
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) Line Location Management
#   - Module: Material Request (MR) Management
#   - Purpose: Auto-populates asset when single asset exists at location,
#     manages GL account updates based on location selection
#   - Enhances user experience by reducing data entry requirements
#
# Business Logic:
#   - If wonum exists, no action taken (WO-driven MR)
#   - If location is cleared, updates GL account
#   - If only one asset at location, auto-populates assetnum
#   - Updates GL account after location selection
#   - Supports location-based financial tracking
#
# Launch Points:
#   1. SCMRLINELOCATION_ACTION (MRLINE.LOCATION, ACTION)
#
# History:
#   Date       Developer  Description
#   ---------- ---------- -------------------------------------------------------
#   2025-01-18 SDK        Converted from TMG_FldMRLineLocation.java
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    ############################################################################
    # Main script logic
    ############################################################################
    
    # Get the MR line Mbo
    mrline = mbo
    
    # If work order number exists, skip processing
    if not mrline.isNull("WONUM"):
        # Exit script - no action needed when wonum exists
        pass
    else:
        # If location field is null, update GL account and exit
        if mrline.isNull("LOCATION"):
            mrline.updateGlAccount()
        else:
            # If assetnum is not populated, check for single asset at location
            if mrline.isNull("ASSETNUM"):
                # Get assets at this location
                asset_set = mrline.getMboSet("ASSET")
                
                # If exactly one asset exists at location, auto-populate assetnum
                if asset_set.count() == 1:
                    asset = asset_set.getMbo(0)
                    if asset is not None:
                        mrline.setValue("ASSETNUM", asset.getString("ASSETNUM"), 11)  # 11 = NOVALIDATION_AND_NOACTION
                
                # Close the asset set
                asset_set.close()
            
            # Update GL account based on location
            mrline.updateGlAccount()

except Exception as e:
    logger.error("Error in mrline.location.action: %s", str(e))
    raise

################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "mrline.location.action",
    "description": "Handles MR line location selection and GL account updates",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINELOCATION_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Handle location selection and GL account update",
            "objectName": "MRLINE",
            "attributeName": "LOCATION",
            "event": "ACTION"
        }
    ]
}
