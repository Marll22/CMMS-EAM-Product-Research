################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: TMG_TS.OBJ.SAVE
# Object: TMG_TS
#
# Author: Converted from Java MBO TMG_Ts
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_Ts.java save() method
#                                         CC5366303-1: Track change date and user
#                                         CC5044982-11: Performance optimization
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: CLR / Timesheet
#
################################################################################
#
# DESCRIPTION:
#   Handles TMG_TS (timesheet) save operations. Updates change tracking fields
#   (tmg_changedate, tmg_changeby) when existing records are modified.
#
# BUSINESS REQUIREMENTS (CC5366303-1):
#   - Track when timesheet is modified (not added)
#   - Set tmg_changedate to current server date
#   - Set tmg_changeby to current user name
#   - Skip for new records (toBeAdded)
#
# BUSINESS REQUIREMENTS (CC5044982-11):
#   - Cost calculations (calculateTotalCost, calculatePendingTotalCost) are
#     NOT performed on save for performance reasons
#   - Cost calculations moved to separate action launch points
#   - Avoid unnecessary DB operations during cron task execution
#
# CONVERTED FROM: tmg.app.clr.TMG_Ts.save()
#   Original: Java MBO save() method
#   Note: Cost calculation methods converted to separate action scripts
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TS")
className = "ts.obj.save"


def update_change_tracking():
    # Update change tracking fields for modified timesheets.
    #
    # Business Rules (CC5366303-1):
    # - Only update for existing records that are modified
    # - Set tmg_changedate to current server datetime
    # - Set tmg_changeby to current logged-in user
    # - Skip for new records being added
    
    logger.debug(className + ": Updating change tracking fields")
    
    # Only update change tracking for existing modified records
    if not mbo.toBeAdded() and mbo.isModified():
        # Set change date to server date
        current_date = MXServer.getMXServer().getDate()
        mbo.setValue("tmg_changedate", current_date, "NOACCESSCHECK")
        
        # Set change user to current user
        user_name = mbo.getUserInfo().getUserName()
        mbo.setValue("tmg_changeby", user_name, "NOACCESSCHECK")
        
        logger.debug(className + ": Change tracking updated - user: " + user_name)


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    update_change_tracking()
    
    logger.debug(className + ": TMG_TS save completed successfully")

except Exception as e:
    logger.error(className + ": Error saving TMG_TS", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TS.OBJ.SAVE",
    "description": "Timesheet save - Update change tracking fields (CC5366303-1, CC5044982-11)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TS_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Track changes to timesheet records",
            "objectName": "TMG_TS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
