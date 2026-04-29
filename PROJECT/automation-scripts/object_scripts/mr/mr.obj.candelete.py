################################################################################
# Script:
# Object Launch Point - CANDELETE (Before Delete Validation)
#
# Launch Point: MR.OBJ.CANDELETE
# Object: MR
#
# Author: Converted from Java MBO TMG_MR
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_MR.java canDelete/customCanDelete
#                                         Validates MR can be deleted based on PR status
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Material Requisition
#
################################################################################
#
# DESCRIPTION:
#   Validates that Material Requisition can be deleted by checking associated
#   Purchase Requisitions (PR) status. Prevents deletion if non-cancelled PRs exist.
#
# BUSINESS REQUIREMENTS:
#   - Check all associated PR records
#   - Allow deletion only if all PRs are cancelled (status = "CAN")
#   - Throw error if any active PRs exist
#   - Prevent orphaned PR records
#
# CONVERTED FROM: tmg.app.mr.TMG_MR.customCanDelete()
#   Original: Java MBO canDelete() and customCanDelete() methods
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.MR")
className = "mr.obj.candelete"


def validate_mr_deletion():
    # Validate that MR can be deleted by checking PR status.
    #
    # Business Rules:
    # - MR cannot be deleted if associated PRs exist with non-cancelled status
    # - All PRs must be in CAN (cancelled) status for deletion to proceed
    # - Prevents data integrity issues with purchase documents
    #
    # Raises:
    #   MXApplicationException: If deletion is not allowed
    
    logger.debug(className + ": Validating MR deletion")
    
    can_delete = True
    pr_set = None
    
    try:
        # Get associated Purchase Requisitions
        pr_set = mbo.getMboSet("PR")
        
        if not pr_set.isEmpty():
            # Check each PR status
            for i in range(pr_set.count()):
                pr = pr_set.getMbo(i)
                
                if pr is not None:
                    # Get translator for status values
                    translator = mbo.getTranslator()
                    
                    # Convert external status to internal value
                    pr_status = pr.getString("status")
                    internal_status = translator.toInternalString("PRSTATUS", pr_status)
                    
                    # Check if PR is not cancelled
                    if internal_status.upper() != "CAN":
                        can_delete = False
                        logger.warn(className + ": Cannot delete MR - PR " + 
                                   pr.getString("prnum") + " status is " + pr_status)
                        break
        
        # Throw error if deletion not allowed
        if not can_delete:
            raise MXApplicationException("mr", "cannotdeleterequisitionwithpurchdocs")
        
        logger.debug(className + ": MR deletion validation passed")
    
    finally:
        # Always close MboSet
        if pr_set is not None:
            pr_set.close()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    validate_mr_deletion()
    
except MXApplicationException as mxe:
    # Re-raise Maximo application exceptions
    logger.error(className + ": Validation failed - " + str(mxe))
    raise

except Exception as e:
    # Log and re-raise unexpected errors
    logger.error(className + ": Error validating MR deletion", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.OBJ.CANDELETE",
    "description": "MR delete validation - Checks PR status before allowing deletion",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate MR can be deleted based on PR status",
            "objectName": "MR",
            "delete": True,
            "beforeDelete": True
        }
    ]
}
