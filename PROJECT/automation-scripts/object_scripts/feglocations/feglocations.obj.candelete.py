################################################################################
# Script:
# Object Launch Point - CAN DELETE
#
# Launch Point: FEGLOCATIONS.OBJ.CANDELETE
# Object: TMG_FEGLOCATIONS
#
# Author: Converted from Java MBO TMG_FegLocations
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_FegLocations.java canDelete() method
#                                         ALM 3819: FEG Location status validation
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
#   Validates that FEG location records can only be deleted when in DRAFT status.
#   Prevents deletion of active or historical location data.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Only DRAFT status locations can be deleted
#   - ACTIVE locations cannot be deleted (preserve operational data)
#   - INACTIVE locations cannot be deleted (preserve historical data)
#   - Enforces data governance policies for location management
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_FegLocations.canDelete()
#   Original: Java MBO canDelete() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGLOCATIONS")
className = "feglocations.obj.candelete"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Validating FEG location deletion")
    
    # Get current status
    current_status = mbo.getString("TMG_STATUS")
    
    # Only allow deletion if status is DRAFT
    if current_status != "DRAFT":
        error_msg = "FEG Location can only be deleted when in DRAFT status. Current status: " + str(current_status)
        logger.error(className + ": " + error_msg)
        service.error("TMG_FEGLOCATIONS", "cannotDeleteNonDraft", [current_status])
    
    logger.debug(className + ": FEG location deletion validated - Status: " + current_status)

except Exception as e:
    logger.error(className + ": Error during FEG location deletion validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGLOCATIONS.OBJ.CANDELETE",
    "description": "TMG_FEGLOCATIONS canDelete - Validate DRAFT status before deletion (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGLOCATIONS_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Prevent deletion of non-DRAFT FEG locations",
            "objectName": "TMG_FEGLOCATIONS",
            "save": True,
            "add": False,
            "update": False,
            "delete": True,
            "beforeSave": True
        }
    ]
}
