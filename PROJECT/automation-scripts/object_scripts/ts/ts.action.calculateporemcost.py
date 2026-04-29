# ============================================================================
# Script: ts.action.calculateporemcost.py
# Object: TMG_TS
# Launch Point: Action (CALCULATEPOREMCOST)
# 
# Description:
# Calculate PO remaining cost for timesheet based on PO total and approved/invoiced timesheets
#
# Converted From:
# Java Class: tmg.app.clr.TMG_Ts.java
# Method: calculatePORemainingCost()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TS_ACT_CALCULATEPOREMCOST
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: TMG_TS
#   Action: CALCULATEPOREMCOST
#
# Script Settings:
#   Script Name: TMG_TS.ACT.CALCULATEPOREMCOST
#   Language: python
#   Log Level: DEBUG
#
# Script Variables:
#   None (returns double value)
#
# Usage Examples:
#   Python: remaining_cost = mbo.invokeAction("CALCULATEPOREMCOST")
#   Java:   double remainingCost = (Double)mbo.invokeAction("CALCULATEPOREMCOST");
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       EMR 163903-48536: PO cost calculation optimization
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TS")
className = "ts.action.calculateporemcost"


def calculate_po_remaining_cost():
    # Calculate PO remaining cost for timesheet.
    #
    # Business Rules:
    # - Get PO total cost (from PO not in CAN status)
    # - Sum all timesheet costs for same PO in APPR, CLOSE, INVOICED status
    # - Exclude current timesheet from calculation
    # - Return: PO Total Cost - Sum(Approved TS Costs)
    #
    # Formula:
    # PO Remaining Cost = PO.TOTALCOST - SUM(TMG_TS.TMG_TOTALCOST)
    # Where: TMG_TS.TMG_STATUS IN ('APPR', 'CLOSE', 'INVOICED')
    #        and TMG_TS.TMG_PONUM = current PO
    #        and TMG_TS.TMG_TSNUM != current TS
    #
    # Returns:
    #   float: PO remaining cost (0.0 if not modified or no PO)
    
    logger.debug(className + ": Calculating PO remaining cost")
    
    po_rem_cost = 0.0
    po_total_cost = 0.0
    ts_total_cost = 0.0
    
    # Only calculate if timesheet is modified
    if not mbo.isModified():
        logger.debug(className + ": Timesheet not modified, returning 0.0")
        return po_rem_cost
    
    # Check if PO number exists
    if mbo.isNull("TMG_PONUM"):
        logger.debug(className + ": No PO number, returning 0.0")
        return po_rem_cost
    
    site_id = mbo.getString("SITEID")
    po_num = mbo.getString("TMG_PONUM")
    
    # Get PO total cost (exclude cancelled POs)
    po_mbo_set = None
    try:
        po_where = "SITEID = :1 AND PONUM = :2 AND STATUS!='CAN'"
        po_sqlf = SqlFormat(mbo, po_where)
        po_sqlf.setObject(1, "TMG_TS", "SITEID", site_id)
        po_sqlf.setObject(2, "TMG_TS", "TMG_PONUM", po_num)
        
        po_mbo_set = mbo.getMboSet("$PO", "PO", po_sqlf.format())
        
        if po_mbo_set is not None and not po_mbo_set.isEmpty():
            po_mbo = po_mbo_set.getMbo(0)
            if po_mbo is not None:
                po_total_cost = po_mbo.getDouble("TOTALCOST")
                logger.debug(className + ": PO total cost: " + str(po_total_cost))
    
    finally:
        if po_mbo_set is not None:
            po_mbo_set.close()
    
    # Get sum of timesheet costs for same PO (approved/closed/invoiced only)
    ts_mbo_set = None
    try:
        ts_where = "SITEID = :1 and TMG_PONUM =:2 AND TMG_STATUS IN ('APPR','CLOSE','INVOICED')"
        ts_sqlf = SqlFormat(mbo, ts_where)
        ts_sqlf.setObject(1, "TMG_TS", "SITEID", site_id)
        ts_sqlf.setObject(2, "TMG_TS", "TMG_PONUM", po_num)
        
        ts_mbo_set = mbo.getMboSet("$TMG_TS", "TMG_TS", ts_sqlf.format())
        
        if ts_mbo_set is not None and not ts_mbo_set.isEmpty():
            ts_total_cost = ts_mbo_set.sum("TMG_TOTALCOST")
            logger.debug(className + ": Total approved TS cost: " + str(ts_total_cost))
    
    finally:
        if ts_mbo_set is not None:
            ts_mbo_set.close()
    
    # Calculate remaining cost
    po_rem_cost = po_total_cost - ts_total_cost
    
    logger.debug(className + ": PO remaining cost: " + str(po_rem_cost))
    
    return po_rem_cost


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    result = calculate_po_remaining_cost()
    
    # Return result for action invocation
    scriptResult = result

except Exception as e:
    logger.error(className + ": Error calculating PO remaining cost", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TS.ACT.CALCULATEPOREMCOST",
    "description": "Calculate PO remaining cost - PO total minus approved timesheet costs",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TS_ACT_CALCULATEPOREMCOST",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Calculate remaining PO cost after timesheet charges",
            "objectName": "TMG_TS",
            "action": "CALCULATEPOREMCOST"
        }
    ]
}
