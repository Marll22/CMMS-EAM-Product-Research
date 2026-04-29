# Maximo Automation Script: mr.gldebitacct.validate.py
# Source: desktopreq_rules.xml (OnValidate for MR.gldebitacct)
# Converted: 2025-12-12

# This script sets GLDEBITACCT to readonly if WONUM is not null (duplicate logic for field-level validation).

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.mr.gldebitacct.validate")

try:
    if not mbo.isNull("WONUM"):
        mbo.setFieldFlag("GLDEBITACCT", MboConstants.READONLY, True)
except Exception as e:
    logger.error("Error in mr.gldebitacct.validate: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.GLDEBITACCT.VALIDATE",
    "description": "Validate logic for MR.gldebitacct (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_GLDEBITACCT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate logic for MR.gldebitacct",
            "objectName": "MR",
            "attributeName": "GLDEBITACCT",
            "validate": True
        }
    ]
}
