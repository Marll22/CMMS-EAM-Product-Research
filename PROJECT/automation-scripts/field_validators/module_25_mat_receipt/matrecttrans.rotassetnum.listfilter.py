################
# Script: Material Receipt Transaction Rotation Asset RETRIEVE_LIST Filter
# Object/Field: MATRECTTRANS.ROTASSETNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.rotassetnum.listfilter.py
#
# Conversion: Converted from TMG_FldMatReceiptRotAsset.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\receiving\TMG_FldMatReceiptRotAsset.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter rotation asset list to show only assets eligible for inventory rotation
#
# Business Logic:
# - Restricts rotation asset lookup to assets in same location as material receipt
# - Filters assets by status (typically ACTIVE only)
# - Retrieves location information from parent MATRECTTRANS record
# - Ensures only assets in the correct location appear in lookup
# - Used for inventory rotation and asset tracking in material receipts
# - Critical for SAP MES integration and inventory management
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Asset rotation, inventory management, SAP integration
#
# Launch Points: 1
# - SCMATRECTTRANSROTASSET_LIST (MATRECTTRANS.ROTASSETNUM, RETRIEVE_LIST event)
#
# Dependencies: ASSET (asset master), location filtering
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080729    AK                          Original Java creation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.rotassetnum.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get location from parent MATRECTTRANS record
    location = mbo_obj.getString("location")
    
    # Get the asset list
    asset_list = mbo_value.getList()
    
    if asset_list and location:
        # Filter assets to those in the same location as the material receipt
        asset_list.setWhere("location = '" + location + "' and status = 'ACTIVE'")
    elif asset_list:
        # If no location, filter to ACTIVE assets only
        asset_list.setWhere("status = 'ACTIVE'")
    
    logger.warning("Rotation asset list filtered for location: " + (location if location else "NONE"))
    
except Exception as e:
    logger.error("Error filtering rotation asset list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.rotassetnum.listfilter",
    "description": "Material Receipt Rotation Asset LIST Filter - Filter by location and status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSROTASSET_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter rotation assets to those in the same location as material receipt",
            "objectName": "MATRECTTRANS",
            "attributeName": "ROTASSETNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
