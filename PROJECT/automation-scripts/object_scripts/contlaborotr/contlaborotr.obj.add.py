# ============================================================================
# Script: contlaborotr.obj.add.py
# Object: TMG_CONTLABOROTR
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Add contract labor overtime with contract number/revision from parent
#
# Converted From:
# Java Class: tmg.app.contract.labor.TMG_ContLaborOtr.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Labor Rate Contract
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_CONTLABOROTR_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTLABOROTR
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: TMG_CONTLABOROTR.OBJ.ADD
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: TR4859 - Contract propagation
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_CONTLABOROTR record)
contlaborotr = mbo

# Get parent/owner MBO
owner = contlaborotr.getOwner()

if owner is not None:
    # Check if owner is a CONTRACT object
    if owner.isBasedOn("CONTRACT"):
        # Set contract number and revision from parent
        contlaborotr.setValue("tmg_contractnum", owner.getString("contractnum"), 
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        contlaborotr.setValue("tmg_revisionnum", owner.getInt("revisionnum"), 
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Make these fields readonly
        contlaborotr.setFieldFlag("tmg_contractnum", MboConstants.READONLY, True)
        contlaborotr.setFieldFlag("tmg_revisionnum", MboConstants.READONLY, True)


scriptConfig = {
    "autoscript": "TMG_CONTLABOROTR.OBJ.ADD",
    "description": "Propagate contract number and revision from parent (TR4859)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTLABOROTR_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set contract fields from parent and make readonly",
            "objectName": "TMG_CONTLABOROTR",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
