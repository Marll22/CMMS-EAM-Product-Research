# ============================================================================
# Script: postreview.obj.candelete.py
# Object: TMG_POSTREVIEW
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Prevent deletion of post-reviews when WO status is COMP or CLOSE
#
# Converted From:
# Java Class: tmg.app.workorder.TMG_PostReview.java
# Method: canDelete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_POSTREVIEW_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_POSTREVIEW
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: TMG_POSTREVIEW.OBJ.CANDELETE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: (Document TR number if applicable)
# - Note: Prevent deletion when WO is completed or closed
#
# ============================================================================

from psdi.util import MXAccessException

# Get the current MBO (TMG_POSTREVIEW record)
postreview = mbo

# Get parent work order
owner = postreview.getOwner()

if owner is not None:
    # Get work order status (internal value)
    status = postreview.getTranslator().toInternalString("WOSTATUS", owner.getString("STATUS"))
    
    # Check if status is COMP or CLOSE
    if status is not None and (status.upper() == "COMP" or status.upper() == "CLOSE"):
        # Throw exception to prevent deletion
        raise MXAccessException("workorder", "CanNotDelete")


scriptConfig = {
    "autoscript": "TMG_POSTREVIEW.OBJ.CANDELETE",
    "description": "Prevent post-review deletion when WO is COMP/CLOSE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_POSTREVIEW_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Prevent deletion when WO completed or closed",
            "objectName": "TMG_POSTREVIEW",
            "save": False,
            "add": False,
            "update": False,
            "delete": True,
            "beforeDelete": True
        }
    ]
}
