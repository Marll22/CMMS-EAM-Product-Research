# ============================================================================
# Script: tslineextra.obj.candelete.py
# Object: TMG_TSLINEEXTRA
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Validate extra line can be deleted based on parent timesheet status
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineExtra.java
# Method: canDelete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINEEXTRA_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINEEXTRA
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINEEXTRA.OBJ.CANDELETE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - Note: Only allow deletion when TS status is NEW or EDIT
#
# ============================================================================

from psdi.util import MXApplicationException

# Get the current MBO (TMG_TSLINEEXTRA record)
tslineextra = mbo

# Get parent timesheet
owner = tslineextra.getOwner()

if owner is not None:
    # Check TS status
    ts_status = owner.getString("TMG_STATUS")
    
    # Only allow deletion if status is NEW or EDIT
    if ts_status is not None and ts_status.upper() not in ("NEW", "EDIT"):
        # Throw exception to prevent deletion
        raise MXApplicationException("tmg_ts", "tsedit")


scriptConfig = {
    "autoscript": "TMG_TSLINEEXTRA.OBJ.CANDELETE",
    "description": "Prevent deletion of extra lines when TS not in NEW/EDIT status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINEEXTRA_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Only allow deletion when TS status is NEW or EDIT",
            "objectName": "TMG_TSLINEEXTRA",
            "save": False,
            "add": False,
            "update": False,
            "delete": True,
            "beforeDelete": True
        }
    ]
}
