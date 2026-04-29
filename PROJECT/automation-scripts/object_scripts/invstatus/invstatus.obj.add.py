################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: INVSTATUS.OBJ.ADD
# Object: TMG_INVSTATUS
#
# Author: Converted from Java MBO TMG_InvStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_InvStatus.java add()
#                                         SC-6.15: Create history when inventory status changes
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
#   Creates a new inventory status history record when an inventory item's 
#   status changes at a specific location. Populates the history record with 
#   current inventory status, change date, user, and location memo. This 
#   maintains an audit trail of all status changes for inventory by location.
#
# BUSINESS REQUIREMENTS (SC-6.15 Inventory Status Extension):
#   - Track all inventory status changes by location with timestamp and user
#   - Maintain complete audit trail of status history per location
#   - Prevent orphan status records (must have parent INVENTORY or TOOLINV)
#   - Auto-populate initial status when item added to location
#   - Support both INVENTORY and TOOLINV objects
#
# CONVERTED FROM: tmg.plus.app.inventory.TMG_InvStatus.add()
#   Original: Java MBO add() method
#   Related: createStatusHistory() helper method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_INVSTATUS")
className = "invstatus.obj.add"

# ==========================================================================================
# HELPER FUNCTIONS
# ==========================================================================================

def create_status_history(mbo):
    # Create a new status history record from the parent INVENTORY/TOOLINV object.
    # 
    # Validates that the owner is an INVENTORY or TOOLINV object and populates
    # the history record with current status, location, change date, user, and memo.
    # 
    # Args:
    #     mbo: The TMG_INVSTATUS Mbo being added
    #     
    # Raises:
    #     MXApplicationException: If no parent INVENTORY/TOOLINV exists (orphan record)
    
    inventory = mbo.getOwner()
    
    # Validate parent relationship - must be called from INVENTORY or TOOLINV
    if inventory is None:
        raise MXApplicationException("item", "addstatus")
    
    owner_name = inventory.getName()
    if owner_name not in ["INVENTORY", "TOOLINV"]:
        raise MXApplicationException("item", "addstatus")
    
    # Populate history record from parent inventory
    # Flag 2 = NOACCESSCHECK
    mbo.setValue("tmg_itemnum", inventory.getString("itemnum"), MboConstants.NOACCESSCHECK)
    mbo.setValue("itemsetid", inventory.getString("itemsetid"), MboConstants.NOACCESSCHECK)
    mbo.setValue("status", inventory.getString("status"), MboConstants.NOACCESSCHECK)
    mbo.setValue("location", inventory.getString("location"), MboConstants.NOACCESSCHECK)
    
    # Set change tracking fields
    mbo.setValue("tmg_changedate", MXServer.getMXServer().getDate(), MboConstants.NOACCESSCHECK)
    mbo.setValue("tmg_changeby", mbo.getUserInfo().getUserName(), MboConstants.NOACCESSCHECK)
    
    # Set memo with location context
    location = inventory.getString("location")
    memo = "Item added to " + location
    mbo.setValue("tmg_memo", memo, MboConstants.NOACCESSCHECK)
    
    logger.debug(className + ": Created status history record for item " + 
                 inventory.getString("itemnum") + " at location " + location + 
                 ", status: " + inventory.getString("status"))

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Create and populate the inventory status history record
    create_status_history(mbo)
    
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
    "autoscript": "INVSTATUS.OBJ.ADD",
    "description": "Create inventory status history record (SC-6.15 Inventory Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "INVSTATUS_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Create status history when inventory status changes at location",
        "objectName": "TMG_INVSTATUS",
        "save": True,
        "add": True,
        "update": False,
        "delete": False,
        "afterSave": True
    }]
}
