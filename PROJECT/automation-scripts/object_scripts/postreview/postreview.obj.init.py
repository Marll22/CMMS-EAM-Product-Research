# ============================================================================
# Script: postreview.obj.init.py
# Object: TMG_POSTREVIEW
# Launch Point: Object (INIT)
# 
# Description:
# Initialize post-review with field-level security based on work order status
#
# Converted From:
# Java Class: tmg.app.workorder.TMG_PostReview.java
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
# Launch Point Name: TMG_POSTREVIEW_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_POSTREVIEW
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: TMG_POSTREVIEW.OBJ.INIT
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: (Document TR number if applicable)
# - Note: Make fields read-only when WO status is COMP or CLOSE
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_POSTREVIEW record)
postreview = mbo

# Get parent work order
owner = postreview.getOwner()

if owner is not None:
    # Get work order status (internal value)
    status = postreview.getTranslator().toInternalString("WOSTATUS", owner.getString("STATUS"))
    
    # Check if status is COMP or CLOSE
    if status is not None and (status.upper() == "COMP" or status.upper() == "CLOSE"):
        # Set fields as read-only
        readonly_fields = [
            "TMG_POSTREVTYPE",
            "TMG_POSTREVIEW",
            "TMG_POSTREVACKBY",
            "TMG_POSTREVACKDATE",
            "DESCRIPTION",
            "TMG_POSTREVACK"
        ]
        
        postreview.setFieldFlag(readonly_fields, MboConstants.READONLY, True)


scriptConfig = {
    "autoscript": "TMG_POSTREVIEW.OBJ.INIT",
    "description": "Set post-review fields read-only when WO is COMP/CLOSE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_POSTREVIEW_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Make fields read-only based on WO status",
            "objectName": "TMG_POSTREVIEW",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "initialize": True
        }
    ]
}
