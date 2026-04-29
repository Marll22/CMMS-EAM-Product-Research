################################################################################
# Script:
# Object Launch Point - BEFORE SAVE
#
# Launch Point: WORKLOG.OBJ.SAVE
# Object: TMG_WORKLOG
#
# Author: Converted from Java MBO TMG_Worklog
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Worklog.java save() method
#                                         ALM 3819: Worklog modification audit + readonly enforcement
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
################################################################################
#
# DESCRIPTION:
#   Updates modification audit fields and enforces readonly restrictions on
#   context-specific fields before saving worklog records.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Update TMG_MODIFYBY to current user (on modifications only)
#   - Update TMG_MODIFYDATE to current timestamp (on modifications only)
#   - Enforce readonly on TMG_PLUSTERM (except PLUSTERM parent)
#   - Enforce readonly on TMG_PLUSITEM (except PLUSITEM parent)
#   - Provide complete audit trail for worklog changes
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Worklog.save()
#   Original: Java MBO save() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_WORKLOG")
className = "worklog.obj.save"


def validate_readonly_fields():
    # Validates that context-specific readonly fields haven't been modified.
    # TMG_PLUSTERM readonly unless parent is PLUSTERM.
    # TMG_PLUSITEM readonly unless parent is PLUSITEM.
    logger.debug(className + ": Validating readonly field restrictions")
    
    parent_name = mbo.getString("RECORDKEY")
    
    # Check TMG_PLUSTERM field
    if parent_name != "PLUSTERM":
        if mbo.isModified("TMG_PLUSTERM"):
            error_msg = "TMG_PLUSTERM field is readonly for " + str(parent_name) + " worklogs"
            logger.error(className + ": " + error_msg)
            service.error("TMG_WORKLOG", "readonlyFieldModified", ["TMG_PLUSTERM", parent_name])
    
    # Check TMG_PLUSITEM field
    if parent_name != "PLUSITEM":
        if mbo.isModified("TMG_PLUSITEM"):
            error_msg = "TMG_PLUSITEM field is readonly for " + str(parent_name) + " worklogs"
            logger.error(className + ": " + error_msg)
            service.error("TMG_WORKLOG", "readonlyFieldModified", ["TMG_PLUSITEM", parent_name])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing worklog save")
    
    # Validate readonly field restrictions
    validate_readonly_fields()
    
    # Update modification audit fields (only if not a new record)
    if not mbo.toBeAdded():
        current_user = mbo.getUserInfo().getUserName()
        current_date = MXServer.getMXServer().getDate()
        
        mbo.setValue("TMG_MODIFYBY", current_user, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        mbo.setValue("TMG_MODIFYDATE", current_date, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        logger.debug(className + ": Worklog modified by " + current_user + " at " + str(current_date))
    
    logger.debug(className + ": Worklog save processing completed")

except Exception as e:
    logger.error(className + ": Error during worklog save", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "WORKLOG.OBJ.SAVE",
    "description": "TMG_WORKLOG beforeSave - Update modification audit and enforce readonly (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKLOG_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Track modifications and validate readonly field restrictions",
            "objectName": "TMG_WORKLOG",
            "save": True,
            "add": False,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
