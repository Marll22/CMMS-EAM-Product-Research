# ============================================================================
# Script: pluswo.obj.add.py
# Object: TMG_PLUSWO
# Launch Point: Object (ADD)
# 
# Description:
# Initialize new work order with defaults based on work type
# Sets TMG_UNITCOND to ONLINE for non-CMT work types
# Sets status to CT-NEW for CMT work orders with ORG1 org
#
# Converted From:
# Java Class: tmg.plus.app.workorder.TMG_PlusWO.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Work Order Management
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       Multiple PPM/ALM references
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSWO")
className = "pluswo.obj.add"


def initialize_work_order_on_add():
    # Initialize new work order with defaults
    #
    # Business Rules:
    # - Non-CMT work types: Set TMG_UNITCOND = ONLINE
    # - CMT work type with ORG1 org: Set status = CT-NEW
    # - Uses NOACCESSCHECK flag to bypass validation
    
    logger.debug(className + ": Initializing new work order")
    
    # Get the WORKTYPE from the form/parent context
    worktype_mbo = mbo.getMboValue("WORKTYPE").getMbo()
    
    if worktype_mbo is not None:
        work = worktype_mbo.getString("WORKTYPE")
        orgid = worktype_mbo.getString("orgid")
        
        logger.debug(className + ": Work type = " + work + ", Organization = " + orgid)
        
        # Check if CMT work type
        if work.upper() != "CMT":
            # Non-CMT: Set unit condition to ONLINE
            mbo.setValue("TMG_UNITCOND", "ONLINE", MboConstants.NOACCESSCHECK)
            logger.debug(className + ": Set TMG_UNITCOND to ONLINE for non-CMT work type")
        else:
            # CMT work type: Check if ORG1 organization
            if orgid.upper() == "ORG1":
                mbo.setValue("status", "CT-NEW", MboConstants.NOACCESSCHECK)
                logger.debug(className + ": Set status to CT-NEW for CMT/ORG1 work order")
    
    logger.debug(className + ": Work order defaults initialized")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_work_order_on_add()
    logger.debug(className + ": Work order add initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing work order on add: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSWO.OBJ.ADD",
    "description": "Initialize new work order with defaults based on work type and organization",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSWO_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add: Initialize work order with defaults",
            "objectName": "TMG_PLUSWO",
            "init": False,
            "add": True,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
