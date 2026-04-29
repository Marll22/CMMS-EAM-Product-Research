# ============================================================================
# Script: tslinelab.obj.save.py
# Object: TMG_TSLINELAB
# Launch Point: Object (SAVE - beforeSave)
# 
# Description:
# Calculate labor line cost before save based on hours, rate, and address costs
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineLab.java
# Method: save(), modify()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINELAB_OBJ_SAVE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINELAB
#   Save - Add: Yes
#   Save - Update: Yes
#   Save - Delete: No
#   Before Save: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINELAB.OBJ.SAVE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       Cost calculation on save/modify
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSLINELAB")
className = "tslinelab.obj.save"


def calculate_line_cost():
    # Calculate labor line cost before save.
    #
    # Business Rules:
    # - Calculate line cost: (regular hours * rate) + address costs
    # - Formula: TMG_LINECOST = (TMG_REGULARHRS * TMG_RATE) + TMG_TOTADDRCOST
    # - Runs on both add and modify operations
    # - Updates line cost automatically before save
    #
    # Cost Components:
    # - TMG_REGULARHRS: Regular hours worked
    # - TMG_RATE: Labor rate
    # - TMG_TOTADDRCOST: Total address-related costs
    
    logger.debug(className + ": Calculating labor line cost")
    
    try:
        # Get cost components
        regular_hrs = mbo.getFloat("TMG_REGULARHRS")
        rate = mbo.getDouble("TMG_RATE")
        addr_cost = mbo.getDouble("TMG_TOTADDRCOST")
        
        # Calculate total line cost
        line_cost = (regular_hrs * rate) + addr_cost
        
        # Update line cost field
        mbo.setValue("TMG_LINECOST", line_cost, MboConstants.NOACCESSCHECK)
        
        logger.debug(className + ": Line cost calculated: " + str(line_cost) + 
                    " (Hours: " + str(regular_hrs) + 
                    ", Rate: " + str(rate) + 
                    ", Addr Cost: " + str(addr_cost) + ")")
    
    except Exception as e:
        logger.error(className + ": Error calculating line cost", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    calculate_line_cost()

except Exception as e:
    logger.error(className + ": Error in save script", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TSLINELAB.OBJ.SAVE",
    "description": "Calculate labor line cost before save (hours * rate + addr costs)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINELAB_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Calculate labor line cost on save/modify",
            "objectName": "TMG_TSLINELAB",
            "save": True,
            "add": True,        # Runs on new records
            "update": True,     # Runs on updates
            "delete": False,    # Does not run on deletes
            "beforeSave": True  # Runs before save operation
        }
    ]
}
