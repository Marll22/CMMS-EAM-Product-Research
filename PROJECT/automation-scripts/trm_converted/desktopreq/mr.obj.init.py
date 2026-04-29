# ============================================================================
# Maximo Automation Script: mr.obj.init.py
# Object Launch Point - MR (Desktop Requisition)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: mr.obj.init.py
# - Launch Point: MR (Object)
# - Event: initializeValue / init
# - scriptConfig:
#     initializeValue: true
#
# Description:
# ------------
# Initialize Desktop Requisition record with business rules:
# - Set delivery address requirements based on delivery method
# - Load storeroom from first line for T&D sites
# - Protect GL account from work order changes
# - Set fields readonly when status = PRIYA
#
# Business Requirements:
# ----------------------
# - If delivery method = "JOBSITE", make job address required
# - For T&D sites (tmg_is_td = true), populate tmg_linestore from first MRLINE.storeloc
# - If status = PRIYA, set deliverto, delmethod, jobadd to readonly
# - If wonum is populated, set gldebitacct to readonly (protected from WO)
#
# Dependencies:
# -------------
# - MR.SITE relationship
# - MR.MRLINE child records
# - MR fields: TMG_DELMETHOD, TMG_JOBADD, TMG_DELIVERTO, TMG_LINESTORE, GLDEBITACCT, WONUM
#
# Source TRM Rule:
# ----------------
# - TRM File: desktopreq_rules.xml
# - TRM Event: OnInit
# - Rule ID: 0424771708473597452
# - Modified By: MAXADMIN
# - Modified Date: 2024-01-28 15:51:08
#
# ============================================================================

from psdi.mbo import MboConstants, MboSetRemote
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.mr.obj.init")

try:
    # Check delivery method and set job address requirement
    if not mbo.isNull("TMG_DELMETHOD"):
        if mbo.getString("TMG_DELMETHOD") == "JOBSITE":
            mbo.setFieldFlag("TMG_JOBADD", MboConstants.REQUIRED, True)
        else:
            mbo.setFieldFlag("TMG_JOBADD", MboConstants.REQUIRED, False)
    
    # Check if site is T&D site and populate tmg_linestore from first line
    site_set = mbo.getMboSet("SITE")
    if not site_set.isEmpty():
        site = site_set.getMbo(0)
        if site is not None and not site.isNull("TMG_IS_TD") and site.getBoolean("TMG_IS_TD"):
            # Get first MRLINE with populated storeloc
            mrline_set = mbo.getMboSet("MRLINE")
            if not mrline_set.isEmpty():
                for i in range(mrline_set.count()):
                    mrline = mrline_set.getMbo(i)
                    if mrline is not None and not mrline.isNull("STORELOC"):
                        mbo.setValue("TMG_LINESTORE", mrline.getString("STORELOC"), 
                                     MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
                        logger.debug("Set TMG_LINESTORE to: " + mrline.getString("STORELOC"))
                        break
    
    # Check if status is PRIYA - set fields readonly
    if not mbo.isNull("STATUS") and mbo.getString("STATUS") == "PRIYA":
        mbo.setFieldFlag("TMG_DELIVERTO", MboConstants.READONLY, True)
        mbo.setFieldFlag("TMG_DELMETHOD", MboConstants.READONLY, True)
        mbo.setFieldFlag("TMG_JOBADD", MboConstants.READONLY, True)
        logger.debug("Set delivery fields readonly for PRIYA status")
    
    # Protect GL account from work order
    if not mbo.isNull("WONUM"):
        mbo.setFieldFlag("GLDEBITACCT", MboConstants.READONLY, True)
        logger.debug("Set GLDEBITACCT readonly - protected by work order")

except Exception as e:
    logger.error("Error in mr.obj.init: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.OBJ.INIT",
    "description": "Initialize MR record (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize MR record",
            "objectName": "MR",
            "initializeValue": True
        }
    ]
}
