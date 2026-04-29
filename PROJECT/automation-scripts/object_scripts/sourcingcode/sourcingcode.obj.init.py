################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: SOURCINGCODE.OBJ.INIT
# Object: TMG_SOURCINGCODE
#
# Author: Converted from Java MBO TMG_SourcingCode
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_SourcingCode.java init()
#                                         Make TMG_SOURCINGCODE field read-only after creation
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
#   Controls the read-only state of the TMG_SOURCINGCODE field based on whether
#   the record is being added or already exists. New records allow editing of
#   the sourcing code field, but existing records lock the field to prevent
#   changes that could affect existing inventory references.
#
# BUSINESS REQUIREMENTS:
#   - Allow TMG_SOURCINGCODE field to be editable when creating new records
#   - Lock TMG_SOURCINGCODE field as read-only for existing records
#   - Prevent modification of sourcing codes that are in use
#   - Maintain referential integrity with inventory records
#
# CONVERTED FROM: tmg.plus.app.item.TMG_SourcingCode.init()
#   Original: Java MBO init() method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_SOURCINGCODE")
className = "sourcingcode.obj.init"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Control TMG_SOURCINGCODE field editability based on add vs existing
    if not mbo.toBeAdded():
        # Existing record - lock the sourcing code field
        mbo.setFieldFlag("TMG_SOURCINGCODE", MboConstants.READONLY, True)
        logger.debug(className + ": Set TMG_SOURCINGCODE field to read-only for existing record")
    else:
        # New record - allow editing
        mbo.setFieldFlag("TMG_SOURCINGCODE", MboConstants.READONLY, False)
        logger.debug(className + ": Set TMG_SOURCINGCODE field to editable for new record")
    
except Exception as e:
    logger.error(className + ": Error setting field flags", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SOURCINGCODE.OBJ.INIT",
    "description": "Control TMG_SOURCINGCODE field editability based on record state",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "SOURCINGCODE_OBJ_INIT",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Make TMG_SOURCINGCODE field read-only for existing records",
        "objectName": "TMG_SOURCINGCODE",
        "initializeValue": True
    }]
}
