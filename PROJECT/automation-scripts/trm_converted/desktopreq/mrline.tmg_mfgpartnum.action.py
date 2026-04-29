# Maximo Automation Script: mrline.tmg_mfgpartnum.action.py
# Source: desktopreq_rules.xml (OnChange for MRLINE.tmg_mfgpartnum)
# Converted: 2025-12-12

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.mrline.tmg_mfgpartnum.action")

# 'mbo' and 'service' are provided by Maximo scripting environment
try:
    # Only validate if mrlin4 is null (not in validation bypass mode)
    if mbo.isNull("MRLIN4"):
        linetype = mbo.getString("LINETYPE")
        tmg_mfgpartnum = mbo.getString("TMG_MFGPARTNUM")
        if tmg_mfgpartnum and linetype != "MATERIAL":
            # Check if part number exists for this item/org/site
            invvset1 = mbo.getMboSet("INVVENDOR").where("TMG_MFGPARTNUM IS NOT NULL AND TMG_SUPERSEDED='0' AND itemnum='%s' and orgid='%s' and (siteid='%s' or siteid is null)" % (mbo.getString("ITEMNUM"), mbo.getString("ORGID"), mbo.getString("SITEID")))
            if invvset1.count() > 0:
                invvset2 = mbo.getMboSet("INVVENDOR").where("TMG_MFGPARTNUM='%s' AND TMG_SUPERSEDED='0' AND itemnum='%s' and orgid='%s' and (siteid='%s' or siteid is null)" % (tmg_mfgpartnum, mbo.getString("ITEMNUM"), mbo.getString("ORGID"), mbo.getString("SITEID")))
                if invvset2.count() == 0:
                    service.error("Invalid Manufacturer Part Nbr - Must be in Inventory Vendors list for this item/org(/site).")
            else:
                invvset2 = mbo.getMboSet("INVVENDOR").where("TMG_MFGPARTNUM='%s'" % tmg_mfgpartnum)
                if invvset2.count() == 0:
                    service.error("Invalid Manufacturer Part Nbr - Must be in Inventory Vendors list.")
except Exception as e:
    logger.error("Error in mrline.tmg_mfgpartnum.action: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MRLINE.TMG_MFGPARTNUM.ACTION",
    "description": "OnChange logic for MRLINE.tmg_mfgpartnum (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_SC_MFGPARTNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "OnChange logic for MRLINE.tmg_mfgpartnum",
            "objectName": "MRLINE",
            "attributeName": "TMG_MFGPARTNUM",
            "runAction": True
        }
    ]
}
