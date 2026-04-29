# ============================================================================
# Script: locoper.obj.save.py
# Object: LOCOPER
# Launch Point: Object (SAVE - beforeSave)
# 
# Description:
# Validate asset safety requirements match location before save
#
# Converted From:
# Java Class: tmg.app.location.TMG_LocOper.java
# Method: save(), checkAssetSafetyRequirements()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Location/Asset Management
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: LOCOPER_OBJ_SAVE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: LOCOPER
#   Save - Add: Yes
#   Save - Update: Yes
#   Save - Delete: No
#   Before Save: Yes
#
# Script Settings:
#   Script Name: LOCOPER.OBJ.SAVE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: TR20296 - Check asset safety requirements
# - Note: Compares safety requirements between location and operating assets
#
# ============================================================================

from psdi.util import MXApplicationException

# Get the current MBO (LOCOPER record)
locoper = mbo

# Get parent location
location = locoper.getThisMboSet().getOwner()

if location is not None:
    # Get location's safety requirement string
    location_condition = (locoper.getString("TMG_ASME") + 
                         locoper.getString("TMG_EQ") + 
                         location.getString("PLUSQUAL") + 
                         locoper.getString("TMG_SEISMICCLASS"))
    
    # Get assets for this location
    asset_set = location.getMboSet("ASSET")
    
    try:
        if not asset_set.isEmpty():
            # Loop through all assets
            i = 0
            asset = asset_set.getMbo(i)
            
            while asset is not None:
                # Get asset status (internal value)
                asset_status = asset.getTranslator().toInternalString("LOCASSETSTATUS", 
                                                                      asset.getString("STATUS"))
                
                # Only check OPERATING assets
                if asset_status is not None and asset_status.upper() == "OPERATING":
                    # Get asset's safety requirement string
                    asset_condition = (asset.getString("TMG_ASME") + 
                                     asset.getString("TMG_EQ") + 
                                     asset.getString("TMG_PLUSQUAL") + 
                                     asset.getString("TMG_SEISMIC"))
                    
                    # Compare conditions
                    if asset_condition.upper() != location_condition.upper():
                        # Throw exception if mismatch found
                        asset_num = asset.getString("ASSETNUM")
                        raise MXApplicationException("issl", "moas", [asset_num])
                
                # Get next asset
                i += 1
                asset = asset_set.getMbo(i)
    finally:
        # Always close the asset set
        if asset_set is not None:
            asset_set.close()


scriptConfig = {
    "autoscript": "LOCOPER.OBJ.SAVE",
    "description": "Validate safety requirements match between location and assets (TR20296)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "LOCOPER_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Check ASME, EQ, PLUSQUAL, SEISMICCLASS between location and assets",
            "objectName": "LOCOPER",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
