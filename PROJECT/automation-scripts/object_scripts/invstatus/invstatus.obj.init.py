################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: INVSTATUS.OBJ.INIT
# Object: TMG_INVSTATUS
#
# Author: Converted from Java MBO TMG_InvStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_InvStatus.java init()
#                                         SC-6.15: Inventory Status Extension - Make record read-only
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory / Item Management
#
################################################################################
#
# DESCRIPTION:
#   Makes the TMG_INVSTATUS record read-only by setting the appropriate flag.
#   Inventory status records are historical tracking records and should not be
#   modified after creation. All status changes create new history records.
#
# BUSINESS REQUIREMENTS (SC-6.15 Inventory Status Extension):
#   - Inventory status history records must be read-only to preserve audit trail
#   - Status changes are tracked by creating new records, not modifying existing
#   - Maintains data integrity for status change history at location level
#
# CONVERTED FROM: tmg.plus.app.inventory.TMG_InvStatus.init()
#   Original: Java MBO init() method
#   Related: Similar pattern to TMG_ItemStatus
#
################################################################################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_INVSTATUS")
className = "invstatus.obj.init"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Make the entire record read-only to preserve history
    # READONLY flag prevents modification of historical inventory status records
    mbo.setFlag(MboConstants.READONLY, True)
    
    logger.debug(className + ": Set TMG_INVSTATUS record to read-only")
    
except Exception as e:
    logger.error(className + ": Error setting record to read-only", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INVSTATUS.OBJ.INIT",
    "description": "Make TMG_INVSTATUS record read-only (SC-6.15 Inventory Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "INVSTATUS_OBJ_INIT",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Make inventory status history record read-only on initialization",
        "objectName": "TMG_INVSTATUS",
        "initializeValue": True
    }]
}
