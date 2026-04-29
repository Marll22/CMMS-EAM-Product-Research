# ============================================================================
# Script: contactivity.obj.add.py
# Object: TMG_CONTACTIVITY
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Propagate contract number and revision from parent contract on add
#
# Converted From:
# Java Class: tmg.app.contract.common.TMG_ContActivity.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Common
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_CONTACTIVITY_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTACTIVITY
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: TMG_CONTACTIVITY.OBJ.ADD
#   Language: python
#   Log Level: ERROR
#
# TR/ALM/PPM References:
# - PPM Reference: PPM35361 - Contract Activity enhancement
# - Note: Set contract fields from parent and make readonly
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_CONTACTIVITY record)
contactivity = mbo

# Get parent/owner MBO
owner = contactivity.getOwner()

if owner is not None:
    # Check if owner is a CONTRACT object
    if owner.isBasedOn("CONTRACT"):
        # Set contract number and revision from parent
        # Flag 11L = NOACCESSCHECK | NOVALIDATION_AND_NOACTION
        contactivity.setValue("tmg_contractnum", owner.getString("contractnum"), 
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        contactivity.setValue("tmg_revisionnum", owner.getInt("revisionnum"), 
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Make these fields readonly (Flag 7L = READONLY)
        contactivity.setFieldFlag("tmg_contractnum", MboConstants.READONLY, True)
        contactivity.setFieldFlag("tmg_revisionnum", MboConstants.READONLY, True)


scriptConfig = {
    "autoscript": "TMG_CONTACTIVITY.OBJ.ADD",
    "description": "Propagate contract number and revision from parent (PPM35361)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTACTIVITY_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set contract fields from parent and make readonly",
            "objectName": "TMG_CONTACTIVITY",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
