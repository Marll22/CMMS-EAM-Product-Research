################
# Script: Timesheet Line Lab Line Cost Field Action Handler
# Object/Field: TMG_TSLINELAB.TMG_LINECOST
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_linecost.action.py
#
# Conversion: Converted from TMG_FldLineCostLab.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldLineCostLab.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Calculate and update total timesheet cost from labor line costs and extra line costs
#
# Business Logic:
# - Extends MboValueAdapter for TMG_LINECOST field in TMG_TSLINELAB
# - ACTION: Calculates TMG_TOTALCOST on parent timesheet
#   * Gets parent TMG_TS (timesheet) MBO
#   * Queries TMG_TS_TSLINELAB set (labor lines)
#     - Resets QBE to clear any filters (ALM 3328, 4467)
#     - Sums TMG_LINECOST from all labor lines
#   * Queries TMG_TS_TSLINE set (extra lines)
#     - Resets QBE to clear any filters
#     - Sums TMG_LINECOST from all extra lines
#   * Sets TMG_TOTALCOST on grandparent (owner of timesheet)
#     - Total = labor line costs + extra line costs
#     - Uses NOACCESSCHECK flag
#   * Ensures accurate cost calculation even when filters are applied
#
# PWC Recommendation:
# - Complexity: Medium (131 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), cost calculation
# - Additional Comments: ALM 3328, 4257, 4467 - Fix filtering issues in cost calculation
#
# Launch Points: 1
# - SCLINECOST_LAB_ACTION (TMG_TSLINELAB.TMG_LINECOST, ACTION event)
#
# Dependencies: 
# - TMG_TSLINELAB table (timesheet line labor records)
# - TMG_TSLINEEXTRA table (timesheet line extra records)
# - TMG_TS parent (timesheet)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 11/12/2015                              ALM 4467 - Fix filtering data issues
# 07/15/2015  SS                          ALM 4257 - Fix total cost on modify/filtering extra
# 10/27/2014                              ALM 3328 - Fix cost calculation when user filters tslines
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_linecost.action")

try:
    # Get current timesheet line labor MBO
    curr_ts_line_mbo = mbo
    
    # Get parent TMG_TS (timesheet) MBO
    ts_mbo = curr_ts_line_mbo.getOwner()
    
    # Calculate total labor line cost
    curr_tot_line_cost = 0.0
    ts_line_lab_set = ts_mbo.getMboSet("TMG_TS_TSLINELAB")
    
    try:
        if not ts_line_lab_set.isEmpty() and ts_line_lab_set.getSize() != 0:
            # Reset QBE to ensure all records are included (not filtered)
            ts_line_lab_set.resetQbe()
            curr_tot_line_cost = ts_line_lab_set.sum("tmg_linecost")
            logger.debug("Labor line cost total: " + str(curr_tot_line_cost))
    finally:
        ts_line_lab_set.close()
    
    # Update total cost if timesheet number exists
    if not curr_ts_line_mbo.isNull("TMG_TSNUM"):
        # Calculate total extra line cost
        actual_tot_cost = 0.0
        ts_line_extra_set = ts_mbo.getMboSet("TMG_TS_TSLINE")
        
        try:
            if not ts_line_extra_set.isEmpty() and ts_line_extra_set.getSize() != 0:
                # Reset QBE to ensure all records are included
                ts_line_extra_set.resetQbe()
                actual_tot_cost = ts_line_extra_set.sum("tmg_linecost")
                logger.debug("Extra line cost total: " + str(actual_tot_cost))
        finally:
            ts_line_extra_set.close()
        
        # Set total cost on grandparent (owner of timesheet)
        if not getMboValue().isNull():
            total_cost = curr_tot_line_cost + actual_tot_cost
            curr_ts_line_mbo.getOwner().setValue("TMG_TOTALCOST", 
                                                 total_cost, 
                                                 MboConstants.NOACCESSCHECK)
            logger.info("Updated TMG_TOTALCOST: " + str(total_cost))
    
except Exception as e:
    logger.error("Error calculating line cost for labor: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_linecost.action",
    "description": "Line Cost Lab Action - Calculate total timesheet cost from labor and extra lines",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLINECOST_LAB_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_LINECOST",
            "description": "Calculate and update total cost from all labor and extra line costs",
            "runAction": True
        }
    ]
}
