################
# Script: MR Line Store Location Action and Validation
# Object/Field: MRLINE.STORELOC
# Event: ACTION + VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: mrline.storeloc.validate.py
#
# Conversion: Converted from TMG_FldMRLineStoreloc.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\mr\TMG_FldMRLineStoreloc.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Handles store location selection on MR lines. Clears manufacturer fields
#          when store location is selected and validates site matching.
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) Line Storeroom Management
#   - Module: Material Request (MR) Line Location Integration
#   - Purpose: Ensures storeroom location matches MR line site,
#     prevents cross-site inventory transactions, and maintains data integrity
#   - Clears manufacturer when storeroom changes to prevent outdated references
#   - Critical for multi-site inventory control and compliance
#
# Business Logic:
# - ACTION event: Clears manufacturer and tmg_mfgpartnum fields when storeloc is set
# - Makes manufacturer and tmg_mfgpartnum read-only after clearing
# - VALIDATE event: Ensures storelocsite matches the MR line siteid
# - Throws error if store location belongs to different site than MR line
# - Maintains data integrity for inventory requests from storerooms
# - Prevents invalid data entry and maintains consistency
# - Manufacturer clearing supports dynamic storeroom changes
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Maintenance Requests (MR) Processing and Data Validation
#
# Launch Points: 2
# - SCMRLINESTORELOC_ACTION (MRLINE.STORELOC, ACTION event)
# - SCMRLINESTORELOC_VALIDATE (MRLINE.STORELOC, VALIDATE event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldMRLineStoreloc.java (CC4932686-1, PPM 31937)
# 20120406    KK                          Original Java creation
# 20120412    KK                          Modified action() method
# 20160613    SK                          PPM 31937 - Update Validation on Desktop Requisition Line
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.mrline.storeloc")

try:
    # Get the MboValue and MR line MBO
    mbo_value = mbo
    mrline_mbo = mbo_value.getMbo()
    
    # Determine event type
    event_type = launchpoint.get("event") if "launchpoint" in dir() else "ACTION"
    
    logger.debug("=== MR Line Store Location - Event: {} ===".format(event_type))
    
    if event_type == "ACTION":
        # ACTION event: Clear manufacturer fields when store location is selected
        if not mbo_value.isNull():
            logger.debug("Store location selected - clearing manufacturer fields")
            
            # Clear manufacturer field
            mrline_mbo.setValueNull("manufacturer", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            mrline_mbo.setFieldFlag("manufacturer", MboConstants.READONLY, True)
            
            # Clear manufacturer part number field
            mrline_mbo.setValueNull("TMG_MFGPARTNUM", MboConstants.NOACCESSCHECK)
            mrline_mbo.setFieldFlag("TMG_MFGPARTNUM", MboConstants.READONLY, True)
            
            logger.debug("Manufacturer fields cleared and set to read-only")
    
    elif event_type == "VALIDATE":
        # VALIDATE event: Ensure storelocsite matches MR line siteid
        mr_site = mrline_mbo.getString("siteid")
        storeloc_site = mrline_mbo.getString("storelocsite")
        
        logger.debug("MR Site: {}, Store Location Site: {}".format(mr_site, storeloc_site))
        
        if not mr_site.equalsIgnoreCase(storeloc_site):
            logger.error("Store location site {} does not match MR site {}".format(storeloc_site, mr_site))
            raise MXApplicationException("inventory", "notAValidStoreroom")
        
        logger.debug("Site validation passed")
    
    logger.debug("=== MR Line Store Location Processing Complete ===")
    
except MXApplicationException:
    # Re-raise application exceptions
    raise
    
except Exception as e:
    logger.error("Error in MR Line Store Location: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "mrline.storeloc.validate",
    "description": "Handle MR line store location selection and site validation",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINESTORELOC_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Clear manufacturer fields when store location is selected",
            "objectName": "MRLINE",
            "attributeName": "STORELOC",
            "event": "ACTION"
        },
        {
            "launchPointName": "SCMRLINESTORELOC_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate store location site matches MR line site",
            "objectName": "MRLINE",
            "attributeName": "STORELOC",
            "event": "VALIDATE"
        }
    ]
}
