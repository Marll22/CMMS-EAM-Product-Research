# Maximo Automation Script: MRLINE.storeloc.aftervalidate
# Source: desktopreq_rules.xml (AfterValidate for MRLINE.storeloc)
# Converted: 2025-12-12

# This script populates manufacturer part number for MRLINE after validation.
# - Tries INVENTORY, then INVVENDOR (site), then INVVENDOR (org)
# - If multiple part numbers found, clears the field

mrl = mbo  # MRLINE mbo
mrl.setValue("mrlin4", "X")  # set flag to disable field validation

gotmfp = False
# 1. Try INVENTORY
invset = mrl.getMboSet("INVENTORY").where("itemnum='%s' and location='%s' and siteid='%s' and tmg_mfgpartnum is not null" % (mrl.getString("itemnum"), mrl.getString("storeloc"), mrl.getString("siteid")))
if invset.count() > 0:
    mrl.setValue("tmg_mfgpartnum", invset.getMbo(0).getString("tmg_mfgpartnum"))
    gotmfp = True
# 2. Try INVVENDOR (site)
if not gotmfp:
    invvset1 = mrl.getMboSet("INVVENDOR").where("itemnum='%s' and siteid='%s' and tmg_superseded = 0 and tmg_mfgpartnum is not null" % (mrl.getString("itemnum"), mrl.getString("siteid")))
    if invvset1.count() > 0:
        val = invvset1.getMbo(0).getString("tmg_mfgpartnum")
        for i in range(1, invvset1.count()):
            if invvset1.getMbo(i).getString("tmg_mfgpartnum") != val:
                mrl.setValue("tmg_mfgpartnum", None)
                break
        else:
            mrl.setValue("tmg_mfgpartnum", val)
            gotmfp = True
# 3. Try INVVENDOR (org, no site)
if not gotmfp:
    invvset2 = mrl.getMboSet("INVVENDOR").where("itemnum='%s' and siteid is null and orgid='%s' and tmg_superseded = 0 and tmg_mfgpartnum is not null" % (mrl.getString("itemnum"), mrl.getString("orgid")))
    if invvset2.count() > 0:
        val = invvset2.getMbo(0).getString("tmg_mfgpartnum")
        for i in range(1, invvset2.count()):
            if invvset2.getMbo(i).getString("tmg_mfgpartnum") != val:
                mrl.setValue("tmg_mfgpartnum", None)
                break
        else:
            mrl.setValue("tmg_mfgpartnum", val)

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MRLINE.STORELOC.AFTERVALIDATE",
    "description": "AfterValidate for storeloc on MRLINE (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_STORELOC_AFTERVALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "AfterValidate for storeloc on MRLINE",
            "objectName": "MRLINE",
            "attributeName": "STORELOC",
            "validate": True
        }
    ]
}
