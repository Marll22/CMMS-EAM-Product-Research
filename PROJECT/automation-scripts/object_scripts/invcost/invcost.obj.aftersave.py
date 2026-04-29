################################################################################
#
#  SCRIPT:  invcost.obj.aftersave.py
#
#  DESCRIPTION:  Copy memo fields to INVTRANS after INVCOST save.
#                Transfers memo and GL restrict flags to transaction record.
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Simple
#  - Status: Converted to Python automation script
#  - Business Area: Inventory Management
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_InvCost.java save()
#  - Java History:
#    * 20090807 RAD: TR009293 - Copy memo fields to INVTRANS
#
#  BUSINESS REQUIREMENTS:
#  - Copy tmg_memo and tmg_adjustmentmemo to INVTRANS
#  - Copy tmg_glrestrict flag for GL validation control
#  - Only process if both memo fields have values
#
#  TR REFERENCES: TR009293
#
################################################################################

from psdi.mbo import MboConstants

tmg_memo = mbo.getString("tmg_memo")
tmg_adjustmentmemo = mbo.getString("tmg_adjustmentmemo")

if tmg_memo and tmg_adjustmentmemo:
    invtransset = mbo.getMboSet("INVTRANS")
    try:
        if not invtransset.isEmpty():
            invtrans = invtransset.getMbo(0)
            invtrans.setValue("memo", tmg_memo, MboConstants.NOACCESSCHECK)
            invtrans.setValue("tmg_adjustmentmemo", tmg_adjustmentmemo,
                MboConstants.NOACCESSCHECK)
            invtrans.setValue("tmg_glrestrict", mbo.getBoolean("tmg_glrestrict"),
                MboConstants.NOACCESSCHECK)
    finally:
        invtransset.close()

scriptConfig = {
    "autoscript": "INVCOST.OBJ.AFTERSAVE",
    "description": "Copy memo fields to INVTRANS after save",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "INVCOST_OBJ_AFTERSAVE",
        "launchPointType": "OBJECT",
        "objectName": "INVCOST",
        "active": True,
        "description": "Copy memo and GL restrict to INVTRANS",
        "save": True,
        "add": True,
        "update": True,
        "delete": False,
        "afterSave": True
    }]
}
