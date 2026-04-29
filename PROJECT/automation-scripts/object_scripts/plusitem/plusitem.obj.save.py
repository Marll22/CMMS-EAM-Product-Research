################################################################################
# Script:
# Object Launch Point - BEFORE SAVE
#
# Launch Point: PLUSITEM.OBJ.SAVE
# Object: TMG_PLUSITEM
#
# Author: Converted from Java MBO TMG_PlusItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusItem.java save() method
#                                         Item status extension, ALM 886, PPM 32842
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Item Management
#
################################################################################
#
# DESCRIPTION:
#   Adds new items to all organizations in the same set and creates initial
#   status history records.
#
# BUSINESS REQUIREMENTS (ALM 886, PPM 32842):
#   - When item is added, create ITEMORGINFO for all organizations in set
#   - Set default item status from organization's TMG_DFLTITEMSTATUS
#   - Set default tax codes (TAX1-TAX5)
#   - Set category to STK for ITEM, NS for others
#   - Create initial status history record
#   - Post bulletin board message for organization processing
#
# CONVERTED FROM: tmg.plus.app.item.TMG_PlusItem.save(), addToOrganizations(), createHistoryRecord()
#   Original: Java MBO save() and helper methods
#   TR: ALM 886, PPM 32842
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSITEM")
className = "plusitem.obj.save"


def add_to_organizations():
    # Adds newly created item to all organizations within the same set.
    #
    # For each organization in the set:
    # - Create ITEMORGINFO record
    # - Set orgid
    # - Set default item status from organization
    # - Set default tax codes (TAX1-TAX5)
    # - Set category (STK for ITEM, NS for others)
    logger.debug(className + ": Adding item to all organizations in set")
    
    # Post bulletin board message for organization fetch optimization
    MXServer.getBulletinBoard().post("PLUSITEM-ALLORGS")
    
    organization_set = mbo.getMboSet("TMG_ORGANIZATION")
    item_org_info_set = mbo.getMboSet("ITEMORGINFO")
    
    logger.debug(className + ": Found " + str(organization_set.count()) + " organizations")
    
    for i in range(organization_set.count()):
        organization = organization_set.getMbo(i)
        if organization is None:
            break
        
        org_id = organization.getString("ORGID")
        logger.debug(className + ": Creating ITEMORGINFO for organization: " + org_id)
        
        # Create ITEMORGINFO record
        item_org_info = item_org_info_set.add()
        item_org_info.setValue("ORGID", org_id, MboConstants.NOACCESSCHECK)
        
        # Set default item status from organization
        default_status = organization.getString("TMG_DFLTITEMSTATUS")
        item_org_info.setValue("status", default_status, MboConstants.NOACCESSCHECK)
        
        # Set default tax codes
        item_org_info.setValue("TAX1CODE", "TAX1", MboConstants.NOACCESSCHECK)
        item_org_info.setValue("TAX2CODE", "TAX2", MboConstants.NOACCESSCHECK)
        item_org_info.setValue("TAX3CODE", "TAX3", MboConstants.NOACCESSCHECK)
        item_org_info.setValue("TAX4CODE", "TAX4", MboConstants.NOACCESSCHECK)
        item_org_info.setValue("TAX5CODE", "TAX5", MboConstants.NOACCESSCHECK)
        
        # Set category based on object name
        if mbo.getName().upper() == "ITEM":
            item_org_info.setValue("CATEGORY", "STK", MboConstants.NOACCESSCHECK)
        else:
            item_org_info.setValue("CATEGORY", "NS", MboConstants.NOACCESSCHECK)
    
    organization_set.close()
    item_org_info_set.close()
    
    logger.debug(className + ": Item added to all organizations")


def create_history_record():
    # Creates initial status history record for new items.
    #
    # Only creates history if:
    # - Record is being added (toBeAdded)
    # - Status history is empty
    logger.debug(className + ": Creating initial status history record")
    
    status_history = mbo.getStatusHistory()
    
    if status_history.isEmpty():
        logger.debug(className + ": Status history empty, adding initial record")
        status_history.add(MboConstants.NOACCESSCHECK)
    else:
        logger.debug(className + ": Status history already exists")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing item save")
    
    # Add item to all organizations if this is a new record
    if mbo.toBeAdded():
        add_to_organizations()
        create_history_record()
    
    logger.debug(className + ": Item save processing completed")

except Exception as e:
    logger.error(className + ": Error during item save", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSITEM.OBJ.SAVE",
    "description": "TMG_PLUSITEM beforeSave - Add to organizations and create history record (ALM 886/PPM 32842)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSITEM_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add new items to all organizations in set with default status and tax codes",
            "objectName": "TMG_PLUSITEM",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "beforeSave": True
        }
    ]
}
