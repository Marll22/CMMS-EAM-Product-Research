################################################################################
# Script: groupuser.obj.beforedelete.py
# Object: GROUPUSER
# Launch Point: GROUPUSER.OBJ.BEFOREDELETE
#
# Author: Converted from Java TMG_GroupUser.canDelete()
# Date: 2025-12-05
#
# DESCRIPTION:
#   Auto-grant group reassignment authority for MXINTADM interface deletions
#
# CONVERTED FROM: TMG_GroupUser.canDelete()
# TR: CC4889874-2 - Interface group removal
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.application.SIGNATURE")
className = "groupuser.obj.beforedelete"

grpAuthMboSet = None

try:
    mbo.callSuperMethod("canDelete")
except Exception as e:
    errorKey = e.getErrorKey() if hasattr(e, "getErrorKey") else ""
    
    if errorKey == "noGrpReassignAuth" and mbo.getUserName().upper() == "MXINTADM":
        try:
            grpAuthMboSet = MXServer.getMXServer().getMboSet("GRPREASSIGNAUTH", mbo.getUserInfo())
            if not grpAuthMboSet.isEmpty():
                grpAuthMbo = grpAuthMboSet.add(MboConstants.NOVALIDATION)
                grpAuthMbo.setValue("USERID", "MXINTADM", MboConstants.NOVALIDATION)
                grpAuthMbo.setValue("GROUPNAME", mbo.getString("GROUPNAME"), MboConstants.NOVALIDATION)
                grpAuthMboSet.save(MboConstants.NOVALIDATION)
        finally:
            if grpAuthMboSet:
                grpAuthMboSet.close()
    else:
        raise
finally:
    if grpAuthMboSet:
        grpAuthMboSet.close()


scriptConfig = {
    "autoscript": "GROUPUSER.OBJ.BEFOREDELETE",
    "description": "Handle group reassignment authority for interface deletions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "objectName": "GROUPUSER",
            "save": True,
            "beforeDelete": True,
            "add": False,
            "update": False,
            "delete": True
        }
    ]
}
