# ============================================================================
# Script: plusserviceitem.obj.delete.py
# Object: TMG_PLUSSERVICEITEM
# Launch Point: Object (DELETE)
# 
# Description:
# Delete service item with cleanup of related vendor records
# Ensures all SRVINVVENDOR records are deleted before item deletion
#
# Converted From:
# Java Class: tmg.plus.app.serviceitem.TMG_PlusServiceItem.java
# Method: delete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory / Service Items
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       SC-6.15_Item_Status Extension
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSSERVICEITEM")
className = "plusserviceitem.obj.delete"


def delete_service_item():
    # Delete service item with related record cleanup
    #
    # Business Rules (SC-6.15_Item_Status Extension):
    # - Delete all related SRVINVVENDOR records first
    # - Then proceed with service item deletion
    # - Ensures referential integrity
    
    logger.debug(className + ": Deleting service item")
    
    # Get the SRVINVVENDOR related set
    srvvend = mbo.getMboSet("SRVINVVENDOR")
    
    # Delete all vendor records if any exist
    if srvvend is not None and not srvvend.isEmpty():
        logger.debug(className + ": Deleting " + str(srvvend.count()) + " service inventory vendor records")
        srvvend.deleteAll()
    
    # Proceed with service item deletion
    mbo.delete()
    logger.debug(className + ": Service item deleted successfully")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    delete_service_item()
    logger.debug(className + ": Service item deletion completed successfully")

except Exception as e:
    logger.error(className + ": Error deleting service item: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSSERVICEITEM.OBJ.DELETE",
    "description": "Delete service item with cleanup of vendor records (SC-6.15_Item_Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSSERVICEITEM_OBJ_DELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Delete: Remove service item and cleanup vendor records",
            "objectName": "TMG_PLUSSERVICEITEM",
            "init": False,
            "add": False,
            "update": False,
            "delete": True,
            "save": False,
            "afterSave": False
        }
    ]
}
