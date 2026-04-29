################################################################################
# Script:
# Object Launch Point - CAN DELETE
#
# Launch Point: FEGRELATE.OBJ.CANDELETE
# Object: TMG_FEGRELATE
#
# Author: Converted from Java MBO TMG_FegRelate
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_FegRelate.java canDelete() method
#                                         ALM 3819: FEG relationship deletion validation
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: FEG Management
#
################################################################################
#
# DESCRIPTION:
#   Validates that FEG relationship records can only be deleted when not in
#   ACTIVE status. Prevents deletion of active relationships.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - ACTIVE relationships cannot be deleted (preserve operational data)
#   - INACTIVE/DRAFT relationships can be deleted
#   - Enforces data integrity for FEG relationship management
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_FegRelate.canDelete()
#   Original: Java MBO canDelete() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGRELATE")
className = "fegrelate.obj.candelete"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Validating FEG relationship deletion")
    
    # Get current status
    current_status = mbo.getString("TMG_STATUS")
    
    # Prevent deletion if status is ACTIVE
    if current_status == "ACTIVE":
        error_msg = "Cannot delete ACTIVE FEG relationship. Inactivate the relationship first."
        logger.error(className + ": " + error_msg)
        service.error("TMG_FEGRELATE", "cannotDeleteActive", [current_status])
    
    logger.debug(className + ": FEG relationship deletion validated - Status: " + current_status)

except Exception as e:
    logger.error(className + ": Error during FEG relationship deletion validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGRELATE.OBJ.CANDELETE",
    "description": "TMG_FEGRELATE canDelete - Prevent deletion of ACTIVE relationships (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGRELATE_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate non-ACTIVE status before allowing deletion",
            "objectName": "TMG_FEGRELATE",
            "save": True,
            "add": False,
            "update": False,
            "delete": True,
            "beforeSave": True
        }
    ]
}
