################
# Script: Purchase Requisition Line Reference Work Order Action
# Object/Field: PRLINE.REFWO
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: prline.refwo.action.py
#
# Conversion: Converted from TMG_FldPurRefWO.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurRefWO.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Transfers TMG_ISSUELOGIC value from Work Order to PR Line when work order is referenced.
#
# PWC Business Context:
#   - Business Area: Purchasing - Work Order Reference
#   - Module: Purchase Requisition Line WO Integration
#   - Purpose: Synchronizes issue logic from work order to PR line
#   - When PR line references a work order, copies TMG_ISSUELOGIC field
#   - Ensures consistent materials handling logic between WO and PR
#   - Maintains data consistency for work order-related purchases
#
# Business Logic:
# - ACTION event: When REFWO (reference work order) is set:
#   * Retrieves referenced work order MBO
#   * Gets TMG_ISSUELOGIC value from work order
#   * Sets TMG_ISSUELOGIC on PR line to match WO value
#   * Ensures materials handling consistency
# - Only executes when valid work order is referenced
# - Handles null/empty references gracefully
#
# PWC Recommendation:
# - Complexity: Medium (54 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.PRLINE.REFWO
#
# Launch Points: 1
# - SCPRLINEREFWO_ACTION (PRLINE.REFWO, ACTION event)
#
# Dependencies:
# - PRLINE: TMG_ISSUELOGIC field
# - WORKORDER: TMG_ISSUELOGIC source field
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################################################################################

from psdi.mbo import MboConstants

def set_sc_issue_logic():
    # Transfers TMG_ISSUELOGIC from referenced work order to PR line
    # 
    # Business Logic:
    # - Gets referenced work order number
    # - Retrieves work order MBO
    # - Copies TMG_ISSUELOGIC value to PR line
    # - Ensures consistent materials handling logic
    
    try:
        pr_line = mbo
        ref_wo = pr_line.getString("REFWO")
        
        if not ref_wo or pr_line.isNull("REFWO"):
            # No work order referenced - no action needed
            return
        
        # Get work order MBO
        wo_set = pr_line.getMboSet("WORKORDER")
        if wo_set and not wo_set.isEmpty():
            work_order = wo_set.getMbo(0)
            
            if work_order and not work_order.isNull("TMG_ISSUELOGIC"):
                # Get TMG_ISSUELOGIC from work order
                tmg_issue_logic = work_order.getString("TMG_ISSUELOGIC")
                
                # Set TMG_ISSUELOGIC on PR line
                pr_line.setValue("TMG_ISSUELOGIC", tmg_issue_logic, MboConstants.NOACCESSCHECK)
        
    except Exception as e:
        service.log_error(f"Error setting TMG_ISSUELOGIC from work order: {str(e)}")
        raise

# Main script execution
try:
    # ACTION event - set TMG_ISSUELOGIC from referenced work order
    set_sc_issue_logic()
    
except Exception as e:
    service.log_error(f"Error in PR line reference WO handler: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "prline.refwo.action",
    "description": "Transfers TMG_ISSUELOGIC from referenced work order to PR line",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRLINEREFWO_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PRLINE",
            "attributeName": "REFWO",
            "event": "ACTION",
            "condition": "",
            "description": "Sets TMG_ISSUELOGIC on PR line from referenced work order"
        }
    ]
}
