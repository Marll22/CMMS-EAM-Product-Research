################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: LOCATIONUSERCUST.OBJ.SAVE
# Object: LOCATIONUSERCUST
#
# Author: Converted from Java MBO TMG_LocationUserCust
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_LocationUserCust.java save() method
#                                         Validate exactly one primary engineer
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Good
# - Business Area: Location/Personnel
#
################################################################################
#
# DESCRIPTION:
#   Validate exactly one primary engineer per location before save.
#   Also prevents deletion of primary engineer when other users exist.
#
# BUSINESS REQUIREMENTS:
#   - Exactly one location user must be marked as primary engineer
#   - Primary engineer cannot be deleted if other users exist
#   - Validation runs before saving to ensure data integrity
#
# CONVERTED FROM: tmg.app.location.TMG_LocationUserCust.save()
#   Original: Java MBO save() method
#
################################################################################

from psdi.util import MXApplicationException
from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.LOCATIONUSERCUST")
className = "locationusercust.obj.save"

try:
    logger.debug(className + ": Entering SAVE event")
    
    # Validate primary engineer constraints:
    # 1. Exactly one location user must be marked as primary engineer
    # 2. Primary engineer cannot be deleted if other users exist
    mboset = mbo.getThisMboSet()
    primary_count = 0
    i = 0
    
    if mboset.count(MboConstants.DBCOUNTONLY) > 0:
        this_mbo = mboset.getMbo(i)
        
        while this_mbo is not None:
            if not this_mbo.toBeDeleted():
                # Count non-deleted records marked as primary engineer
                if this_mbo.getBoolean("tmg_isprimaryeng"):
                    primary_count += 1
            else:
                # Check if deleting the primary engineer
                if this_mbo.getBoolean("tmg_isprimaryeng") and mboset.count(MboConstants.DBCOUNTONLY) > 1:
                    logger.error(className + ": Cannot delete primary engineer when other users exist")
                    raise MXApplicationException("locations", "primaryEngcannotbedeleted")
            
            i += 1
            this_mbo = mboset.getMbo(i)
        
        # Validate exactly one primary engineer
        if primary_count != 1:
            logger.error(className + ": Primary engineer count is " + str(primary_count) + ", must be exactly 1")
            raise MXApplicationException("locations", "exactlyOnePrimaryEngAllowed")
    
    logger.debug(className + ": Validation passed, exactly one primary engineer")
    logger.debug(className + ": Exiting SAVE event")
    
except MXApplicationException as e:
    # Re-raise application exceptions
    raise
except Exception as e:
    logger.error(className + ": Error in SAVE event", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "LOCATIONUSERCUST.OBJ.SAVE",
    "description": "Validate exactly one primary engineer per location before save",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "objectName": "LOCATIONUSERCUST",
            "launchPointType": "OBJECT",
            "launchPointName": "LOCATIONUSERCUST_OBJ_SAVE",
            "description": "Validate primary engineer constraints before save",
            "active": True,
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
