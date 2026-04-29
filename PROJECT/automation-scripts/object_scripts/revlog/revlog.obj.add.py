################################################################################
# Script:
# Object Launch Point - SAVE afterSave
#
# Launch Point: TMG_REVLOG.OBJ.ADD
# Object: TMG_REVLOG
#
# Author: Converted from Java MBO TMG_Revlog
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_Revlog.java add()
#                                         ALM-3819: Auto-populate reported by and
#                                         revision date fields
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Asset/Revision Management
#
################################################################################
#
# DESCRIPTION:
#   Automatically populates revision log record fields when a new revision entry
#   is added. Sets the reported by field to the current user and the revision
#   date to the current date/time.
#
# BUSINESS REQUIREMENTS (ALM-3819: FEG Revision Log Management):
#   - Auto-populate tmg_reportedby with current username
#   - Auto-populate tmg_fegrevdate with current date/time
#   - Ensure audit trail captures who created the revision and when
#   - Maintain revision log integrity with automatic timestamp
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Revlog.add()
#   Original: Java MBO add() method
#   ALM: 3819 - FEG Revision Log Module
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer
from java.util import Date

logger = MXLoggerFactory.getLogger("maximo.application.TMG_REVLOG")
className = "revlog.obj.add"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Get current date/time
    now = Date()
    
    # Set reported by to current user
    username = mbo.getUserName()
    mbo.setValue("tmg_reportedby", username)
    logger.debug(className + ": Set tmg_reportedby to " + username)
    
    # Set revision date to current date/time
    mbo.setValue("tmg_fegrevdate", now)
    logger.debug(className + ": Set tmg_fegrevdate to " + str(now))
    
    logger.debug(className + ": Successfully populated revision log fields for user " + username)
    
except Exception as e:
    logger.error(className + ": Error populating revision log fields", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_REVLOG.OBJ.ADD",
    "description": "Auto-populate revision log fields with current user and date (ALM-3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_REVLOG_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Populate revision log fields on add",
        "objectName": "TMG_REVLOG",
        "save": True,
        "afterSave": True,
        "add": True,
        "update": False,
        "delete": False
    }]
}
