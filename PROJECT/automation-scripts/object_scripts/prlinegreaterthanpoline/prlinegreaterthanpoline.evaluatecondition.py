################################################################################
# Script:
# Object Launch Point - Workflow Condition
#
# Launch Point: PRLINEGREATERTHANPOLINE.EVALUATECONDITION
# Object: PO (Custom Condition)
#
# Author: Converted from Java Custom Condition TMG_PRLineGreaterThanPOLine
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PRLineGreaterThanPOLine.java
#                                         ALM 3225: PO/PR cost validation
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: High
# - Status: Converted to Python automation script
# - Business Area: Purchasing
#
################################################################################
#
# DESCRIPTION:
#   Workflow condition that validates PO approval by ensuring that the total
#   cost of all PO lines does not exceed the total cost of associated PR/CPR lines.
#   This condition is used in the PO_PRECHK subprocess at node SUFFDLLR.
#
# BUSINESS REQUIREMENTS (ALM 3225):
#   - For each PO line, find the associated PR/CPR line
#   - Include other approved/closed PO lines that reference the same PR
#   - Accumulate total cost of all PR/CPR lines
#   - For DELETE type CPR lines, do not add cost (nullifies original PR cost)
#   - Accumulate total cost of all relevant PO lines
#   - Return True if PO total cost <= PR total cost
#   - Return False if PO exceeds PR authorization
#
# CONVERTED FROM: tmg.app.po.TMG_PRLineGreaterThanPOLine.evaluateCondition()
#   Original: Java CustomCondition class for workflow
#   TR: ALM 3225
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PO")
className = "prlinegreaterthanpoline.evaluatecondition"


def evaluate_condition():
    # Validates that PO cost does not exceed PR/CPR authorization.
    #
    # Returns:
    #     Boolean: True if PO total <= PR total (approval allowed)
    #              False if PO total > PR total (reject approval)
    #
    # Business Rules (ALM 3225):
    # - Collect all PO lines from the PO being approved
    # - For each PO line with a PR reference:
    #   * Get the associated PR line
    #   * Find other approved/closed POs referencing the same PR
    #   * Accumulate costs from all relevant PO lines and PR lines
    # - For CPR lines of type DELETE, cost is zero (nullifies original)
    # - Compare totals: PO cost must not exceed PR cost
    
    logger.info(className + ": Starting PO/PR cost validation")
    
    try:
        pr_total_cost = 0.0
        po_total_cost = 0.0
        pr_line_list = []
        po_line_list = []
        pr_nums_processed = []
        
        # Get all PO lines for this PO
        poline_set = mbo.getMboSet("POLINE")
        
        # Iterate through each PO line
        for i in range(poline_set.count()):
            poline = poline_set.getMbo(i)
            po_line_list.append(poline)
            
            # Check if this PO line has an associated PR
            if not poline.isNull("PRNUM"):
                pr_num = poline.getString("PRNUM")
                
                # Get the associated PR line
                tmg_prline_set = poline.getMboSet("TMG_PRLINE4COPIES")
                if tmg_prline_set.count() > 0:
                    prline = tmg_prline_set.getMbo(0)
                    pr_line_list.append(prline)
                    
                    # Check if we've already processed this PR
                    if pr_num not in pr_nums_processed:
                        pr_nums_processed.append(pr_num)
                        
                        # Get the PR object
                        pr_set = prline.getMboSet("PR")
                        if pr_set.count() > 0:
                            pr = pr_set.getMbo(0)
                            
                            # Find other approved/closed PO lines for this PR
                            other_poline_set = pr.getMboSet("POLINE")
                            
                            for j in range(other_poline_set.count()):
                                other_poline = other_poline_set.getMbo(j)
                                
                                # Only include if different PO and status is APPR or CLOSE
                                if other_poline.getString("PONUM") != mbo.getString("PONUM"):
                                    # Get the PO for this line
                                    po_rev_set = other_poline.getMboSet("POREV")
                                    if po_rev_set.count() > 0:
                                        other_po = po_rev_set.getMbo(0)
                                        internal_status = other_po.getInternalStatus()
                                        
                                        if internal_status in ["APPR", "CLOSE"]:
                                            po_line_list.append(other_poline)
                                            
                                            # Get the PR line for this other PO line
                                            other_sc_prline_set = other_poline.getMboSet("TMG_PRLINE4COPIES")
                                            if other_sc_prline_set.count() > 0:
                                                other_prline = other_sc_prline_set.getMbo(0)
                                                pr_line_list.append(other_prline)
        
        # Calculate total PR cost
        for prline in pr_line_list:
            # For DELETE type CPR lines, cost is zero (nullifies original PR)
            if prline.getString("TMG_CPRLINETYPE") == "DELETE":
                pr_cost = 0.0
            else:
                pr_cost = prline.getDouble("LINECOST")
            
            pr_total_cost += pr_cost
            logger.info(className + ": PR line cost: " + str(pr_cost) + " (type: " + str(prline.getString("TMG_CPRLINETYPE")) + ")")
        
        # Calculate total PO cost
        for poline in po_line_list:
            po_cost = poline.getDouble("LINECOST")
            po_total_cost += po_cost
            logger.info(className + ": PO line cost: " + str(po_cost))
        
        logger.info(className + ": Total PR cost: " + str(pr_total_cost))
        logger.info(className + ": Total PO cost: " + str(po_total_cost))
        
        # Validate: PO cost must not exceed PR cost
        is_valid = (po_total_cost <= pr_total_cost)
        
        if is_valid:
            logger.info(className + ": Validation PASSED - PO cost within PR authorization")
        else:
            logger.warn(className + ": Validation FAILED - PO cost exceeds PR authorization")
        
        return is_valid
        
    except Exception as e:
        logger.error(className + ": Error during PO/PR cost validation", e)
        # Return False on error to prevent approval
        return False


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

# Note: This is a workflow custom condition
# It's evaluated by the workflow engine to determine routing
# Return value determines whether the workflow proceeds

result = evaluate_condition()


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PRLINEGREATERTHANPOLINE.EVALUATECONDITION",
    "description": "Validate PO cost does not exceed PR authorization (ALM 3225)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO"
    # This is a workflow condition, not a standard object launch point
}
