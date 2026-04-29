# ============================================================================
# Maximo Automation Script: persongroupteam.obj.commit.py
# Object Launch Point - PERSONGROUPTEAM (Person Group Team Members)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: persongroupteam.obj.commit.py
# - Launch Point: PERSONGROUPTEAM (Object)
# - Event: afterCommit / commit
# - scriptConfig:
#     afterCommit: true
#
# Description:
# ------------
# Clean up session variable used for sequence number tracking after commit.
# This ensures the sequence cache is cleared for the next transaction.
#
# Business Requirements:
# ----------------------
# - After commit, clear sv_persongroupcreate session variable
# - Prevents sequence number issues in subsequent transactions
#
# Dependencies:
# -------------
# - Session variable: sv_persongroupcreate (stored in ScriptCache)
#
# Source TRM Rule:
# ----------------
# - TRM File: persongroup_rules.xml
# - TRM Event: OnCommit
# - Rule ID: 0424282516386784559
# - Modified By: MAXADMIN
# - Modified Date: 2014-08-01 17:54:50
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory
from psdi.iface.router import ScriptCache

logger = MXLoggerFactory.getLogger("maximo.script.persongroupteam.obj.commit")

try:
    # Check if this is a child of PERSONGROUP
    owner = mbo.getOwner()
    if owner is not None and owner.getName() == "PERSONGROUP":
        # Clear session variable for this person group
        cache_key = "sv_persongroupcreate_" + owner.getString("PERSONGROUP")
        
        if ScriptCache.getInstance().get(cache_key) is not None:
            ScriptCache.getInstance().remove(cache_key)
            logger.debug("Cleared sequence cache for PERSONGROUP: " + 
                         owner.getString("PERSONGROUP"))

except Exception as e:
    logger.error("Error in persongroupteam.obj.commit: " + str(e))
    # Don't raise - commit cleanup should not fail the transaction


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PERSONGROUPTEAM.OBJ.COMMIT",
    "description": "Commit logic for PERSONGROUPTEAM (converted from persongroup_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PERSONGROUPTEAM_OBJ_COMMIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Commit logic for PERSONGROUPTEAM",
            "objectName": "PERSONGROUPTEAM",
            "save": False,
            "add": False,
            "update": True,
            "delete": False,
            "initializeValue": False
        }
    ]
}
