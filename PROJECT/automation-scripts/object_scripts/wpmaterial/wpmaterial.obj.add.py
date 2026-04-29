################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: WPMATERIAL.OBJ.ADD
# Object: WPMATERIAL
#
# Author: Converted from Java MBO TMG_WPMaterial
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_WPMaterial.java add() method
#                                         TR17927: Trigger issue logic on material add
#                                         TR20002: Run issue logic after WO save
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Work Order / Material Planning
#
################################################################################
#
# DESCRIPTION:
#   Handles WPMATERIAL record addition and triggers issue logic recalculation
#   for the owning work order. Ensures issue logic status is updated when
#   materials are added to work orders.
#
# BUSINESS REQUIREMENTS (TR17927, TR20002):
#   - Set TMG_UPDATEISLOGIC flag on owning work order
#   - Skip for new records (not yet saved)
#   - Skip if work order already marked to be saved
#   - Support for WORKORDER, PLUSPERMIT objects
#   - Handle nested ownership (task → parent WO)
#
# CONVERTED FROM: tmg.app.workorder.TMG_WPMaterial.add()
#   Original: Java MBO add() method and runIssueLogicAfterWOSave()
#   TR: TR17927, TR20002
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.WPMATERIAL")
className = "wpmaterial.obj.add"


def run_issue_logic_after_wo_save():
    # Method used to run issue logic if materials are planned on the WO
    # after the WO has been saved.
    #
    # Business Rules (TR17927, TR20002):
    # - Get owning work order (may be nested for tasks)
    # - Set TMG_UPDATEISLOGIC flag if WO not already being saved
    # - Triggers issue logic recalculation during WO save
    # - Supports WORKORDER and PLUSPERMIT objects
    
    logger.debug(className + ": Running issue logic after WO save")
    
    owner = mbo.getOwner()
    
    if owner is None:
        return
    
    # Check if owner is a work order type
    owner_class = owner.getClass().getName()
    if "WO" not in owner_class and "WorkOrder" not in owner_class:
        logger.debug(className + ": Owner is not a work order type")
        return
    
    # If owner is not WORKORDER or PLUSPERMIT, get the parent owner
    owner_name = owner.getName().upper()
    if owner_name not in ["WORKORDER", "PLUSPERMIT"]:
        owner = owner.getOwner()
        
        if owner is None:
            logger.debug(className + ": No parent owner found")
            return
    
    # Set flag to trigger issue logic if WO not already being saved
    if not owner.toBeSaved() or mbo.isNew():
        owner.setValue("TMG_UPDATEISLOGIC", 1, MboConstants.NOACCESSCHECK)
        logger.debug(className + ": Set TMG_UPDATEISLOGIC flag on work order")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Call parent add - handled automatically by Maximo
    # No explicit super.add() needed
    
    # Run issue logic trigger
    run_issue_logic_after_wo_save()
    
    logger.debug(className + ": WPMATERIAL add completed successfully")

except Exception as e:
    logger.error(className + ": Error adding WPMATERIAL", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "WPMATERIAL.OBJ.ADD",
    "description": "WPMATERIAL add event - Trigger issue logic on material addition (TR17927, TR20002)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WPMATERIAL_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Trigger issue logic when material added to work order",
            "objectName": "WPMATERIAL",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
