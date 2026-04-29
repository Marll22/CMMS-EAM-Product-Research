# ============================================================================
# Script: tsxtraaddr.obj.duplicate.py
# Object: TMG_TSXTRAADDR
# Launch Point: Object (Duplicate)
# 
# Description:
# Control field copying during timesheet extra address duplication
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TsXtraAddr.java
# Method: skipCopyField()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSXTRAADDR_OBJ_DUPLICATE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSXTRAADDR
#   Duplicate: Yes
#
# Script Settings:
#   Script Name: TMG_TSXTRAADDR.OBJ.DUPLICATE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - CC Reference: CC5266303-1 - Implement duplicate functionality
# - Note: Skip TMG_TSNUM field during copy to prevent duplicate timesheet numbers
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_TSXTRAADDR record)
tsxtraaddr = mbo

# Get field name to check
field_name = fieldName

# Skip TMG_TSNUM field during duplication
# This prevents copying the timesheet number to the new record
if field_name is not None and field_name.upper() == "TMG_TSNUM":
    # Return True to skip this field
    skipField = True
else:
    # Copy all other fields
    skipField = False


scriptConfig = {
    "autoscript": "TMG_TSXTRAADDR.OBJ.DUPLICATE",
    "description": "Skip TMG_TSNUM field during timesheet extra address duplication (CC5266303-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSXTRAADDR_OBJ_DUPLICATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Control field copying during duplicate operation",
            "objectName": "TMG_TSXTRAADDR",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "duplicate": True
        }
    ]
}
