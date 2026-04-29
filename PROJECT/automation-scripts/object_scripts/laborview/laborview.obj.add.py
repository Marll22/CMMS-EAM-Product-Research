################################################################################
# Script: laborview.obj.add.py
# Object Launch Point - ADD
#
# Launch Point: LABORVIEW.OBJECT.ADD
# Object: TMG_LABORVIEW
#
# Author: Converted from Java MBO TMG_LaborView
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_LaborView.java add() method
#                                         Initial conversion for MAS 9 upgrade
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Labor Rate Contract
#
################################################################################
#
# DESCRIPTION:
#   Called when a new Labor Rate Contract is added. Sets the POREQUIRED flag
#   to true, ensuring that a Purchase Order is required for the contract.
#
# BUSINESS REQUIREMENTS:
#   - All Labor Rate Contracts must have POREQUIRED flag set to true
#   - Ensures Release POs can be created from Labor Rate Contracts
#
# CONVERTED FROM: tmg.app.contract.labor.TMG_LaborView.add()
#   Original: Java MBO add() method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.LABORVIEW")
className = "laborview.obj.add"

try:
    # Set POREQUIRED flag to true for new Labor Rate Contracts
    mbo.setValue("POREQUIRED", True)
    
    logger.debug(className + ": POREQUIRED flag set to true for new Labor Rate Contract")
    
except Exception as e:
    logger.error(className + ": Error in add() - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "LABORVIEW.ADD",
    "description": "Set POREQUIRED flag to true when Labor Rate Contract is added",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_LABORVIEW.ADD",
            "launchPointType": "OBJECT",
            "objectName": "TMG_LABORVIEW",
            "description": "Initialize POREQUIRED flag on add",
            "save": True,
            "add": True,       # Only runs when adding new records
            "update": False,   # Does not run on updates
            "delete": False,   # Does not run on deletion
            "afterSave": True  # Runs after save operation
        }
    ]
}
