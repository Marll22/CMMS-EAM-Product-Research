# ============================================================================
# Script: prereview.obj.candelete.py
# Object: TMG_PREREVIEW
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Prevent deletion of pre-reviews when WO status is COMP or CLOSE
#
# Converted From:
# Java Class: tmg.app.workorder.TMG_PreReview.java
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
# Launch Point Name: TMG_PREREVIEW_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_PREREVIEW
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: TMG_PREREVIEW.OBJ.CANDELETE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: (Document TR number if applicable)
# - Note: Prevent deletion when WO is completed or closed
#
# ============================================================================

from psdi.util import MXAccessException

# Get the current MBO (TMG_PREREVIEW record)
prereview = mbo

# Get parent work order
owner = prereview.getOwner()

if owner is not None:
    # Get work order status (internal value)
    status = prereview.getTranslator().toInternalString("WOSTATUS", owner.getString("STATUS"))
    
    # Check if status is COMP or CLOSE
    if status is not None and (status.upper() == "COMP" or status.upper() == "CLOSE"):
        # Throw exception to prevent deletion
        raise MXAccessException("workorder", "CanNotDelete")


scriptConfig = {
    "autoscript": "TMG_PREREVIEW.OBJ.CANDELETE",
    "description": "Prevent pre-review deletion when WO is COMP/CLOSE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PREREVIEW_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Prevent deletion when WO completed or closed",
            "objectName": "TMG_PREREVIEW",
            "save": False,
            "add": False,
            "update": False,
            "delete": True,
            "beforeDelete": True
        }
    ]
}
