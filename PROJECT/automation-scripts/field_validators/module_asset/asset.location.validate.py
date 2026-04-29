################
# Script: Asset Location Field Validation Handler
# Object/Field: ASSET.LOCATION
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: asset.location.validate.py
#
# Conversion: Converted from TMG_FldAssetLocation.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\asset\TMG_FldAssetLocation.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Validates asset-to-location association when asset status is OPERATING
#
# Business Logic:
# - Extends FldAssetLocation for LOCATION field in ASSET
# - VALIDATE: Ensures asset conditions match location requirements
#   * Checks if asset status is "OPERATING" (translated from internal)
#   * If OPERATING, validates association via validateAssociationToLocation()
#   * validateAssociationToLocation():
#     - Gets asset's location from LOCATION relationship
#     - Queries LOCOPER for location operational requirements
#     - Builds asset condition string: TMG_ASME + TMG_EQ + TMG_PLUSQUAL + TMG_SEISMIC
#     - Builds location condition string: TMG_ASME + TMG_EQ + PLUSQUAL + TMG_SEISMICCLASS
#     - Compares asset conditions to location conditions
#     - Throws "moas" exception if conditions mismatch
#   * Ensures operational assets meet location operational specs
#
# PWC Recommendation:
# - Complexity: Medium (85 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Asset Management, location validation, TR20045, TR020252, TR20296
# - Additional Comments: Issue Logic requirements for asset/location association
#
# Launch Points: 1
# - SCASSETLOCATION_VALIDATE (ASSET.LOCATION, VALIDATE event)
#
# Dependencies: 
# - ASSET table
# - LOCATIONS table
# - LOCOPER table (location operations)
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
# 2010-12-29  AK                          TR20296 - Updated validation logic
# 2010-12-08  CMM                         TR020252 - Account for null pointers
# 2010-11-12  AK                          TR20045 - Updated for rework
# 2010-11-11  AK                          1.0 - Created
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.asset.location.validate")

try:
    # Get asset MBO and location value
    asset_mbo = mbo
    location_value = getMboValue()
    location = location_value.getString()
    
    # Get translator for status value
    translator = location_value.getTranslator()
    status = translator.toInternalString("LOCASSETSTATUS", asset_mbo.getString("STATUS"))
    
    logger.debug("Validating asset location: " + location + ", status: " + status)
    
    # Only validate if status is OPERATING
    if status and status.upper() == "OPERATING":
        # Validate association to location
        location_set = asset_mbo.getMboSet("LOCATION")
        
        try:
            if not location_set.isEmpty():
                # Query LOCOPER for location operational requirements
                where_clause = "siteid=:siteid and location='" + location + "'"
                sqf = SqlFormat(asset_mbo, where_clause)
                
                locoper_set = asset_mbo.getMboSet("$CheckLocOper", "LOCOPER", sqf.format())
                
                try:
                    if not locoper_set.isEmpty():
                        locoper = locoper_set.getMbo(0)
                        location_mbo = location_set.getMbo(0)
                        assetnum = asset_mbo.getString("ASSETNUM")
                        
                        # Build asset condition string
                        asset_condition = (asset_mbo.getString("TMG_ASME") +
                                         asset_mbo.getString("TMG_EQ") +
                                         asset_mbo.getString("TMG_PLUSQUAL") +
                                         asset_mbo.getString("TMG_SEISMIC"))
                        
                        # Build location condition string
                        location_condition = (locoper.getString("TMG_ASME") +
                                            locoper.getString("TMG_EQ") +
                                            location_mbo.getString("PLUSQUAL") +
                                            locoper.getString("TMG_SEISMICCLASS"))
                        
                        # Compare conditions
                        if asset_condition.upper() != location_condition.upper():
                            logger.error("Asset condition mismatch for asset: " + assetnum +
                                       ", asset conditions: " + asset_condition +
                                       ", location conditions: " + location_condition)
                            raise MXApplicationException("issl", "moas", [assetnum])
                        else:
                            logger.info("Asset conditions match location requirements for: " + assetnum)
                finally:
                    locoper_set.close()
        finally:
            location_set.close()
    
except MXApplicationException:
    # Re-raise application exceptions
    raise
except Exception as e:
    logger.error("Error validating asset location: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "asset.location.validate",
    "description": "Asset Location Validation - Ensure asset conditions match location requirements",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCASSETLOCATION_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSET",
            "attributeName": "LOCATION",
            "description": "Validate asset location association based on operational conditions when status is OPERATING",
            "runValidate": True
        }
    ]
}
