################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: SETS.OBJ.ADD
# Object: TMG_SETS
#
# Author: Converted from Java MBO TMG_Sets
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_Sets.java add()
#                                         SC-6.15: Set default item status for new item sets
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
#   Sets the default item status when a new item set (SETS) is created.
#   Uses the translator to get the external default value for TMG_ITEMSTATUS
#   domain, setting it to "PENDING" for new item sets. This ensures all new
#   item sets have a consistent default status configuration.
#
# BUSINESS REQUIREMENTS (SC-6.15 Item Status Extension):
#   - Auto-populate tmg_dfltitemstatus field for new item sets
#   - Use "PENDING" as default item status
#   - Translate internal value to external format using domain translator
#   - Support item status tracking at item set level
#
# CONVERTED FROM: tmg.app.sets.TMG_Sets.add()
#   Original: Java MBO add() method
#   Related: setDefaultItemStatus() helper method
#
################################################################################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_SETS")
className = "sets.obj.add"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Get translator and convert internal "PENDING" value to external format
    # This uses the TMG_ITEMSTATUS domain to translate the value
    translator = mbo.getTranslator()
    external_value = translator.toExternalDefaultValue("TMG_ITEMSTATUS", "PENDING", mbo)
    
    # Set the default item status
    # NOACCESSCHECK | NOVALIDATION
    mbo.setValue("tmg_dfltitemstatus", external_value, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
    
    logger.debug(className + ": Set default item status to PENDING for new item set")
    
except Exception as e:
    logger.error(className + ": Error setting default item status", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SETS.OBJ.ADD",
    "description": "Set default item status for new item set (SC-6.15 Item Status Extension)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "SETS_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Set default PENDING item status when item set created",
        "objectName": "TMG_SETS",
        "save": True,
        "add": True,
        "update": False,
        "delete": False,
        "afterSave": True
    }]
}
