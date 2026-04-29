################
# Script: Location User Custom Is Primary Engineer Field Validation Handler
# Object/Field: LOCATIONUSERCUST.TMG_ISPRIMARYENG
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: locationusercust.tmg_isprimaryeng.validate.py
#
# Conversion: Converted from TMG_FldIsPrimaryEng.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\location\TMG_FldIsPrimaryEng.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Ensure exactly one primary engineer is designated across all user customization records
#
# Business Logic:
# - Validates TMG_ISPRIMARYENG field to enforce single primary engineer rule
# - When TMG_ISPRIMARYENG is set to true for current record:
#   * Unsets TMG_ISPRIMARYENG flag on all other records in the set
#   * Ensures only one record can be marked as primary engineer
# - When TMG_ISPRIMARYENG is set to false:
#   * Counts how many other records have TMG_ISPRIMARYENG set to true
#   * If no other primary engineers exist and set has more than 2 records, throws exception
#   * Requires exactly one primary engineer to be designated
# - Applies to multiple objects: ASSETLOCUSERCUST, ASSETUSERCUST, LOCATIONUSERCUST, WOASSETUSERCUST, WOLOCUSERCUST
# - Ensures data integrity by preventing zero or multiple primary engineers
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Engineering field management, primary engineer designation
#
# Launch Points: 5
# - SCISPRIMARYENG_ASSETLOCUSR_VAL (ASSETLOCUSERCUST.TMG_ISPRIMARYENG, VALIDATE event)
# - SCISPRIMARYENG_ASSETUSR_VAL (ASSETUSERCUST.TMG_ISPRIMARYENG, VALIDATE event)
# - SCISPRIMARYENG_LOCUSR_VAL (LOCATIONUSERCUST.TMG_ISPRIMARYENG, VALIDATE event)
# - SCISPRIMARYENG_WOASSETUSR_VAL (WOASSETUSERCUST.TMG_ISPRIMARYENG, VALIDATE event)
# - SCISPRIMARYENG_WOLOCUSR_VAL (WOLOCUSERCUST.TMG_ISPRIMARYENG, VALIDATE event)
#
# Dependencies: 
# - User customization tables (multiple objects)
# - TMG_ISPRIMARYENG boolean field
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20091215    CM                          Performance optimization and cleanup (TR13964)
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.locationusercust.tmg_isprimaryeng.validate")

try:
    # Get the current Mbo and field value
    primary_mbv = getMboValue()
    
    # Exit if field is null
    if primary_mbv is None or primary_mbv.isNull():
        logger.debug("TMG_ISPRIMARYENG is null, validation skipped")
    else:
        curr_mbo = primary_mbv.getMbo()
        primary_person = 0
        
        if curr_mbo is not None:
            # Get the parent set containing all user customization records
            ms_remote = curr_mbo.getThisMboSet()
            
            if ms_remote is not None:
                # Iterate through all records in the set
                for i in range(ms_remote.count() + 1):
                    this_mbo = ms_remote.getMbo(i)
                    
                    if this_mbo is not None:
                        # If current field is being set to true (primary)
                        if primary_mbv.getBoolean():
                            # Unset primary flag on all OTHER records
                            if not this_mbo.equals(curr_mbo):
                                this_mbo.setValue("tmg_isprimaryeng", False)
                                logger.debug("Unset tmg_isprimaryeng on other record")
                        else:
                            # Current field is false, count other primary engineers
                            if this_mbo.getBoolean("tmg_isprimaryeng"):
                                primary_person += 1
                
                # If no primary engineers exist and we have more than 2 records, throw exception
                if primary_person == 0 and ms_remote.count() > 2:
                    ms_remote.close()
                    raise MXApplicationException("locations", "exactlyOnePrimaryEngAllowed")
                else:
                    ms_remote.close()
        
        logger.debug("Primary engineer validation completed")
    
except MXApplicationException as mxe:
    # Re-raise Maximo exceptions (validation errors)
    logger.warn("Primary engineer validation failed: " + str(mxe))
    raise
except Exception as e:
    logger.error("Error in primary engineer validation: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "locationusercust.tmg_isprimaryeng.validate",
    "description": "Is Primary Engineer Validation - Ensure exactly one primary engineer designated",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCISPRIMARYENG_ASSETLOCUSR_VAL",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSETLOCUSERCUST",
            "attributeName": "TMG_ISPRIMARYENG",
            "description": "Validate exactly one primary engineer for asset location user custom",
            "validate": True
        },
        {
            "launchPointName": "SCISPRIMARYENG_ASSETUSR_VAL",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSETUSERCUST",
            "attributeName": "TMG_ISPRIMARYENG",
            "description": "Validate exactly one primary engineer for asset user custom",
            "validate": True
        },
        {
            "launchPointName": "SCISPRIMARYENG_LOCUSR_VAL",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCATIONUSERCUST",
            "attributeName": "TMG_ISPRIMARYENG",
            "description": "Validate exactly one primary engineer for location user custom",
            "validate": True
        },
        {
            "launchPointName": "SCISPRIMARYENG_WOASSETUSR_VAL",
            "launchPointType": "ATTRIBUTE",
            "objectName": "WOASSETUSERCUST",
            "attributeName": "TMG_ISPRIMARYENG",
            "description": "Validate exactly one primary engineer for WO asset user custom",
            "validate": True
        },
        {
            "launchPointName": "SCISPRIMARYENG_WOLOCUSR_VAL",
            "launchPointType": "ATTRIBUTE",
            "objectName": "WOLOCUSERCUST",
            "attributeName": "TMG_ISPRIMARYENG",
            "description": "Validate exactly one primary engineer for WO location user custom",
            "validate": True
        }
    ]
}
