# ============================================================================
# Script: tslinelab.obj.candelete.py
# Object: TMG_TSLINELAB
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Validate labor line can be deleted based on parent timesheet status
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineLab.java
# Method: canDelete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINELAB_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINELAB
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINELAB.OBJ.CANDELETE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       Status validation before delete
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSLINELAB")
className = "tslinelab.obj.candelete"


def validate_can_delete():
    # Validate labor line can be deleted.
    #
    # Business Rules:
    # - Only allow delete when parent TS status is NEW or EDIT
    # - Prevents deletion of labor lines on approved/closed timesheets
    # - Throws exception if deletion not allowed
    
    logger.debug(className + ": Validating labor line deletion")
    
    try:
        # Get parent timesheet
        owner = mbo.getOwner()
        
        if owner is None:
            raise Exception("No parent timesheet found")
        
        # Check parent status
        ts_status = owner.getString("TMG_STATUS")
        
        if ts_status not in ["NEW", "EDIT"]:
            from psdi.util import MXApplicationException
            logger.warn(className + ": Cannot delete labor line - TS status: " + ts_status)
            raise MXApplicationException("tmg_ts", "tsedit")
        
        logger.debug(className + ": Labor line deletion allowed for status: " + ts_status)
    
    except Exception as e:
        logger.error(className + ": Error validating delete", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    validate_can_delete()

except Exception as e:
    logger.error(className + ": Error in canDelete script", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TSLINELAB.OBJ.CANDELETE",
    "description": "Validate labor line can be deleted based on TS status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINELAB_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Only allow delete when TS is NEW or EDIT",
            "objectName": "TMG_TSLINELAB",
            "delete": True,
            "beforeDelete": True
            # No operation flags - DELETE events don't need them
        }
    ]
}
