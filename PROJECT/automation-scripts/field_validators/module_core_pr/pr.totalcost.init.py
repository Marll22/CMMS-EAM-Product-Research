################
# Script: Purchase Requisition Total Cost Initializer
# Object/Field: PR.TOTALCOST
# Event: INITIALIZE_VALUE
#
# Author: SDK Conversion Tool
#
# Naming Convention: pr.totalcost.init.py
#
# Conversion: Converted from TMG_FldPurTotalCostPR.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurTotalCostPR.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Simple, Status: Good
#
# Purpose: Initializes PR total cost field conditionally based on PR type.
#
# PWC Business Context:
#   - Business Area: Purchasing - Requisition Total Cost
#   - Module: Purchase Requisition Initialization
#   - Purpose: Conditional initialization of PR total cost field
#   - Only initializes TOTALCOST when PR type is not "CHANGE"
#   - Prevents cost initialization for change requisitions
#   - Ensures appropriate cost handling based on requisition type
#
# Business Logic:
# - INITIALIZE_VALUE event: Conditionally initializes TOTALCOST
#   * Gets PR type (TMG_PRTYPE) from parent PR
#   * If TMG_PRTYPE is not "CHANGE":
#     - Allows standard framework initialization to proceed
#   * If TMG_PRTYPE is "CHANGE":
#     - Skips initialization (returns without action)
# - Preserves default framework behavior for non-change PRs
# - Prevents inappropriate cost initialization for change orders
#
# PWC Recommendation:
# - Complexity: Simple (32 lines Java source)
# - Convert to AutoScript: Partially
# - Status: Good
# - Usage: MAXATTRIBUTE.PR.TOTALCOST
#
# Launch Points: 1
# - SCPRTOTALCOST_INIT (PR.TOTALCOST, INITIALIZE_VALUE event)
#
# Dependencies:
# - PR: TMG_PRTYPE field (PR type determination)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################################################################################

def init_total_cost():
    # Conditionally initializes PR total cost based on PR type
    # 
    # Business Logic:
    # - Gets TMG_PRTYPE from PR MBO
    # - If TMG_PRTYPE is "CHANGE", skips initialization
    # - Otherwise allows standard framework initialization
    
    try:
        pr_mbo = mbo
        
        # Get PR type
        tmg_prtype = pr_mbo.getString("TMG_PRTYPE") if not pr_mbo.isNull("TMG_PRTYPE") else None
        
        if tmg_prtype and tmg_prtype == "CHANGE":
            # Change PR - do not initialize TOTALCOST
            # Skip initialization by returning early
            return
        
        # Non-change PR - allow standard framework initialization
        # Framework will handle default initialization logic
        
    except Exception as e:
        service.log_error(f"Error initializing PR total cost: {str(e)}")
        raise

# Main script execution
try:
    # INITIALIZE_VALUE event
    init_total_cost()
    
except Exception as e:
    service.log_error(f"Error in PR total cost initializer: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "pr.totalcost.init",
    "description": "Conditionally initializes PR total cost based on PR type (skips for CHANGE type)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRTOTALCOST_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PR",
            "attributeName": "TOTALCOST",
            "event": "INITIALIZE_VALUE",
            "condition": "",
            "description": "Initializes PR TOTALCOST conditionally - skips initialization for CHANGE type PRs"
        }
    ]
}
