# ============================================================================
# Script: mrline.obj.add.py
# Object: MRLINE
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Add MR line with directreq flag set to false for CREATEDR app
#
# Converted From:
# Java Class: tmg.app.mr.TMG_MRLine.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Material Requisition/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: MRLINE_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: MRLINE
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: MRLINE.OBJ.ADD
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       CC4932686-1: Direct requisition flag logic
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.MRLINE")
className = "mrline.obj.add"


def add_mrline():
    # Add MR line with directreq flag logic.
    #
    # Business Rules (CC4932686-1):
    # - Set directreq to false when adding from CREATEDR app
    # - Only applies to non-RECURRING MR types
    #
    # CC References:
    # - CC4932686-1: Direct requisition flag logic
    
    logger.debug(className + ": Adding MR line")
    
    try:
        owner = mbo.getOwner()
        
        if owner is not None:
            # Get application context
            mbo_set = owner.getThisMboSet()
            app = mbo_set.getApp()
            
            if app and len(app) > 0:
                # Check MR type and application
                mr_type = owner.getString("TYPE")
                
                if mr_type and mr_type.upper() != "RECURRING" and app.upper() == "CREATEDR":
                    # Set directreq to false for CREATEDR app (non-recurring MRs)
                    mbo.setValue("directreq", False, "NOACCESSCHECK")
                    logger.debug(className + ": Set directreq=false for CREATEDR app, type: " + mr_type)
    
    except Exception as e:
        logger.error(className + ": Error adding MR line", e)
        raise


try:
    add_mrline()
except Exception as e:
    logger.error(className + ": Error in add script", e)
    raise


scriptConfig = {
    "autoscript": "MRLINE.OBJ.ADD",
    "description": "Add MR line with directreq flag logic (CC4932686-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set directreq=false for CREATEDR app on non-recurring MRs",
            "objectName": "MRLINE",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
