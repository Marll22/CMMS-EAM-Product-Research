################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: LOCATIONUSERCUST.OBJ.ADD
# Object: LOCATIONUSERCUST
#
# Author: Converted from Java MBO TMG_LocationUserCust
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_LocationUserCust.java add() method
#                                         Initialize primary engineer flag
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Good
# - Business Area: Location/Personnel
#
################################################################################
#
# DESCRIPTION:
#   Initialize new location user custom record from parent Location.
#   Sets tmg_isprimaryeng flag based on whether this is the first user for the location.
#
# BUSINESS REQUIREMENTS:
#   - First location user must be marked as primary engineer
#   - Additional location users are marked as non-primary
#   - Only one primary engineer allowed per location
#
# CONVERTED FROM: tmg.app.location.TMG_LocationUserCust.add()
#   Original: Java MBO add() method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.LOCATIONUSERCUST")
className = "locationusercust.obj.add"

owner_mbo = mbo.getOwner()

if owner_mbo and "Location" in owner_mbo.getClass().getName():
    locationusers = owner_mbo.getMboSet("LOCATIONUSERCUST")
    is_primary = locationusers.count() == 0
    mbo.setValue("tmg_isprimaryeng", is_primary, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "LOCATIONUSERCUST.OBJ.ADD",
    "description": "Initialize primary engineer flag on LOCATIONUSERCUST add",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "objectName": "LOCATIONUSERCUST",
            "launchPointType": "OBJECT",
            "launchPointName": "LOCATIONUSERCUST_OBJ_ADD",
            "description": "Initialize primary engineer flag when new location user added",
            "active": True,
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
