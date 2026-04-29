################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: FEGS.OBJ.SAVE
# Object: TMG_FEGS
#
# Author: Converted from Java MBO TMG_Fegs
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Fegs.java save() method
#                                         ALM 3819: FEG Management functionality
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: FEG Management
#
################################################################################
#
# DESCRIPTION:
#   Updates audit tracking fields when FEG record is saved. Maintains audit
#   trail by recording who last modified the FEG and when.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Track who last modified the FEG
#   - Record timestamp of last modification
#   - Update audit fields on every save operation
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Fegs.save()
#   Original: Java MBO save() method (called BEFORE super.save())
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGS")
className = "fegs.obj.save"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Updating FEG audit fields")
    
    # Get current username and server date
    username = mbo.getUserName()
    current_date = MXServer.getMXServer().getDate()
    
    # Update audit tracking fields
    mbo.setValue("TMG_LASTUPDATEBY", username, MboConstants.NOACCESSCHECK)
    mbo.setValue("TMG_LASTUPDATEDATE", current_date, MboConstants.NOACCESSCHECK)
    
    logger.debug(className + ": FEG audit fields updated successfully")

except Exception as e:
    logger.error(className + ": Error updating FEG audit fields", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGS.OBJ.SAVE",
    "description": "TMG_FEGS save event - Update audit tracking fields (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGS_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Track last update user and date when FEG is saved",
            "objectName": "TMG_FEGS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
