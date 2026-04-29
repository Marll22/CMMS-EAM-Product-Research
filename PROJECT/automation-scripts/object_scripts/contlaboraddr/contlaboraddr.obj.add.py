# ============================================================================
# Script: contlaboraddr.obj.add.py
# Object: TMG_CONTLABORADDR
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Add contract labor address with contract number/revision from parent
#
# Converted From:
# Java Class: tmg.app.contract.labor.TMG_ContLaborAddr.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Labor Rate Contract
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_CONTLABORADDR_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTLABORADDR
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: TMG_CONTLABORADDR.OBJ.ADD
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       TR4859: Copy contract number/revision from parent
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_CONTLABORADDR")
className = "contlaboraddr.obj.add"


def add_contlaboraddr():
    # Add contract labor address.
    #
    # Business Rules (TR4859):
    # - Copy contract number from parent CONTRACT
    # - Copy revision number from parent CONTRACT
    # - Lock contract number and revision fields
    #
    # TR References:
    # - TR4859: Fixed field copy during add
    
    logger.debug(className + ": Adding contract labor address")
    
    try:
        owner = mbo.getOwner()
        
        if owner is not None and owner.isBasedOn("CONTRACT"):
            # Copy contract number and revision from parent
            contract_num = owner.getString("contractnum")
            revision_num = owner.getInt("revisionnum")
            
            mbo.setValue("tmg_contractnum", contract_num, MboConstants.NOVALIDATION)
            mbo.setValue("tmg_revisionnum", revision_num, MboConstants.NOVALIDATION)
            
            # Lock these fields
            mbo.setFieldFlag("tmg_contractnum", 7, True)
            mbo.setFieldFlag("tmg_revisionnum", 7, True)
            
            logger.debug(className + ": Set contract: " + contract_num + 
                        ", revision: " + str(revision_num))
    
    except Exception as e:
        logger.error(className + ": Error adding contract labor address", e)
        raise


try:
    add_contlaboraddr()
except Exception as e:
    logger.error(className + ": Error in add script", e)
    raise


scriptConfig = {
    "autoscript": "TMG_CONTLABORADDR.OBJ.ADD",
    "description": "Add contract labor address with contract info from parent (TR4859)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTLABORADDR_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Copy contract number/revision from parent CONTRACT",
            "objectName": "TMG_CONTLABORADDR",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
