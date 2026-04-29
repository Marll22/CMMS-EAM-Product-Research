# ============================================================================
# Script: tslineextra.obj.add.py
# Object: TMG_TSLINEEXTRA
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Add new extra line to timesheet with auto-generated line number and defaults
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineExtra.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINEEXTRA_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINEEXTRA
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINEEXTRA.OBJ.ADD
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: TR19335 - TMG_PONUM field protection logic
# - Note: Generates line number, sets defaults, validates TS status
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

# Get the current MBO (TMG_TSLINEEXTRA record)
tslineextra = mbo

# Get parent timesheet
owner = tslineextra.getOwner()

if owner is not None:
    # Check if TS status allows adding lines
    ts_status = owner.getString("TMG_STATUS")
    
    if ts_status is not None and ts_status.upper() not in ("NEW", "EDIT"):
        # Throw exception if TS is not in editable status
        raise MXApplicationException("tmg_ts", "tsedit")
    
    # Get the MboSet for this record
    this_set = tslineextra.getThisMboSet()
    
    # Reset QBE to get accurate max
    this_set.resetQbe()
    
    # Generate next line number
    max_line_num = this_set.max("tmg_tslinenum")
    if max_line_num is None:
        max_line_num = 0
    
    next_line_num = int(max_line_num) + 1
    
    # Set line number and TS number
    tslineextra.setValue("tmg_tslinenum", next_line_num, 
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    tslineextra.setValue("tmg_tsnum", owner.getString("tmg_tsnum"), 
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    # Set reference WO if field is not readonly
    if not tslineextra.getMboValue("tmg_refwo").isReadOnly():
        tslineextra.setValue("TMG_REFWO", owner.getString("TMG_WONUM"), MboConstants.NOVALIDATION)
    
    # Initialize line cost to zero
    tslineextra.setValue("TMG_LINECOST", 0.0, MboConstants.NOVALIDATION)
    
    # If WO number exists, make task ID editable and set default
    wo_num = owner.getString("TMG_WONUM")
    if wo_num is not None and len(wo_num) > 0:
        tslineextra.setFieldFlag("TMG_TASKID", MboConstants.READONLY, False)
        tslineextra.setValue("TMG_TASKID", owner.getString("TMG_TASKID"), MboConstants.NOVALIDATION)
    
    # Make PO number readonly when extra line exists (TR19335)
    owner.setFieldFlag("tmg_ponum", MboConstants.READONLY, True)


scriptConfig = {
    "autoscript": "TMG_TSLINEEXTRA.OBJ.ADD",
    "description": "Initialize timesheet extra line with defaults (TR19335)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINEEXTRA_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Generate line number, set defaults, protect PO field",
            "objectName": "TMG_TSLINEEXTRA",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
