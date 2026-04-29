# Maximo Automation Script: mr.obj.save.py
# Source: desktopreq_rules.xml (OnSave for MR)
# Converted: 2025-12-12

# This script clears tmg_jobid if MR type is RECURRING on save.

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.mr.obj.save")

try:
    if mbo.getString("TYPE") == "RECURRING":
        mbo.setValue("TMG_JOBID", None)
except Exception as e:
    logger.error("Error in mr.obj.save: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.OBJ.SAVE",
    "description": "Save logic for MR (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Save logic for MR - OnSave",
            "objectName": "MR",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
