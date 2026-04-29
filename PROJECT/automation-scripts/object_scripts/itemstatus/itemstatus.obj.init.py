################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: ITEMSTATUS.OBJ.INIT
# Object: TMG_ITEMSTATUS
#
# Author: Converted from Java MBO TMG_ItemStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_ItemStatus.java init()
#                                         SC-6.15: Item Status Extension - Make record read-only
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
#   Makes the TMG_ITEMSTATUS record read-only by setting the appropriate flag.
#   Item status records are historical tracking records and should not be
#   modified after creation. All status changes create new history records.
#
# BUSINESS REQUIREMENTS (SC-6.15 Item Status Extension):
#   - Item status history records must be read-only to preserve audit trail
#   - Status changes are tracked by creating new records, not modifying existing
#   - Maintains data integrity for status change history
#
# CONVERTED FROM: tmg.plus.app.item.TMG_ItemStatus.init()
#   Original: Java MBO init() method
#   Related: mboReadOnly() helper method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_ITEMSTATUS")
className = "itemstatus.obj.init"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Make the entire record read-only to preserve history
    # setFlag(7L, true) sets the MBO to read-only mode
    # This prevents modification of historical status records
    mbo.setFlag(7, True)
    
    logger.debug(className + ": Set TMG_ITEMSTATUS record to read-only")
    
except Exception as e:
    logger.error(className + ": Error setting record to read-only", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "ITEMSTATUS.OBJ.INIT",
    "description": "Make TMG_ITEMSTATUS record read-only (SC-6.15 Item Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "ITEMSTATUS_OBJ_INIT",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Make item status history record read-only on initialization",
        "objectName": "TMG_ITEMSTATUS",
        "initializeValue": True
    }]
}
