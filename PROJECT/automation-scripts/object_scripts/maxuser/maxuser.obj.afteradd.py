################################################################################
# Script: maxuser.obj.afteradd.py
# Object: MAXUSER
# Launch Point: MAXUSER.OBJ.AFTERADD
#
# Author: Converted from Java TMG_MaxUser.add()
# Date: 2025-12-05
#
# DESCRIPTION:
#   Set default password for interface-created users (MXINTADM)
#
# CONVERTED FROM: TMG_MaxUser.add()
# TR: CC4889874-2 - Interface user defaults
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.SIGNATURE")
className = "maxuser.obj.afteradd"

userInfo = mbo.getUserInfo()

if not userInfo.isInteractive() and userInfo.getLoginID().upper() == "MXINTADM":
    logger.debug(className + ": Setting interface user defaults")
    mbo.setValue("forceexpiration", False, MboConstants.NOVALIDATION)
    mbo.setValue("password", "355A18260262F5CDCC4C432ACA738E0B7937329F2F8F2664", MboConstants.NOVALIDATION)
    mbo.setValue("passwordinput", "ABCDEFG", MboConstants.NOVALIDATION)
    mbo.setValue("passwordcheck", "ABCDEFG", MboConstants.NOVALIDATION)


scriptConfig = {
    "autoscript": "MAXUSER.OBJ.AFTERADD",
    "description": "Set defaults for interface-created MAXUSER records",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "objectName": "MAXUSER",
            "save": True,
            "afterSave": True,
            "add": True,
            "update": False,
            "delete": False
        }
    ]
}
