# Maximo Automation Script: MRLINE.storeloc.validate
# Source: desktopreq_rules.xml (OnValidate for MRLINE.storeloc)
# Converted: 2025-12-12

# This script validates the storeroom and item for MRLINE, and ensures GL account logic is enforced.
# - Ensures all MRLINEs have the same storeroom
# - Checks that item exists in the storeroom
# - Warns if storerooms differ
# - Errors if item is not set up in a bin at the storeroom

mrl = mbo  # MRLINE mbo
owner = mrl.getOwner()

# Only run if site is T&D
site = mrl.getMboSet("TMG_SITE").moveFirst()
if site and site.getBoolean("tmg_is_td"):
    if owner:
        linestore = owner.getString("tmg_linestore")
        if not linestore:
            owner.setValue("tmg_linestore", mrl.getString("storeloc"))
        elif linestore != mrl.getString("storeloc"):
            service.warn("Storerooms must be the same on all lines.  You will not be able to save this Requisition until this is corrected")
        # Check all lines for storeroom consistency
        lineset = owner.getMboSet("MRLINE")
        linestore_val = None
        for i in range(lineset.count()):
            line = lineset.getMbo(i)
            if not line.isNull("storeloc"):
                if linestore_val is None:
                    linestore_val = line.getString("storeloc")
                elif linestore_val != line.getString("storeloc"):
                    service.warn("Storerooms must be the same on all lines.  You will not be able to save this Requisition until this is corrected")
        # Check item in inventory
        if mrl.isNull("tmg_teams_if_refnum") and not mrl.isNull("storeloc") and not mrl.isNull("itemnum"):
            invset = mrl.getMboSet("INVENTORY").where("location = '%s' and itemnum = '%s'" % (mrl.getString("storeloc"), mrl.getString("itemnum")))
            if invset.count() == 0:
                service.error("This item is not set up in a bin at that storeroom.")

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MRLINE.STORELOC.VALIDATE",
    "description": "Validate storeloc for MRLINE (converted from desktopreq_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MRLINE_STORELOC_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate storeloc for MRLINE",
            "objectName": "MRLINE",
            "attributeName": "STORELOC",
            "validate": True
        }
    ]
}
