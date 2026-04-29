# Maximo Automation Script: mr.wonum.validate.py
# Source: desktopreq_rules.xml (OnValidate for MR.wonum)
# Converted: 2025-12-12

# This script sets GLDEBITACCT to readonly if WONUM is not null.

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.mr.wonum.validate")

try:
    if not mbo.isNull("WONUM"):
        mbo.setFieldFlag("GLDEBITACCT", MboConstants.READONLY, True)
except Exception as e:
    logger.error("Error in mr.wonum.validate: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.WONUM.VALIDATE",
    "description": "Validate logic for MR.wonum (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_WONUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate logic for MR.wonum",
            "objectName": "MR",
            "attributeName": "WONUM",
            "validate": True
        }
    ]
}
