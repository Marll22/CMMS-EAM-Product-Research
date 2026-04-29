# Maximo Automation Script: mrline.obj.init.py
# Source: desktopreq_rules.xml (OnInit for MRLINE)
# Converted: 2025-12-12

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.script.mrline.obj.init")

# 'mbo' is provided by Maximo scripting environment
try:
    # Set global variable for PR creation
    maximo = MXServer.getMXServer()
    maximo.setProperty("tmg_dtrnum", mbo.getString("MRNUM"))

    linetype = mbo.getString("LINETYPE")
    if linetype in ["SERVICE", "STDSERVICE"]:
        mbo.setFieldFlag("MANUFACTURER", MboConstants.READONLY, True)
        mbo.setFieldFlag("TMG_MFGPARTNUM", MboConstants.READONLY, True)
        mbo.setFieldFlag("STORELOC", MboConstants.READONLY, True)

    if mbo.getString("ORDERUNIT") == "DOLLARS":
        if linetype in ["SERVICE", "STDSERVICE"] and mbo.getDouble("UNITCOST") == 1:
            mbo.setFieldFlag("UNITCOST", MboConstants.READONLY, True)
            mbo.setFieldFlag("LINECOST", MboConstants.READONLY, True)
        mbo.setFieldFlag("UNITCOST", MboConstants.READONLY, True)
        mbo.setFieldFlag("LINECOST", MboConstants.READONLY, True)

    if mbo.getBoolean("DIRECTREQ"):
        mbo.setFieldFlag("STORELOC", MboConstants.READONLY, True)
        mbo.setValue("STORELOC", None, MboConstants.NOACCESSCHECK)
        mbo.setFieldFlag("VENDOR", MboConstants.READONLY, False)
        mbo.setFieldFlag("MANUFACTURER", MboConstants.READONLY, False)
        mbo.setFieldFlag("TMG_VENDORPARTNUM", MboConstants.READONLY, False)
        mbo.setFieldFlag("TMG_MFGPARTNUM", MboConstants.READONLY, False)
        mbo.setFieldFlag("CONTRACTREFNUM", MboConstants.READONLY, False)
    else:
        mbo.setFieldFlag("STORELOC", MboConstants.REQUIRED, True)
        mbo.setFieldFlag("STORELOC", MboConstants.READONLY, False)
        mbo.setFieldFlag("VENDOR", MboConstants.READONLY, True)
        mbo.setFieldFlag("MANUFACTURER", MboConstants.READONLY, True)
except Exception as e:
    logger.error("Error in mrline.obj.init: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MRLINE.OBJ.INIT",
    "description": "Initialize MRLINE record (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize MRLINE record",
            "objectName": "MRLINE",
            "initializeValue": True
        }
    ]
}
