################################################################################
# Script: glcomponents.obj.add.py
# Object Launch Point - ADD
#
# Launch Point: GLCOMPONENTS.OBJECT.ADD
# Object: TMG_GLCOMPONENTS
#
# Author: Converted from Java MBO TMG_GLComponents
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_GLComponents.java add() method
#                                         Initial conversion for MAS 9 upgrade
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Financial
#
################################################################################
#
# DESCRIPTION:
#   Called when a new GL Component record is added. Sets the ACTIVE flag
#   to false on initial creation. The actual active status will be determined
#   based on start/end dates when saved (see modify/appValidate logic).
#
# BUSINESS REQUIREMENTS:
#   - Initialize ACTIVE flag to false for new GL component records
#   - Active status is controlled by TMG_STARTDATE and TMG_ENDDATE values
#   - Prevents premature activation before dates are properly set
#
# CONVERTED FROM: tmg.app.financial.TMG_GLComponents.add()
#   Original: Java MBO add() method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.GLCOMPONENTS")
className = "glcomponents.obj.add"

try:
    # Set ACTIVE flag to false when new GL Component is added
    # This will be updated based on start/end dates when the record is saved
    mbo.setValue("ACTIVE", False, MboConstants.NOVALIDATION)
    
    logger.debug(className + ": ACTIVE flag set to false for new GL Component")
    
except Exception as e:
    logger.error(className + ": Error in add() - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "GLCOMPONENTS.ADD",
    "description": "Initialize ACTIVE flag to false when GL Component record is added",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_GLCOMPONENTS.ADD",
            "launchPointType": "OBJECT",
            "objectName": "TMG_GLCOMPONENTS",
            "description": "Initialize ACTIVE flag on add",
            "save": True,
            "add": True,       # Only runs when adding new records
            "update": False,   # Does not run on updates
            "delete": False,   # Does not run on deletion
            "afterSave": True  # Runs after save operation
        }
    ]
}
