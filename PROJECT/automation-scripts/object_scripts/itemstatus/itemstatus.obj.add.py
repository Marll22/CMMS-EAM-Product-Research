################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: ITEMSTATUS.OBJ.ADD
# Object: TMG_ITEMSTATUS
#
# Author: Converted from Java MBO TMG_ItemStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_ItemStatus.java add()
#                                         SC-6.15: Create history record when ITEM status changes
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory / Item Management
#
################################################################################
#
# DESCRIPTION:
#   Creates a new item status history record when an item's status changes.
#   Populates the history record with current item status, change date, user,
#   and memo. This maintains an audit trail of all status changes for items.
#
# BUSINESS REQUIREMENTS (SC-6.15 Item Status Extension):
#   - Track all item status changes with timestamp and user
#   - Maintain complete audit trail of status history
#   - Prevent orphan status records (must have parent ITEM)
#   - Auto-populate initial status on item creation
#
# CONVERTED FROM: tmg.plus.app.item.TMG_ItemStatus.add()
#   Original: Java MBO add() method
#   Related: createHistoryRecord() helper method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_ITEMSTATUS")
className = "itemstatus.obj.add"

# ==========================================================================================
# HELPER FUNCTIONS
# ==========================================================================================

def create_history_record(mbo):
    # Create a new status history record from the parent ITEM object.
    # 
    # Validates that the owner is an ITEM object and populates the history
    # record with current status, change date, user, and memo.
    # 
    # Args:
    #     mbo: The TMG_ITEMSTATUS Mbo being added
    #     
    # Raises:
    #     MXApplicationException: If no parent ITEM exists (orphan record)
    owner = mbo.getOwner()
    
    # Validate parent relationship - must be called from ITEM object
    if owner is None or not owner.isBasedOn("ITEM"):
        # Throw exception if trying to create orphan status record
        raise MXApplicationException("item", "addstatus")
    
    # Populate history record from parent ITEM
    # Flag 2L = NOACCESSCHECK
    mbo.setValue("tmg_itemnum", owner.getString("itemnum"), 2)
    mbo.setValue("itemsetid", owner.getString("itemsetid"), 2)
    mbo.setValue("status", owner.getString("status"), 2)
    
    # Set change tracking fields
    mbo.setValue("tmg_changedate", MXServer.getMXServer().getDate(), 2)
    mbo.setValue("tmg_changeby", mbo.getUserInfo().getUserName(), 2)
    mbo.setValue("tmg_memo", "Initial status of Item on creation", 2)
    
    logger.debug(className + ": Created status history record for item " + 
                 owner.getString("itemnum") + ", status: " + owner.getString("status"))

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Create and populate the status history record
    create_history_record(mbo)
    
except MXApplicationException as e:
    # Re-raise application exceptions (validation failures)
    logger.error(className + ": Validation error creating status history", e)
    raise
    
except Exception as e:
    # Log and re-raise any other errors
    logger.error(className + ": Error creating status history record", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "ITEMSTATUS.OBJ.ADD",
    "description": "Create item status history record (SC-6.15 Item Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "ITEMSTATUS_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Create status history record when item status changes",
        "objectName": "TMG_ITEMSTATUS",
        "save": True,
        "add": True,
        "update": False,
        "delete": False,
        "afterSave": True
    }]
}
