# ============================================================================
# Script: mrline.obj.candelete.py
# Object: MRLINE
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Validate MR line can be deleted - check for non-cancelled PR references
#
# Converted From:
# Java Class: tmg.app.mr.TMG_MRLine.java
# Method: canDelete(), customCanDelete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Material Requisition/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: MRLINE_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: MRLINE
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: MRLINE.OBJ.CANDELETE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       Prevent deletion when PR docs exist
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.MRLINE")
className = "mrline.obj.candelete"


def validate_can_delete():
    # Validate MR line can be deleted.
    #
    # Business Rules:
    # - Check for related PR (Purchase Requisition) records
    # - If any PR with status != CAN exists, prevent deletion
    # - Throw exception: "Cannot delete requisition with purchase docs"
    
    logger.debug(className + ": Validating MR line deletion")
    
    try:
        can_delete = True
        
        # Check for related PR records
        pr_set = mbo.getMboSet("PR")
        
        if pr_set is not None and not pr_set.isEmpty():
            translator = mbo.getTranslator()
            
            # Check each PR record
            for i in range(pr_set.count()):
                pr_mbo = pr_set.getMbo(i)
                
                if pr_mbo is not None:
                    pr_status = pr_mbo.getString("status")
                    internal_status = translator.toInternalString("PRSTATUS", pr_status)
                    
                    # If any non-cancelled PR exists, cannot delete
                    if internal_status and internal_status.upper() != "CAN":
                        can_delete = False
                        logger.warn(className + ": Found non-cancelled PR with status: " + pr_status)
                        break
            
            pr_set.close()
        
        # Throw exception if cannot delete
        if not can_delete:
            from psdi.util import MXApplicationException
            raise MXApplicationException("mr", "cannotdeleterequisitionwithpurchdocs")
        
        logger.debug(className + ": MR line deletion allowed - no non-cancelled PRs found")
    
    except Exception as e:
        logger.error(className + ": Error validating delete", e)
        raise


try:
    validate_can_delete()
except Exception as e:
    logger.error(className + ": Error in canDelete script", e)
    raise


scriptConfig = {
    "autoscript": "MRLINE.OBJ.CANDELETE",
    "description": "Validate MR line can be deleted - check for non-cancelled PRs",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Prevent deletion when non-cancelled PR docs exist",
            "objectName": "MRLINE",
            "delete": True,
            "beforeDelete": True
        }
    ]
}
