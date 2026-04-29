# ============================================================================
# Script: plusserviceitem.obj.add.py
# Object: TMG_PLUSSERVICEITEM
# Launch Point: Object (ADD)
# 
# Description:
# Initialize new service item with defaults from parent class
# Sets item type to STDSERVICE, prorate to false, inspection required to true
#
# Converted From:
# Java Class: tmg.plus.app.serviceitem.TMG_PlusServiceItem.java
# Method: add()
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
className = "plusserviceitem.obj.add"


def initialize_service_item():
    # Initialize new service item with defaults
    #
    # Business Rules (SC-6.15_Item_Status Extension):
    # - Set ITEMTYPE to STDSERVICE
    # - Set PRORATE to false (do not prorate)
    # - Set INSPECTIONREQUIRED to true (inspection required)
    # - All fields set with flag 2 (NOVALIDATION_AND_NOACTION)
    
    logger.debug(className + ": Initializing new service item")
    
    # Call parent class add() first
    mbo.setValue("ITEMTYPE", mbo.getTranslator().toExternalDefaultValue("ITEMTYPE", "STDSERVICE", mbo), 2L)
    logger.debug(className + ": Set ITEMTYPE to STDSERVICE")
    
    # Set PRORATE flag to false
    mbo.setValue("PRORATE", False, 2)
    logger.debug(className + ": Set PRORATE to false")
    
    # Set INSPECTIONREQUIRED to true
    mbo.setValue("INSPECTIONREQUIRED", True, 2)
    logger.debug(className + ": Set INSPECTIONREQUIRED to true")
    
    logger.debug(className + ": Service item initialized with defaults")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_service_item()
    logger.debug(className + ": Service item initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing service item: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSSERVICEITEM.OBJ.ADD",
    "description": "Initialize service item with type and inspection defaults (SC-6.15_Item_Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSSERVICEITEM_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add: Initialize service item with defaults",
            "objectName": "TMG_PLUSSERVICEITEM",
            "init": True,
            "add": True,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
