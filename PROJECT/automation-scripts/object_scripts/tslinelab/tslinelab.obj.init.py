# ============================================================================
# Script: tslinelab.obj.init.py
# Object: TMG_TSLINELAB
# Launch Point: Object (INIT)
# 
# Description:
# Initialize timesheet labor line with field-level security based on parent TS status
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineLab.java
# Method: init()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINELAB_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINELAB
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINELAB.OBJ.INIT
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       TR011884: Removed unnecessary code causing issues
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSLINELAB")
className = "tslinelab.obj.init"


def initialize_tslinelab():
    # Initialize timesheet labor line field security.
    #
    # Business Rules (TR011884):
    # - Lock fields when parent TS status is not NEW or EDIT
    # - Fields locked: PO line num, ref WO, task ID, labor code, dates/times,
    #   regular hours, rate, TS line num, craft, skill level, GL account
    # - Allows editing only when timesheet is in NEW or EDIT status
    #
    # TR References:
    # - TR011884: Removed unnecessary init code causing performance issues
    
    logger.debug(className + ": Initializing timesheet labor line")
    
    try:
        # Get parent timesheet
        owner = mbo.getOwner()
        
        if owner is None:
            logger.warn(className + ": No parent timesheet found")
            return
        
        # Get parent timesheet status
        ts_status = owner.getString("TMG_STATUS")
        
        # Lock fields if status is not NEW or EDIT
        if ts_status not in ["NEW", "EDIT"]:
            lock_fields = [
                "TMG_POLINENUM",
                "TMG_REFWO",
                "TMG_TASKID",
                "TMG_LABORCODE",
                "TMG_STARTDATE",
                "TMG_STARTTIME",
                "TMG_REGULARHRS",
                "TMG_FINISHDATE",
                "TMG_FINISHTIME",
                "TMG_RATE",
                "TMG_TSLINENUM",
                "TMG_CRAFT",
                "TMG_SKILLLEVEL",
                "TMG_GLDEBITACCT"
            ]
            
            mbo.setFieldFlag(lock_fields, "READONLY", True)
            
            logger.debug(className + ": Locked fields for status: " + ts_status)
        else:
            logger.debug(className + ": Fields editable for status: " + ts_status)
    
    except Exception as e:
        logger.error(className + ": Error initializing timesheet labor line", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_tslinelab()

except Exception as e:
    logger.error(className + ": Error in init script", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TSLINELAB.OBJ.INIT",
    "description": "Initialize timesheet labor line with field-level security (TR011884)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINELAB_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Lock fields based on parent timesheet status",
            "objectName": "TMG_TSLINELAB",
            "initializeValue": True
            # No operation flags - INIT events don't need them
        }
    ]
}
