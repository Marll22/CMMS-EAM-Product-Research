################################################################################
# Script: pr.action.wfpofrompr.py
# Object: PR
# Action: WFPOFROMPR
#
# Author: Converted from Java TMG_WFPOFromPR
# Date: 2025-12-05
#
# DESCRIPTION:
#   Workflow action to create PO from PR, bypassing the CREATEPO dialog.
#   Called from workflow when PR is approved (status = APPR).
#
# BUSINESS REQUIREMENTS:
#   - TR4551: Fix for PO creation from PR workflow
#   - Workflow must automatically create PO when PR reaches APPR status
#   - Use PR description as PO description
#
# CONVERTED FROM: tmg.workflow.TMG_WFPOFromPR.applyCustomAction()
#   Original: Java workflow action class
#   History: Created 2008-08-27, Updated 2009-03-31 (TR4551)
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.workflow.action")
className = "pr.action.wfpofrompr"

# Constants
STATUS_APPROVED = "APPR"

try:
    logger.debug(className + ": Starting workflow PO creation from PR")
    
    # Get PR MBO (main object in workflow context)
    pr_mbo = mbo
    
    # Get PR status and description
    pr_status = pr_mbo.getString("STATUS")
    pr_description = pr_mbo.getString("DESCRIPTION")
    pr_num = pr_mbo.getString("PRNUM")
    
    logger.debug(className + ": PR=" + str(pr_num) + ", Status=" + pr_status)
    
    # Only proceed if PR is approved
    if pr_status != STATUS_APPROVED:
        logger.info(className + ": PR not approved (status=" + pr_status + "), skipping PO creation")
    else:
        # Create PO from PR using Maximo's built-in method
        logger.info(className + ": Creating PO from PR " + str(pr_num))
        
        # Call createPOsFromPR with null (no specific vendor) and PR description
        pr_mbo.createPOsFromPR(None, pr_description)
        
        logger.info(className + ": PO successfully created from PR " + str(pr_num))
    
except Exception as e:
    logger.error(className + ": Error creating PO from PR", e)
    raise

################################################################################
# SCRIPT CONFIGURATION
################################################################################
scriptConfig = {
    "autoscript": "PR.ACTION.WFPOFROMPR",
    "description": "Workflow action to create PO from approved PR",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO",
    "scriptLaunchPoints": [
        {
            "launchPointType": "ACTION",
            "objectName": "PR",
            "action": "WFPOFROMPR",
            "description": "Create PO from PR in workflow (bypasses CREATEPO dialog)"
        }
    ]
}
