# ============================================================================
# Maximo Automation Script: persongroupteam.obj.add.py
# Object Launch Point - PERSONGROUPTEAM (Person Group Team Members)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: persongroupteam.obj.add.py
# - Launch Point: PERSONGROUPTEAM (Object)
# - Event: afterAdd / add
# - scriptConfig:
#     afterAdd: true
#
# Description:
# ------------
# Populate resppartygroupseq with the next sequence number for the person group.
# This ensures each team member has a unique sequence within the person group.
# Handles both new adds and duplicate select actions.
#
# Business Requirements:
# ----------------------
# - When adding new PERSONGROUPTEAM record to PERSONGROUP:
#   - Find maximum resppartygroupseq in all team members
#   - Set new record's resppartygroupseq = max + 1
#   - If no existing team members, set to 1
# - Store sequence in session variable to handle multiple adds
#
# Dependencies:
# -------------
# - Parent PERSONGROUP relationship
# - PERSONGROUP.ALLPERSONGROUPTEAM relationship
# - PERSONGROUPTEAM.RESPPARTYGROUPSEQ field
# - Session variable: sv_persongroupcreate (stored in ScriptCache)
#
# Source TRM Rule:
# ----------------
# - TRM File: persongroup_rules.xml
# - TRM Event: OnCreate
# - Rule ID: 04243447063017148118
# - Modified By: MAXADMIN
# - Modified Date: 2025-01-10 11:16:28
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory
from psdi.iface.router import ScriptCache

logger = MXLoggerFactory.getLogger("maximo.script.persongroupteam.obj.add")

try:
    # Check if this is a child of PERSONGROUP
    owner = mbo.getOwner()
    if owner is not None and owner.getName() == "PERSONGROUP":
        
        # Check if session variable exists (for handling multiple adds)
        cache_key = "sv_persongroupcreate_" + owner.getString("PERSONGROUP")
        next_seq = ScriptCache.getInstance().get(cache_key)
        
        if next_seq is None:
            # First add - calculate from existing team members
            allteam_set = owner.getMboSet("ALLPERSONGROUPTEAM")
            
            if not allteam_set.isEmpty():
                # Find maximum sequence number
                max_seq = 0
                for i in range(allteam_set.count()):
                    team = allteam_set.getMbo(i)
                    if team is not None and not team.isNull("RESPPARTYGROUPSEQ"):
                        seq = team.getInt("RESPPARTYGROUPSEQ")
                        if seq > max_seq:
                            max_seq = seq
                
                # Set to max + 1
                next_seq = max_seq + 1
                mbo.setValue("RESPPARTYGROUPSEQ", next_seq, MboConstants.NOACCESSCHECK)
                
                # Store in cache for subsequent adds
                ScriptCache.getInstance().put(cache_key, next_seq)
                
                logger.debug("Set RESPPARTYGROUPSEQ to: " + str(next_seq) + 
                             " for PERSONGROUP: " + owner.getString("PERSONGROUP"))
            else:
                # No existing team members - start with 1
                mbo.setValue("RESPPARTYGROUPSEQ", 1, MboConstants.NOACCESSCHECK)
                ScriptCache.getInstance().put(cache_key, 1)
                logger.debug("Set RESPPARTYGROUPSEQ to 1 (first team member) for PERSONGROUP: " + 
                             owner.getString("PERSONGROUP"))
        else:
            # Subsequent add - increment cached value
            next_seq = int(next_seq) + 1
            ScriptCache.getInstance().put(cache_key, next_seq)
            mbo.setValue("RESPPARTYGROUPSEQ", next_seq, MboConstants.NOACCESSCHECK)
            logger.debug("Set RESPPARTYGROUPSEQ to: " + str(next_seq) + 
                         " (incremented from cache)")

except Exception as e:
    logger.error("Error in persongroupteam.obj.add: " + str(e))
    raise

# ============================================================================
# Script Configuration for Launch Point Creation:
# ============================================================================
# {
#   "autoscript": "persongroupteam.obj.add",
#   "description": "Populate sequence number for new person group team members",
#   "version": "1.0",
#   "active": true,
#   "logLevel": "ERROR",

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PERSONGROUPTEAM.OBJ.ADD",
    "description": "Add logic for PERSONGROUPTEAM (converted from persongroup_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PERSONGROUPTEAM_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add logic for PERSONGROUPTEAM",
            "objectName": "PERSONGROUPTEAM",
            "save": False,
            "add": True,
            "update": False,
            "delete": False,
            "initializeValue": False
        }
    ]
}
