# Maximo Automation Script: mr.obj.statuschange.py
# Source: desktopreq_rules.xml (OnStatusChange for MR)
# Converted: 2025-12-12

# This script enforces business rules when the status of an MR record changes.
# - Prevents status change to WAPPR
# - For PRIYA status, checks storeroom and GL account requirements

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.mr.obj.statuschange")

try:
    tostatus = mbo.getString("STATUS")
    site = mbo.getMboSet("SITE").moveFirst()
    if tostatus == "WAPPR":
        service.error("Status change to WAPPR not allowed.")
    if tostatus == "PRIYA":
        mbo.setFieldFlag("TMG_DELIVERTO", MboConstants.READONLY, True)
        mbo.setFieldFlag("TMG_DELMETHOD", MboConstants.READONLY, True)
        mbo.setFieldFlag("TMG_JOBADD", MboConstants.READONLY, True)
        isok = False
        if site and site.getBoolean("TMG_IS_TD"):
            mrline = mbo.getMboSet("MRLINE").moveFirst()
            if mrline:
                storeloc = mrline.getString("STORELOC")
                if storeloc in ["90010", "99220"]:
                    isok = True
        if not isok:
            service.error("This status is for T&D MDC Requests only.")
        # Check GL account on all lines and header
        missingaccount = False
        mrlineset = mbo.getMboSet("MRLINE")
        for i in range(mrlineset.count()):
            line = mrlineset.getMbo(i)
            if line.isNull("GLDEBITACCT") or line.getString("GLDEBITACCT") == "":
                missingaccount = True
                break
        if mbo.isNull("GLDEBITACCT") or mbo.getString("GLDEBITACCT") == "":
            missingaccount = True
        if missingaccount:
            service.error("One or more of the Desktop Requisition lines does not have a GL Debit Account Specified.  Correct and re-Submit the record.")
except Exception as e:
    logger.error("Error in mr.obj.statuschange: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.OBJ.STATUSCHANGE",
    "description": "Status change logic for MR (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_OBJ_STATUSCHANGE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Status change logic for MR",
            "objectName": "MR",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
