################################################################################
# Script:
# Object Launch Point - DELETE
#
# Launch Point: SPECIALIND.OBJ.DELETE
# Object: TMG_SPECIALIND
#
# Author: Converted from Java MBO TMG_SpecialInd
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_SpecialInd.java delete() method
#                                         Special Indicator cascade delete
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Special Indicators
#
################################################################################
#
# DESCRIPTION:
#   Cascades delete operations to all associated location relationships when
#   a special indicator record is deleted.
#
# BUSINESS REQUIREMENTS:
#   - Delete all TMG_SILOCSTOSI (Special Indicator Locations to Special Indicator) child records
#   - Maintain referential integrity for special indicator-location relationships
#   - Ensure clean deletion of special indicator hierarchies
#
# CONVERTED FROM: tmg.plus.app.spind.TMG_SpecialInd.delete()
#   Original: Java MBO delete() method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_SPECIALIND")
className = "specialind.obj.delete"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing special indicator deletion")
    
    # Cascade delete to all associated location relationships
    si_locs_set = mbo.getMboSet("TMG_SILOCSTOSI")
    
    if si_locs_set is not None and not si_locs_set.isEmpty():
        logger.debug(className + ": Deleting " + str(si_locs_set.count()) + 
                     " associated location relationships")
        si_locs_set.deleteAll(MboConstants.NOACCESSCHECK)
    else:
        logger.debug(className + ": No associated location relationships to delete")
    
    logger.debug(className + ": Special indicator deletion completed")

except Exception as e:
    logger.error(className + ": Error during special indicator deletion", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SPECIALIND.OBJ.DELETE",
    "description": "TMG_SPECIALIND delete - Cascade delete to location relationships",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SPECIALIND_OBJ_DELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Delete all TMG_SILOCSTOSI child records when special indicator deleted",
            "objectName": "TMG_SPECIALIND",
            "save": True,
            "add": False,
            "update": False,
            "delete": True,
            "beforeSave": False
        }
    ]
}
