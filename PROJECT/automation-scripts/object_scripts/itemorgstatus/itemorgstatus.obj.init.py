################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: ITEMORGSTATUS.OBJ.INIT
# Object: TMG_ITEMORGSTATUS
#
# Author: Converted from Java MBO TMG_ItemOrgStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_ItemOrgStatus.java init()
#                                         SC-6.15: Item Org Status Extension - Make record read-only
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
#   Makes the TMG_ITEMORGSTATUS record read-only by setting the appropriate flag.
#   Item organization status records are historical tracking records and should
#   not be modified after creation. All status changes create new history records.
#
# BUSINESS REQUIREMENTS (SC-6.15 Item Org Status Extension):
#   - Item org status history records must be read-only to preserve audit trail
#   - Status changes are tracked by creating new records, not modifying existing
#   - Maintains data integrity for status change history at organization level
#
# CONVERTED FROM: tmg.plus.app.item.TMG_ItemOrgStatus.init()
#   Original: Java MBO init() method
#   Related: Similar pattern to TMG_ItemStatus and TMG_InvStatus
#
################################################################################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_ITEMORGSTATUS")
className = "itemorgstatus.obj.init"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Make the entire record read-only to preserve history
    # READONLY flag prevents modification of historical item org status records
    mbo.setFlag(MboConstants.READONLY, True)
    
    logger.debug(className + ": Set TMG_ITEMORGSTATUS record to read-only")
    
except Exception as e:
    logger.error(className + ": Error setting record to read-only", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "ITEMORGSTATUS.OBJ.INIT",
    "description": "Make TMG_ITEMORGSTATUS record read-only (SC-6.15 Item Org Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "ITEMORGSTATUS_OBJ_INIT",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Make item org status history record read-only on initialization",
        "objectName": "TMG_ITEMORGSTATUS",
        "initializeValue": True
    }]
}
