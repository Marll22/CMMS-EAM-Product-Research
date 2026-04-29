################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: FEGS.OBJ.ADD
# Object: TMG_FEGS
#
# Author: Converted from Java MBO TMG_Fegs
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Fegs.java add() method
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
#   Initializes FEG record with default values and audit fields when a new 
#   FEG (Facility Equipment Group) is created.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Set audit tracking fields (last update by/date)
#   - Set default status to DRAFT for new FEGs
#   - Initialize record with current user and server timestamp
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Fegs.add()
#   Original: Java MBO add() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGS")
className = "fegs.obj.add"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Initializing new FEG record")
    
    # Get current username and server date
    username = mbo.getUserName()
    current_date = MXServer.getMXServer().getDate()
    
    # Set audit tracking fields
    mbo.setValue("TMG_LASTUPDATEBY", username, MboConstants.NOACCESSCHECK)
    mbo.setValue("TMG_LASTUPDATEDATE", current_date, MboConstants.NOACCESSCHECK)
    
    # Set initial status to DRAFT
    mbo.setValue("TMG_STATUS", "DRAFT", MboConstants.NOACCESSCHECK)
    
    logger.debug(className + ": FEG record initialized successfully")

except Exception as e:
    logger.error(className + ": Error initializing FEG record", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGS.OBJ.ADD",
    "description": "TMG_FEGS add event - Initialize FEG with audit fields and DRAFT status (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGS_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize FEG record when created",
            "objectName": "TMG_FEGS",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
