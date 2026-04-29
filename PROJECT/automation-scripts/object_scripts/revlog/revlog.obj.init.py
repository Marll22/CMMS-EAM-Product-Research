################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: TMG_REVLOG.OBJ.INIT
# Object: TMG_REVLOG
#
# Author: Converted from Java MBO TMG_Revlog
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_Revlog.java init()
#                                         ALM-3819: Control field editability for
#                                         revision log records
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Asset/Revision Management
#
################################################################################
#
# DESCRIPTION:
#   Controls the editability of TMG_FEGREVNUM and DESCRIPTION fields during record
#   initialization. Makes these fields read-only for existing records to prevent
#   modification after creation, but allows editing for new records.
#
# BUSINESS REQUIREMENTS (ALM-3819: FEG Revision Log Management):
#   - Allow TMG_FEGREVNUM field editing for new records only
#   - Allow DESCRIPTION field editing for new records only
#   - Make TMG_FEGREVNUM and DESCRIPTION fields read-only for existing records
#   - Prevent modification of revision identifiers after initial creation
#   - Maintain revision audit trail integrity
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Revlog.init()
#   Original: Java MBO init() method
#   ALM: 3819 - FEG Revision Log Module
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_REVLOG")
className = "revlog.obj.init"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Check if this is a new record (to be added) or existing record
    if not mbo.toBeAdded():
        # Existing record - make fields read-only
        mbo.setFieldFlag("TMG_FEGREVNUM", 7, True)  # Flag 7 = READONLY
        mbo.setFieldFlag("DESCRIPTION", 7, True)   # Flag 7 = READONLY
        logger.debug(className + ": Set TMG_FEGREVNUM and DESCRIPTION fields to read-only for existing record")
    else:
        # New record - allow fields to be edited
        mbo.setFieldFlag("TMG_FEGREVNUM", 7, False)  # Flag 7 = READONLY
        mbo.setFieldFlag("DESCRIPTION", 7, False)   # Flag 7 = READONLY
        logger.debug(className + ": Set TMG_FEGREVNUM and DESCRIPTION fields to editable for new record")
    
    logger.debug(className + ": Successfully initialized TMG_REVLOG field flags")
    
except Exception as e:
    logger.error(className + ": Error initializing TMG_REVLOG field flags", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_REVLOG.OBJ.INIT",
    "description": "Initialize TMG_REVLOG - control TMG_FEGREVNUM and DESCRIPTION field editability (ALM-3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_REVLOG_OBJ_INIT",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Control TMG_FEGREVNUM and DESCRIPTION field editability on initialization",
        "objectName": "TMG_REVLOG",
        "initializeValue": True
    }]
}
