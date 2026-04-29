# ============================================================================
# Maximo Automation Script: measurepoint.obj.save.py
# Object Launch Point - MEASUREPOINT (Condition Monitoring)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: measurepoint.obj.save.py
# - Launch Point: MEASUREPOINT (Object)
# - Event: beforeSave / save
# - scriptConfig:
#     beforeSave: true
#
# Description:
# ------------
# Converts double tildes (~~) back to returns for multiline notes coming 
# from MaxLS integration. This ensures proper formatting of tmg_notes field
# when saved.
#
# Business Requirements:
# ----------------------
# - Convert ~~ to newline characters in tmg_notes field
# - Process all occurrences of ~~ in the notes
# - Apply only when saving MEASUREPOINT records (first save)
#
# Dependencies:
# -------------
# - MEASUREPOINT.TMG_NOTES field
#
# Source TRM Rule:
# ----------------
# - TRM File: cond_rules.xml
# - TRM Event: OnSave (FireOnFirstSave="true")
# - Rule ID: 0431605485347425922
# - Modified By: X2FAWLEY
# - Modified Date: 2016-03-30 12:57:52
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

# Script Variables Available:
# - mbo: Current MBO (MEASUREPOINT)
# - interactive: Boolean indicating if running in interactive mode
# - service: Service instance
# - launchPoint: Launch point name

logger = MXLoggerFactory.getLogger("maximo.script.measurepoint.obj.save")

try:
    # Convert double tildes back to returns for multiline notes coming from MaxLS
    if not mbo.isNull("TMG_NOTES"):
        tmg_notes = mbo.getString("TMG_NOTES")
        
        # Replace all occurrences of ~~ with carriage return (chr 13)
        while "~~" in tmg_notes:
            tmg_notes = tmg_notes.replace("~~", chr(13))
        
        # Update the field with converted notes
        mbo.setValue("TMG_NOTES", tmg_notes, MboConstants.NOACCESSCHECK)
        
        logger.debug("Converted ~~ to newlines in TMG_NOTES field for MEASUREPOINT: " + 
                     str(mbo.getString("METERNAME")))

except Exception as e:
    logger.error("Error in measurepoint.obj.save: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MEASUREPOINT.OBJ.SAVE",
    "description": "Save logic for MEASUREPOINT (converted from cond_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MEASUREPOINT_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Save logic for MEASUREPOINT - FireOnFirstSave (add only)",
            "objectName": "MEASUREPOINT",
            "add": True,
            "update": False,
            "delete": False,
            "beforeSave": True
        }
    ]
}
