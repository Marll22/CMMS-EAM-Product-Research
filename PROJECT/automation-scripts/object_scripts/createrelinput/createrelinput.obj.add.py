################################################################################
# Script: createrelinput.obj.add.py
# Launch Point Type: OBJECT
#
# Launch Point: CREATERELINPUT.OBJ.ADD
# Object: CREATERELINPUT
#
# Author: Converted from Java TMG_CreateRelInput.add()
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_CreateRelInput.java
#                                         CC4811787-4: Multiple orgs on PO Release
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Purchase/Labor Rate
#
################################################################################
#
# DESCRIPTION:
#   Set default ORGID from user profile when adding new Create Release input record
#
# BUSINESS REQUIREMENTS (CC4811787-4):
#   - Added orgid set to get proper lookups on dialog box
#   - Default to user's default organization
#
# CONVERTED FROM: tmg.app.contract.virtual.TMG_CreateRelInput.add()
#   Original: TMG_CreateRelInput.java
#   CC: CC4811787-4
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.CONTRACT")
className = "createrelinput.obj.add"

try:
    # Set default org from user profile
    defaultOrg = mbo.getProfile().getDefaultOrg()
    mbo.setValue("orgid", defaultOrg,
        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug(className + ": Set default orgid to: " + str(defaultOrg))
    
except Exception as e:
    logger.error(className + ": Error setting default orgid: " + str(e))
    raise


scriptConfig = {
    "autoscript": "CREATERELINPUT.OBJ.ADD",
    "description": "Set default ORGID from user profile for Create Release PO",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CREATERELINPUT_OBJ_ADD",
            "launchPointType": "OBJECT",
            "objectName": "CREATERELINPUT",
            "active": True,
            "description": "Set default organization on add",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
