################################################################################
# Script: masterview.obj.add.py
# Object Launch Point - ADD
#
# Launch Point: MASTERVIEW.OBJECT.ADD
# Object: TMG_MASTERVIEW
#
# Author: Converted from Java MBO TMG_MasterView
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_MasterView.java add() method
#                                         TR003544: Set POREQUIRED flag
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Master Contract
#
################################################################################
#
# DESCRIPTION:
#   Called when a new Master Contract is added. Sets the POREQUIRED flag
#   to true, ensuring that a Purchase Order is required for the contract.
#
# BUSINESS REQUIREMENTS (TR003544):
#   - All Master Contracts must have POREQUIRED flag set to true
#   - Ensures Release POs can be created from Master Contracts
#
# CONVERTED FROM: tmg.app.contract.master.TMG_MasterView.add()
#   Original: Java MBO add() method
#   TR: TR003544
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.MASTERVIEW")
className = "masterview.obj.add"

try:
    # Set POREQUIRED flag to true for new Master Contracts
    mbo.setValue("POREQUIRED", True)
    
    logger.debug(className + ": POREQUIRED flag set to true for new Master Contract")
    
except Exception as e:
    logger.error(className + ": Error in add() - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "MASTERVIEW.ADD",
    "description": "Set POREQUIRED flag to true when Master Contract is added",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_MASTERVIEW.ADD",
            "launchPointType": "OBJECT",
            "objectName": "TMG_MASTERVIEW",
            "description": "Initialize POREQUIRED flag on add",
            "save": True,
            "add": True,       # Only runs when adding new records
            "update": False,   # Does not run on updates
            "delete": False,   # Does not run on deletion
            "afterSave": True  # Runs after save operation
        }
    ]
}
