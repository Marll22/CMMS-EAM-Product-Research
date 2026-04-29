################################################################################
# Script:
# Object Launch Point - AFTER SAVE
#
# Launch Point: WORKLOG.OBJ.ADD
# Object: TMG_WORKLOG
#
# Author: Converted from Java MBO TMG_Worklog
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Worklog.java add() method
#                                         ALM 3819: Worklog creation audit tracking
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
################################################################################
#
# DESCRIPTION:
#   Sets creation audit fields when new worklog records are added to track
#   who created the record and when.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Set TMG_CREATEBY to current user
#   - Set TMG_CREATEDATE to current timestamp
#   - Provide audit trail for worklog creation
#   - Support compliance and traceability requirements
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Worklog.add()
#   Original: Java MBO add() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer
from java.util import Date

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_WORKLOG")
className = "worklog.obj.add"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Setting worklog creation audit fields")
    
    # Get current user and timestamp
    current_user = mbo.getUserInfo().getUserName()
    current_date = MXServer.getMXServer().getDate()
    
    # Set creation audit fields
    mbo.setValue("TMG_CREATEBY", current_user, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    mbo.setValue("TMG_CREATEDATE", current_date, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug(className + ": Worklog created by " + current_user + " at " + str(current_date))

except Exception as e:
    logger.error(className + ": Error setting worklog creation audit fields", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "WORKLOG.OBJ.ADD",
    "description": "TMG_WORKLOG add - Set creation audit fields (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKLOG_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Track worklog creation with user and timestamp",
            "objectName": "TMG_WORKLOG",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
