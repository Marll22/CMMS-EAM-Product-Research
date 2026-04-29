################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: TMG_SYSTEMS.OBJ.INIT
# Object: TMG_SYSTEMS
#
# Author: Converted from Java MBO TMG_Systems
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_Systems.java init()
#                                         IN-D09: Make TMG_SYSTEM field read-only
#                                         after initial creation
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Asset/System Management
#
################################################################################
#
# DESCRIPTION:
#   Controls the editability of the TMG_SYSTEM field during record initialization.
#   Makes the field read-only for existing records to prevent modification of the
#   system identifier after creation, but allows editing for new records.
#
# BUSINESS REQUIREMENTS (IN-D09: System/Subsystem/Assembly Management):
#   - Allow TMG_SYSTEM field editing for new records only
#   - Make TMG_SYSTEM field read-only for existing records
#   - Prevent modification of system identifier after initial creation
#   - Maintain system hierarchy integrity by locking system codes
#
# CONVERTED FROM: tmg.plus.app.system.TMG_Systems.init()
#   Original: Java MBO init() method
#   RICE ID: IN-D09 - System Management Module
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_SYSTEMS")
className = "systems.obj.init"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Check if this is a new record (to be added) or existing record
    if not mbo.toBeAdded():
        # Existing record - make TMG_SYSTEM field read-only
        mbo.setFieldFlag("TMG_SYSTEM", 7, True)  # Flag 7 = READONLY
        logger.debug(className + ": Set TMG_SYSTEM field to read-only for existing record")
    else:
        # New record - allow TMG_SYSTEM field to be edited
        mbo.setFieldFlag("TMG_SYSTEM", 7, False)  # Flag 7 = READONLY
        logger.debug(className + ": Set TMG_SYSTEM field to editable for new record")
    
    logger.debug(className + ": Successfully initialized TMG_SYSTEMS field flags")
    
except Exception as e:
    logger.error(className + ": Error initializing TMG_SYSTEMS field flags", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_SYSTEMS.OBJ.INIT",
    "description": "Initialize TMG_SYSTEMS - control TMG_SYSTEM field editability (IN-D09: System Management)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_SYSTEMS_OBJ_INIT",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Control TMG_SYSTEM field editability on initialization",
        "objectName": "TMG_SYSTEMS",
        "initializeValue": True
    }]
}
