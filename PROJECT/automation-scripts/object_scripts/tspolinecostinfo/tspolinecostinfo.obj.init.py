# ============================================================================
# Script: tspolinecostinfo.obj.init.py
# Object: TMG_TSPOLINECOSTINFO
# Launch Point: Object (INIT)
# 
# Description:
# Initialize TMG_TSPOLineCostInfo virtual MBO for CLR app
# Set read-only flag to prevent modifications to PO cost info
#
# Converted From:
# Java Class: tmg.app.clr.virtual.TMG_TSPOLineCostInfo.java
# Method: init()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       EMR 163903-48536: LRC timesheet invoice creation
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSPOLINECOSTINFO")
className = "tspolinecostinfo.obj.init"


def initialize_virtual_mbo():
    # Initialize TMG_TSPOLineCostInfo virtual MBO
    #
    # Business Rules (EMR 163903-48536):
    # - Set read-only flag to prevent modifications
    # - Virtual MBO displays PO cost information for CLR app
    # - Flag prevents accidental data entry into view-only fields
    
    logger.debug(className + ": Initializing TMG_TSPOLineCostInfo virtual MBO")
    
    # Set read-only flag on the MBO to prevent modifications
    mbo.setFlag("READONLY", True)
    logger.debug(className + ": Read-only flag set")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_virtual_mbo()
    logger.debug(className + ": Virtual MBO initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing virtual MBO: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TSPOLINECOSTINFO.OBJ.INIT",
    "description": "Initialize TMG_TSPOLineCostInfo virtual MBO - Set read-only flag for PO cost display (EMR 163903-48536)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSPOLINECOSTINFO_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize virtual MBO with read-only flag for PO cost display",
            "objectName": "TMG_TSPOLINECOSTINFO",
            "init": True,
            "add": False,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
