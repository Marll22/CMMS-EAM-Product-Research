# ============================================================================
# Script: ts.action.calculatetotalcost.py
# Object: TMG_TS
# Launch Point: Action (CALCULATETOTALCOST)
# 
# Description:
# Calculate total cost from labor and extra line costs plus vendor assessed tax
#
# Converted From:
# Java Class: tmg.app.clr.TMG_Ts.java
# Method: calculateTotalCost()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TS_ACT_CALCULATETOTALCOST
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: TMG_TS
#   Action: CALCULATETOTALCOST
#
# Script Settings:
#   Script Name: TMG_TS.ACT.CALCULATETOTALCOST
#   Language: python
#   Log Level: DEBUG
#
# Usage Examples:
#   Python: mbo.invokeAction("CALCULATETOTALCOST")
#   Java:   mbo.invokeAction("CALCULATETOTALCOST");
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       CC5044982-11: Performance optimization
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TS")
className = "ts.action.calculatetotalcost"


def calculate_total_cost():
    # Calculate total cost from line costs.
    #
    # Business Rules:
    # - Sum all TMG_LINECOST from TMG_TSLINELAB (labor lines)
    # - Sum all TMG_LINECOST from TMG_TSLINE (extra lines)
    # - Add TMG_VENDOR_ASSESSED_TAX
    # - Set TMG_TOTALCOST field
    # - Skip deleted lines
    #
    # Formula:
    # TOTALCOST = SUM(labor line costs) + SUM(extra line costs) + vendor assessed tax
    
    logger.debug(className + ": Calculating total cost")
    
    total_labor_cost = 0.0
    total_extra_cost = 0.0
    
    # Calculate labor line costs
    tsline_lab_set = None
    try:
        tsline_lab_set = mbo.getMboSet("TMG_TS_TSLINELAB")
        
        if tsline_lab_set is not None and not tsline_lab_set.isEmpty():
            for i in range(tsline_lab_set.count()):
                lab_line = tsline_lab_set.getMbo(i)
                if lab_line is None:
                    break
                
                # Skip deleted lines
                if not lab_line.toBeDeleted():
                    line_cost = lab_line.getDouble("TMG_LINECOST")
                    total_labor_cost += line_cost
        
        logger.debug(className + ": Labor line cost total: " + str(total_labor_cost))
    
    finally:
        if tsline_lab_set is not None:
            tsline_lab_set.close()
    
    # Calculate extra line costs
    tsline_extra_set = None
    try:
        tsline_extra_set = mbo.getMboSet("TMG_TS_TSLINE")
        
        if tsline_extra_set is not None and not tsline_extra_set.isEmpty():
            for i in range(tsline_extra_set.count()):
                extra_line = tsline_extra_set.getMbo(i)
                if extra_line is None:
                    break
                
                # Skip deleted lines
                if not extra_line.toBeDeleted():
                    line_cost = extra_line.getDouble("TMG_LINECOST")
                    total_extra_cost += line_cost
        
        logger.debug(className + ": Extra line cost total: " + str(total_extra_cost))
    
    finally:
        if tsline_extra_set is not None:
            tsline_extra_set.close()
    
    # Get vendor assessed tax
    vendor_tax = mbo.getDouble("tmg_vendor_assessed_tax")
    
    # Calculate final total
    total_cost = total_labor_cost + total_extra_cost + vendor_tax
    
    # Set total cost field
    mbo.setValue("TMG_TOTALCOST", total_cost, "NOACCESSCHECK")
    
    logger.debug(className + ": Total cost calculated: " + str(total_cost) + 
                " (Labor: " + str(total_labor_cost) + 
                ", Extra: " + str(total_extra_cost) + 
                ", Tax: " + str(vendor_tax) + ")")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    calculate_total_cost()

except Exception as e:
    logger.error(className + ": Error calculating total cost", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TS.ACT.CALCULATETOTALCOST",
    "description": "Calculate timesheet total cost from line costs and vendor tax",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TS_ACT_CALCULATETOTALCOST",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Sum labor, extra line costs and vendor tax",
            "objectName": "TMG_TS",
            "action": "CALCULATETOTALCOST"
        }
    ]
}
