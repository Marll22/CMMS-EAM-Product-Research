################
# Script: Child FEG ID Field Validation Handler
# Object/Field: TMG_FEGRELATE.TMG_FEGID
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_fegrelate.tmg_fegid.validate.py
#
# Conversion: Converted from TMG_FldChildFegId.java (validate method)
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\asset\TMG_FldChildFegId.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Validates FEG relationships to prevent circular references and ensure active status
#
# Business Logic:
# - VALIDATE: Ensures FEG relationship data integrity
#   * Gets child FEG ID from field value
#   * If owner is TMG_FEGS:
#     - Queries parent hierarchy using CONNECT BY
#     - Checks if child FEG exists anywhere in parent chain
#     - Throws "InvalidParent" exception if circular reference detected
#     - Validates child FEG has ACTIVE status
#     - Throws "InvalidFegStatus" exception if not ACTIVE
#   * Prevents parent-child circular references
#   * Ensures only active FEGs can be related
#
# PWC Recommendation:
# - Complexity: Complex (115 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Asset Management, data integrity
#
# Launch Points: 1
# - SCCHILDFEGID_VALIDATE (TMG_FEGRELATE.TMG_FEGID, VALIDATE event)
#
# Dependencies: 
# - TMG_FEGS table (Field Engineering Groups)
# - TMG_FEGRELATE table (FEG relationships)
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
# 2016-03-30  SK                          PPM 30873 - Adding Exclusive FEG relationship
# 2015-07-28  SK                          ALM 3819 - Created
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.tmg_fegrelate.tmg_fegid.validate")

try:
    # Get current relationship MBO and owner
    relate_mbo = mbo
    owner = relate_mbo.getOwner()
    child_feg = getMboValue().getString()
    
    logger.debug("Validating FEG relationship for child FEG: " + child_feg)
    
    # Only validate if owner is TMG_FEGS
    if owner and owner.isBasedOn("TMG_FEGS"):
        siteid = owner.getString("SITEID")
        owner_feg_id = owner.getString("TMG_FEGID")
        
        # Query parent hierarchy to detect circular references
        where_clause = ("siteid='" + siteid + "' " +
                       "connect by prior tmg_fegparent=tmg_fegid " +
                       "start with tmg_fegid='" + owner_feg_id + "'")
        
        parent_set = owner.getMboSet("$tmg_fegs", "TMG_FEGS", where_clause)
        
        try:
            # Check if child FEG exists in parent hierarchy
            par_mbo = parent_set.moveFirst()
            while par_mbo is not None:
                if par_mbo.getString("TMG_FEGID").upper() == child_feg.upper():
                    logger.error("Circular reference detected: " + child_feg + 
                               " is in parent hierarchy of " + owner_feg_id)
                    raise MXApplicationException("fegs", "InvalidParent")
                par_mbo = parent_set.moveNext()
        finally:
            parent_set.close()
        
        # Validate child FEG status is ACTIVE
        child_feg_set = relate_mbo.getMboSet("TMG_FEGS")
        
        try:
            if not child_feg_set.isEmpty():
                child_feg_mbo = child_feg_set.getMbo(0)
                status = child_feg_mbo.getString("TMG_STATUS")
                
                if status.upper() != "ACTIVE":
                    logger.error("Invalid FEG status: " + status + " for FEG: " + child_feg)
                    raise MXApplicationException("fegs", "InvalidFegStatus")
        finally:
            child_feg_set.close()
        
        logger.info("FEG relationship validation passed for: " + child_feg)
    
except MXApplicationException:
    # Re-raise application exceptions
    raise
except Exception as e:
    logger.error("Error validating FEG relationship: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_fegrelate.tmg_fegid.validate",
    "description": "Child FEG ID Validation - Prevent circular references and ensure active status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCHILDFEGID_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_FEGRELATE",
            "attributeName": "TMG_FEGID",
            "description": "Validate FEG relationship to prevent circular references and ensure active status",
            "runValidate": True
        }
    ]
}
