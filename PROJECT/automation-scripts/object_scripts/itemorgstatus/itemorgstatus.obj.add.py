################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: ITEMORGSTATUS.OBJ.ADD
# Object: TMG_ITEMORGSTATUS
#
# Author: Converted from Java MBO TMG_ItemOrgStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_ItemOrgStatus.java add()
#                                         SC-6.15: Create history when item org status changes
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
#   Creates a new item organization status history record when an item's status
#   changes at the organization level. Populates the history record with current
#   item status, change date, user, and organization memo. This maintains an 
#   audit trail of all status changes for items by organization.
#
# BUSINESS REQUIREMENTS (SC-6.15 Item Org Status Extension):
#   - Track all item org status changes with timestamp and user
#   - Maintain complete audit trail of status history per organization
#   - Prevent orphan status records (must have parent ITEMORGINFO)
#   - Auto-populate initial status when item added to organization
#
# CONVERTED FROM: tmg.plus.app.item.TMG_ItemOrgStatus.add()
#   Original: Java MBO add() method
#   Related: setHistoryData() helper method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_ITEMORGSTATUS")
className = "itemorgstatus.obj.add"

# ==========================================================================================
# HELPER FUNCTIONS
# ==========================================================================================

def set_history_data(mbo):
    # Create a new status history record from the parent ITEMORGINFO object.
    # 
    # Validates that the owner is an ITEMORGINFO object and populates the
    # history record with current status, organization, change date, user, and memo.
    # 
    # Args:
    #     mbo: The TMG_ITEMORGSTATUS Mbo being added
    #     
    # Raises:
    #     MXApplicationException: If no parent ITEMORGINFO exists (orphan record)
    
    owner = mbo.getOwner()
    
    # Validate parent relationship - must be called from ITEMORGINFO
    if owner is None or owner.getName() != "ITEMORGINFO":
        raise MXApplicationException("item", "addstatus")
    
    # Populate history record from parent item org info
    # Flag 2 = NOACCESSCHECK
    mbo.setValue("tmg_itemnum", owner.getString("itemnum"), MboConstants.NOACCESSCHECK)
    mbo.setValue("itemsetid", owner.getString("itemsetid"), MboConstants.NOACCESSCHECK)
    mbo.setValue("status", owner.getString("status"), MboConstants.NOACCESSCHECK)
    mbo.setValue("orgid", owner.getString("orgid"), MboConstants.NOACCESSCHECK)
    
    # Set change tracking fields
    mbo.setValue("tmg_changedate", MXServer.getMXServer().getDate(), MboConstants.NOACCESSCHECK)
    mbo.setValue("tmg_changeby", mbo.getUserInfo().getUserName(), MboConstants.NOACCESSCHECK)
    
    # Set memo with organization context
    orgid = owner.getString("orgid")
    memo = "Item added to " + orgid + " Organization"
    mbo.setValue("tmg_memo", memo, MboConstants.NOACCESSCHECK)
    
    logger.debug(className + ": Created status history record for item " + 
                 owner.getString("itemnum") + " in org " + orgid + 
                 ", status: " + owner.getString("status"))

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Create and populate the item org status history record
    set_history_data(mbo)
    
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
    "autoscript": "ITEMORGSTATUS.OBJ.ADD",
    "description": "Create item org status history record (SC-6.15 Item Org Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "ITEMORGSTATUS_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Create status history when item org status changes",
        "objectName": "TMG_ITEMORGSTATUS",
        "save": True,
        "add": True,
        "update": False,
        "delete": False,
        "afterSave": True
    }]
}
