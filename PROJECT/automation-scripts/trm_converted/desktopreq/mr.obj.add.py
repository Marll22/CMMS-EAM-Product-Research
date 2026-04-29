# ============================================================================
# Maximo Automation Script: mr.obj.add.py
# Object Launch Point - MR (Desktop Requisition) - CREATEDR app
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: mr.obj.add.py
# - Launch Point: MR (Object)
# - Event: afterAdd / add
# - scriptConfig:
#     afterAdd: true
#
# Description:
# ------------
# Set default values when creating a new Desktop Requisition:
# - Default storeroom from user profile if available
# - Set default priority to 4 (not 1 which is Maximo default)
#
# Business Requirements:
# ----------------------
# - Look up current user's MAXUSER record
# - If user has a default storeroom (defstoreroom), set tmg_storeloc
# - Always set priority = 4 (standard business priority)
#
# Dependencies:
# -------------
# - MAXUSER table
# - MR.TMG_STORELOC field
# - MR.PRIORITY field
#
# Source TRM Rule:
# ----------------
# - TRM File: desktopreq_rules.xml
# - TRM Event: OnCreate
# - Rule ID: 0424771708472035980
# - Modified By: X2FAWLEY
# - Modified Date: 2020-03-02 13:42:41
#
# ============================================================================

from psdi.mbo import MboConstants, MboSetRemote
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.mr.obj.add")

try:
    # Get current username
    username = mbo.getUserInfo().getUserName()
    
    # Look up user profile in MAXUSER table
    mxserver = MXServer.getMXServer()
    userInfo = mbo.getUserInfo()
    maxuser_set = mxserver.getMboSet("MAXUSER", userInfo)
    maxuser_set.setWhere("USERID = '" + username + "'")
    maxuser_set.reset()
    
    if not maxuser_set.isEmpty():
        maxuser = maxuser_set.getMbo(0)
        if maxuser is not None and not maxuser.isNull("DEFSTOREROOM"):
            # Set default storeroom from user profile
            mbo.setValue("TMG_STORELOC", maxuser.getString("DEFSTOREROOM"), MboConstants.NOACCESSCHECK)
            logger.debug("Set default storeroom from user profile: " + 
                         maxuser.getString("DEFSTOREROOM") + " for user: " + username)
    
    maxuser_set.close()
    
    # Set default priority to 4, not 1
    mbo.setValue("PRIORITY", 4, MboConstants.NOACCESSCHECK)
    logger.debug("Set default priority to 4 for new MR")

except Exception as e:
    logger.error("Error in mr.obj.add: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.OBJ.ADD",
    "description": "Add logic for MR (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add logic for MR",
            "objectName": "MR",
            "save": False,
            "add": True,
            "update": False,
            "delete": False,
            "initializeValue": False
        }
    ]
}
