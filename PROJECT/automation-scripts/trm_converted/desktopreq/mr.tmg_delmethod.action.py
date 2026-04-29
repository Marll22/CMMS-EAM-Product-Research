# Maximo Automation Script: mr.tmg_delmethod.action.py
# Source: desktopreq_rules.xml (OnChange for MR.tmg_delmethod)
# Converted: 2025-12-12

# This script sets job address required flag based on delivery method.

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.mr.tmg_delmethod.action")

try:
    if mbo.getString("TMG_DELMETHOD") == "JOBSITE":
        mbo.setFieldFlag("TMG_JOBADD", MboConstants.REQUIRED, True)
    else:
        mbo.setFieldFlag("TMG_JOBADD", MboConstants.REQUIRED, False)
except Exception as e:
    logger.error("Error in mr.tmg_delmethod.action: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.TMG_DELMETHOD.ACTION",
    "description": "OnChange logic for MR.tmg_delmethod (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_SC_DELMETHOD_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "OnChange logic for MR.tmg_delmethod",
            "objectName": "MR",
            "attributeName": "TMG_DELMETHOD",
            "runAction": True
        }
    ]
}
