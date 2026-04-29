# ============================================================================
# Script: mrline.obj.init.py
# Object: MRLINE
# Launch Point: Object (INIT)
# 
# Description:
# Initialize MR line with cost/unit field editability based on contract reference
#
# Converted From:
# Java Class: tmg.app.mr.TMG_MRLine.java
# Method: init()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Material Requisition/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: MRLINE_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: MRLINE
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: MRLINE.OBJ.INIT
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       CC4932686-1: Contract reference field editability
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.MRLINE")
className = "mrline.obj.init"


def initialize_mrline():
    # Initialize MR line field editability.
    #
    # Business Rules (CC4932686-1):
    # - If contract reference exists: unlock unitcost, linecost, orderunit
    # - If orderunit is "DOLLARS": set unitcost to 1.0
    #
    # CC References:
    # - CC4932686-1: Contract-based MR line cost editability
    
    logger.debug(className + ": Initializing MR line")
    
    try:
        # Check if contract reference exists
        contract_ref = mbo.getString("contractrefid")
        
        if contract_ref and len(contract_ref) > 0:
            # Unlock cost fields for contract-based MR lines
            mbo.setFieldFlag("unitcost", "READONLY", False)
            mbo.setFieldFlag("linecost", "READONLY", False)
            mbo.setFieldFlag("orderunit", "READONLY", False)
            logger.debug(className + ": Unlocked cost fields for contract ref: " + contract_ref)
        
        # Special handling for DOLLARS order unit
        order_unit = mbo.getString("orderunit")
        if order_unit and order_unit.upper() == "DOLLARS":
            mbo.setValue("unitcost", 1.0, "NOACCESSCHECK")
            logger.debug(className + ": Set unitcost to 1.0 for DOLLARS order unit")
    
    except Exception as e:
        logger.error(className + ": Error initializing MR line", e)
        raise


try:
    initialize_mrline()
except Exception as e:
    logger.error(className + ": Error in init script", e)
    raise


scriptConfig = {
    "autoscript": "MRLINE.OBJ.INIT",
    "description": "Initialize MR line field editability for contract references (CC4932686-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Unlock cost fields when contract reference exists",
            "objectName": "MRLINE",
            "initializeValue": True
        }
    ]
}
