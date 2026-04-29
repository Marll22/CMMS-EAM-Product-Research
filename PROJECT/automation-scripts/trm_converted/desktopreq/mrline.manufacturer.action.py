# Maximo Automation Script: mrline.manufacturer.action.py
# Source: desktopreq_rules.xml (OnChange for MRLINE.manufacturer)
# Converted: 2025-12-12

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.mrline.manufacturer.action")

# 'mbo' is provided by Maximo scripting environment
try:
    gotmfg = False
    # 1. Try INVENTORY
    invset = mbo.getMboSet("INVENTORY").where("itemnum='%s' and location='%s' and siteid='%s' and manufacturer is not null" % (mbo.getString("ITEMNUM"), mbo.getString("STORELOC"), mbo.getString("SITEID")))
    if invset.count() > 0:
        mbo.setValue("MANUFACTURER", invset.getMbo(0).getString("MANUFACTURER"), MboConstants.NOACCESSCHECK)
        gotmfg = True
    # 2. Try INVVENDOR (site)
    if not gotmfg:
        invvset1 = mbo.getMboSet("INVVENDOR").where("itemnum='%s' and siteid='%s' and tmg_superseded = 0 and manufacturer is not null" % (mbo.getString("ITEMNUM"), mbo.getString("SITEID")))
        if invvset1.count() > 0:
            val = invvset1.getMbo(0).getString("MANUFACTURER")
            for i in range(1, invvset1.count()):
                if invvset1.getMbo(i).getString("MANUFACTURER") != val:
                    mbo.setValue("MANUFACTURER", None, MboConstants.NOACCESSCHECK)
                    break
            else:
                mbo.setValue("MANUFACTURER", val, MboConstants.NOACCESSCHECK)
                gotmfg = True
    # 3. Try INVVENDOR (org, no site)
    if not gotmfg:
        invvset2 = mbo.getMboSet("INVVENDOR").where("itemnum='%s' and siteid is null and orgid='%s' and tmg_superseded = 0 and manufacturer is not null" % (mbo.getString("ITEMNUM"), mbo.getString("ORGID")))
        if invvset2.count() > 0:
            val = invvset2.getMbo(0).getString("MANUFACTURER")
            for i in range(1, invvset2.count()):
                if invvset2.getMbo(i).getString("MANUFACTURER") != val:
                    mbo.setValue("MANUFACTURER", None, MboConstants.NOACCESSCHECK)
                    break
            else:
                mbo.setValue("MANUFACTURER", val, MboConstants.NOACCESSCHECK)
    mbo.setValue("MRLIN4", None, MboConstants.NOACCESSCHECK)  # clear validation flag
except Exception as e:
    logger.error("Error in mrline.manufacturer.action: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MRLINE.MANUFACTURER.ACTION",
    "description": "OnChange logic for MRLINE.manufacturer (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_MANUFACTURER_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "OnChange logic for MRLINE.manufacturer",
            "objectName": "MRLINE",
            "attributeName": "MANUFACTURER",
            "runAction": True
        }
    ]
}
