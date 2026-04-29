# ============================================================================
# Script: contactivity.obj.duplicate.py
# Object: TMG_CONTACTIVITY
# Launch Point: Object (Duplicate)
# 
# Description:
# Control field copying during contract activity duplication
#
# Converted From:
# Java Class: tmg.app.contract.common.TMG_ContActivity.java
# Method: skipCopyField(), propagateKeyValue()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Contract - Common
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_CONTACTIVITY_OBJ_DUPLICATE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTACTIVITY
#   Duplicate: Yes
#
# Script Settings:
#   Script Name: TMG_CONTACTIVITY.OBJ.DUPLICATE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM/PPM References:
# - PPM Reference: PPM35361 - Contract Activity enhancement
# - Note: Skip contract number/revision fields during copy when parent is CONTRACT
#
# Script Variables:
#   Variable Name: fieldName
#   Binding Type: INPARAM
#   Binding Value: fieldName
#   Description: Name of field being evaluated for copy
#   Type: String
#   Access: READONLY
#
#   Variable Name: keyName
#   Binding Type: INPARAM
#   Binding Value: keyName
#   Description: Key field name for propagation
#   Type: String
#   Access: READONLY
#
#   Variable Name: keyValue
#   Binding Type: INPARAM
#   Binding Value: keyValue
#   Description: Key field value for propagation
#   Type: String
#   Access: READONLY
#
#   Variable Name: skipField
#   Binding Type: OUTPARAM
#   Binding Value: skipField
#   Description: Whether to skip this field during copy
#   Type: Boolean
#   Access: READWRITE
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_CONTACTIVITY record)
contactivity = mbo

# Get parent/owner MBO
owner = contactivity.getOwner()

# Default: do not skip field
skipField = False

# Check if we have a field name to evaluate (skipCopyField)
if fieldName is not None:
    field_upper = fieldName.upper()
    
    # Skip contract fields when parent is CONTRACT
    if owner is not None and owner.isBasedOn("CONTRACT"):
        if field_upper == "TMG_CONTRACTNUM" or field_upper == "TMG_REVISIONNUM":
            skipField = True

# Handle key propagation (propagateKeyValue)
if keyName is not None and keyValue is not None and owner is not None:
    if owner.isBasedOn("CONTRACT"):
        key_upper = keyName.upper()
        
        # Propagate CONTRACTNUM key
        if key_upper == "CONTRACTNUM":
            # Flag 2L = NOACCESSCHECK
            contactivity.setValue("tmg_contractnum", keyValue, MboConstants.NOACCESSCHECK)
        
        # Propagate REVISIONNUM key
        elif key_upper == "REVISIONNUM":
            # Flag 2L = NOACCESSCHECK
            contactivity.setValue("tmg_revisionnum", keyValue, MboConstants.NOACCESSCHECK)


scriptConfig = {
    "autoscript": "TMG_CONTACTIVITY.OBJ.DUPLICATE",
    "description": "Control field copying and key propagation during duplication (PPM35361)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTACTIVITY_OBJ_DUPLICATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Skip contract fields and propagate keys during duplicate",
            "objectName": "TMG_CONTACTIVITY",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "duplicate": True
        }
    ]
}
