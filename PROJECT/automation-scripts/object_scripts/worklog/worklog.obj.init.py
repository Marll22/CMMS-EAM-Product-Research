################################################################################
# Script:
# Object Launch Point - INITIALIZE VALUE
#
# Launch Point: WORKLOG.OBJ.INIT
# Object: TMG_WORKLOG
#
# Author: Converted from Java MBO TMG_Worklog
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Worklog.java init() method
#                                         ALM 3819: Worklog field access control
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
################################################################################
#
# DESCRIPTION:
#   Sets readonly flags on worklog fields based on parent object type to
#   enforce business rules for different work contexts.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - TMG_PLUSTERM field: Readonly for all except PLUSTERM parent
#   - TMG_PLUSITEM field: Readonly for all except PLUSITEM parent
#   - Enforce context-specific field access control
#   - Prevent invalid data entry based on parent context
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Worklog.init()
#   Original: Java MBO init() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_WORKLOG")
className = "worklog.obj.init"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Initializing worklog field access control")
    
    # Get parent object name
    parent_name = mbo.getString("RECORDKEY")
    
    # TMG_PLUSTERM field - readonly unless parent is PLUSTERM
    if parent_name != "PLUSTERM":
        mbo.setFieldFlag("TMG_PLUSTERM", MboConstants.READONLY, True)
        logger.debug(className + ": Set TMG_PLUSTERM to readonly (parent: " + str(parent_name) + ")")
    else:
        mbo.setFieldFlag("TMG_PLUSTERM", MboConstants.READONLY, False)
    
    # TMG_PLUSITEM field - readonly unless parent is PLUSITEM
    if parent_name != "PLUSITEM":
        mbo.setFieldFlag("TMG_PLUSITEM", MboConstants.READONLY, True)
        logger.debug(className + ": Set TMG_PLUSITEM to readonly (parent: " + str(parent_name) + ")")
    else:
        mbo.setFieldFlag("TMG_PLUSITEM", MboConstants.READONLY, False)
    
    logger.debug(className + ": Worklog initialization completed")

except Exception as e:
    logger.error(className + ": Error during worklog initialization", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "WORKLOG.OBJ.INIT",
    "description": "TMG_WORKLOG init - Set context-specific field readonly flags (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKLOG_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize field access control based on parent object type",
            "objectName": "TMG_WORKLOG",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "initializeValue": True
        }
    ]
}
