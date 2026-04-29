################
# Script: Timesheet Adder Cost Field Action Handler
# Object/Field: TMG_TSADDR.TMG_ADDERCOST
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tsaddr.tmg_addercost.action.py
#
# Conversion: Converted from TMG_FldAdderCost.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldAdderCost.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Calculate and update total adder cost when individual adder cost changes
#
# Business Logic:
# - Calculates total adder cost by summing TMG_ADDERCOST across all timesheet adder records
# - Updates parent record's TMG_TOTADDRCOST field with calculated total
# - Uses MboSet.sum() for efficient aggregation
# - Updates owner MBO with NOVALIDATION flag
# - Ensures accurate cost tracking for contractor labor reporting timesheet adders
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), cost calculation and aggregation
#
# Launch Points: 1
# - SCADDERCOST_ACTION (TMG_TSADDR.TMG_ADDERCOST, ACTION event)
#
# Dependencies: 
# - TMG_TSADDR table (timesheet adder records)
# - Parent MBO TMG_TOTADDRCOST field
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tsaddr.tmg_addercost.action")

try:
    # Get the current adder Mbo
    curr_mbo = mbo
    curr_mbo_set = curr_mbo.getThisMboSet()
    
    # Calculate total adder cost by summing all TMG_ADDERCOST values in the set
    total_addr_cost = curr_mbo_set.sum("TMG_ADDERCOST")
    
    # Update the owner (parent) MBO's TMG_TOTADDRCOST field
    owner_mbo = curr_mbo.getOwner()
    
    if owner_mbo is not None:
        owner_mbo.setValue("TMG_TOTADDRCOST", total_addr_cost, MboConstants.NOVALIDATION_AND_NOACTION)
        logger.debug("Total adder cost updated: " + str(total_addr_cost))
    else:
        logger.warn("No owner MBO found to update TMG_TOTADDRCOST")
    
except Exception as e:
    logger.error("Error in adder cost action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tsaddr.tmg_addercost.action",
    "description": "Adder Cost Action - Calculate and update total adder cost",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCADDERCOST_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSADDR",
            "attributeName": "TMG_ADDERCOST",
            "description": "Calculate total adder cost when individual adder cost changes",
            "runAction": True
        }
    ]
}
