# ============================================================================
# Script: tsaddr.obj.init.py
# Object: TMG_TSADDR
# Launch Point: Object (INIT)
# 
# Description:
# Initialize timesheet address with field-level security and qty/fixedamt logic
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TsAddr.java
# Method: init()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSADDR_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSADDR
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: TMG_TSADDR.OBJ.INIT
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       ALM 4467: Fixed CLR filtering data problems
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSADDR")
className = "tsaddr.obj.init"


def initialize_tsaddr():
    # Initialize timesheet address with field-level security.
    #
    # Business Rules:
    # - If multiplier is 0 or null: lock qty, unlock fixedamt
    # - If multiplier has value: unlock qty, lock fixedamt
    # - Lock fields when grandparent TS status is not NEW or EDIT
    # - Fields locked: addrtype, qty, fixedamt
    #
    # ALM References:
    # - ALM 4467: Correct CLR filtering data problems
    
    logger.debug(className + ": Initializing timesheet address")
    
    try:
        # Check multiplier to determine which field is editable
        multiplier = mbo.getDouble("TMG_MULTIPLIER")
        
        if multiplier == 0 or mbo.isNull("TMG_MULTIPLIER"):
            mbo.getMboValue("TMG_QTY").setReadOnly(True)
            mbo.getMboValue("TMG_FIXEDAMT").setReadOnly(False)
            logger.debug(className + ": Multiplier 0/null - qty locked, fixedamt unlocked")
        else:
            mbo.getMboValue("TMG_QTY").setReadOnly(False)
            mbo.getMboValue("TMG_FIXEDAMT").setReadOnly(True)
            logger.debug(className + ": Multiplier set - qty unlocked, fixedamt locked")
        
        # Lock fields if grandparent (TS) status is not NEW or EDIT
        owner = mbo.getOwner()  # TMG_TSLINELAB
        if owner is not None:
            grandparent = owner.getOwner()  # TMG_TS
            if grandparent is not None:
                ts_status = grandparent.getString("TMG_STATUS")
                if ts_status not in ["NEW", "EDIT"]:
                    lock_fields = ["TMG_ADDRTYPE", "TMG_QTY", "TMG_FIXEDAMT"]
                    mbo.setFieldFlag(lock_fields, "READONLY", True)
                    logger.debug(className + ": Locked fields for TS status: " + ts_status)
    
    except Exception as e:
        logger.error(className + ": Error initializing timesheet address", e)
        raise


try:
    initialize_tsaddr()
except Exception as e:
    logger.error(className + ": Error in init script", e)
    raise


scriptConfig = {
    "autoscript": "TMG_TSADDR.OBJ.INIT",
    "description": "Initialize timesheet address with field-level security (ALM 4467)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSADDR_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set field security and qty/fixedamt logic",
            "objectName": "TMG_TSADDR",
            "initializeValue": True
        }
    ]
}
