# ============================================================================
# Script: prereview.obj.init.py
# Object: TMG_PREREVIEW
# Launch Point: Object (INIT)
# 
# Description:
# Initialize pre-review with field-level security based on work order status
#
# Converted From:
# Java Class: tmg.app.workorder.TMG_PreReview.java
# Method: init()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_PREREVIEW_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_PREREVIEW
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: TMG_PREREVIEW.OBJ.INIT
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: (Document TR number if applicable)
# - Note: Make fields read-only when WO status is COMP or CLOSE
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_PREREVIEW record)
prereview = mbo

# Get parent work order
owner = prereview.getOwner()

if owner is not None:
    # Get work order status (internal value)
    status = prereview.getTranslator().toInternalString("WOSTATUS", owner.getString("STATUS"))
    
    # Check if status is COMP or CLOSE
    if status is not None and (status.upper() == "COMP" or status.upper() == "CLOSE"):
        # Set fields as read-only
        readonly_fields = [
            "TMG_PREREVTYPE",
            "TMG_PREREVACKBY",
            "TMG_PREREVACKDATE",
            "DESCRIPTION",
            "TMG_PREREVACK"
        ]
        
        prereview.setFieldFlag(readonly_fields, MboConstants.READONLY, True)


scriptConfig = {
    "autoscript": "TMG_PREREVIEW.OBJ.INIT",
    "description": "Set pre-review fields read-only when WO is COMP/CLOSE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PREREVIEW_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Make fields read-only based on WO status",
            "objectName": "TMG_PREREVIEW",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "initialize": True
        }
    ]
}
