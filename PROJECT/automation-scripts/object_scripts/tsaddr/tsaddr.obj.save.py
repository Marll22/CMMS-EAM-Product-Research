# ============================================================================
# Script: tsaddr.obj.save.py
# Object: TMG_TSADDR
# Launch Point: Object (SAVE - beforeSave)
# 
# Description:
# Calculate address adder cost based on qty, multiplier, rate, and fixed amount
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TsAddr.java
# Method: save(), modify(), calculateAdderCost()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSADDR_OBJ_SAVE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSADDR
#   Save - Add: Yes
#   Save - Update: Yes
#   Save - Delete: No
#   Before Save: Yes
#
# Script Settings:
#   Script Name: TMG_TSADDR.OBJ.SAVE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       PPM 31782: Timesheet adder costs accuracy
#                       CC 5266303-1: Duplicate functionality
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSADDR")
className = "tsaddr.obj.save"


def calculate_adder_cost():
    # Calculate address adder cost before save.
    #
    # Business Rules (PPM 31782):
    # - Formula: ADDERCOST = (qty * multiplier * rate) + (fixedamt * qty)
    # - Rate comes from parent labor line
    # - If rate is null, set adder cost to 0
    # - Update parent labor line's TMG_TOTADDRCOST and TMG_LINECOST
    #
    # Cost Components:
    # - TMG_QTY: Quantity
    # - TMG_MULTIPLIER: Multiplier factor
    # - TMG_FIXEDAMT: Fixed amount per unit
    # - TMG_RATE: Labor rate (from parent)
    #
    # TR/PPM References:
    # - PPM 31782: Timesheet adder costs are not always accurate
    # - CC 5266303-1: Duplicate functionality
    
    logger.debug(className + ": Calculating adder cost")
    
    try:
        # Ensure tslinenum and tsnum are set (TR011546 fix)
        if mbo.getMboValue("TMG_TSLINENUM").getString() == "":
            owner = mbo.getOwner()
            if owner is not None:
                mbo.setValue("TMG_TSLINENUM", owner.getString("TMG_TSLINENUM"))
                mbo.setValue("TMG_TSNUM", owner.getString("TMG_TSNUM"))
        
        # Calculate adder cost if addrtype is set
        if not mbo.toBeDeleted() and not mbo.isNull("TMG_ADDRTYPE"):
            quantity = mbo.getFloat("TMG_QTY")
            multiplier = mbo.getDouble("TMG_MULTIPLIER")
            fixedamt = mbo.getDouble("TMG_FIXEDAMT")
            
            # Get parent labor line
            owner = mbo.getOwner()
            if owner is not None:
                if not owner.isNull("TMG_RATE"):
                    rate = owner.getDouble("TMG_RATE")
                    
                    # Calculate: (qty * multiplier * rate) + (fixedamt * qty)
                    adder_cost = (quantity * multiplier * rate) + (fixedamt * quantity)
                    
                    mbo.setValue("TMG_ADDERCOST", adder_cost, 2)
                    
                    logger.debug(className + ": Adder cost calculated: " + str(adder_cost) +
                                " (Qty: " + str(quantity) +
                                ", Mult: " + str(multiplier) +
                                ", Rate: " + str(rate) +
                                ", Fixed: " + str(fixedamt) + ")")
                else:
                    mbo.setValue("TMG_ADDERCOST", 0.0, 2)
                    logger.debug(className + ": Rate is null, adder cost set to 0")
    
    except Exception as e:
        logger.error(className + ": Error calculating adder cost", e)
        raise


try:
    calculate_adder_cost()
except Exception as e:
    logger.error(className + ": Error in save script", e)
    raise


scriptConfig = {
    "autoscript": "TMG_TSADDR.OBJ.SAVE",
    "description": "Calculate address adder cost (PPM 31782)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSADDR_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Calculate adder cost: (qty*mult*rate)+(fixed*qty)",
            "objectName": "TMG_TSADDR",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
