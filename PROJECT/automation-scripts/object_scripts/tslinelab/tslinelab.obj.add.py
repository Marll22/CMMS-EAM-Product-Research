# ============================================================================
# Script: tslinelab.obj.add.py
# Object: TMG_TSLINELAB
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Add new labor line to timesheet with auto-generated line number and cost calculation
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineLab.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINELAB_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINELAB
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINELAB.OBJ.ADD
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       TR019335: PO number field protection logic
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSLINELAB")
className = "tslinelab.obj.add"


def add_labor_line():
    # Add new labor line to timesheet.
    #
    # Business Rules:
    # - Only allow add when parent TS status is NEW or EDIT
    # - Auto-generate line number (max + 1)
    # - Copy TS number from parent
    # - Copy reference WO from parent (if field is not readonly)
    # - Copy PO line number from parent TMG_POLINENUMLAB
    # - Copy task ID from parent (if parent has WO)
    # - Set line type to "SERVICE"
    # - Calculate line cost: (regular hours * rate) + address costs
    # - Lock parent PO number field (TR019335)
    #
    # TR References:
    # - TR019335: PO number field protection based on line existence
    
    logger.debug(className + ": Adding new labor line")
    
    try:
        # Get parent timesheet
        owner = mbo.getOwner()
        
        if owner is None:
            raise Exception("No parent timesheet found")
        
        # Check parent status
        ts_status = owner.getString("TMG_STATUS")
        if ts_status not in ["NEW", "EDIT"]:
            from psdi.util import MXApplicationException
            raise MXApplicationException("tmg_ts", "tsedit")
        
        # Auto-generate line number
        this_mbo_set = mbo.getThisMboSet()
        this_mbo_set.resetQbe()
        max_linenum = this_mbo_set.max("tmg_tslinenum")
        new_linenum = int(max_linenum) + 1 if max_linenum else 1
        
        mbo.setValue("tmg_tslinenum", new_linenum, "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
        logger.debug(className + ": Generated line number: " + str(new_linenum))
        
        # Copy TS number from parent
        mbo.setValue("tmg_tsnum", owner.getString("tmg_tsnum"), "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
        
        # Copy reference WO from parent (if not readonly)
        if not mbo.getMboValue("tmg_refwo").isReadOnly():
            mbo.setValue("TMG_REFWO", owner.getString("TMG_WONUM"))
        
        # Copy PO line number from parent
        mbo.setValue("TMG_POLINENUM", owner.getInt("TMG_POLINENUMLAB"), "NOVALIDATION")
        
        # Copy task ID from parent (if parent has WO)
        parent_wonum = owner.getString("TMG_WONUM")
        if parent_wonum and len(parent_wonum) > 0:
            mbo.setFieldFlag("TMG_TASKID", "READONLY", False)
            mbo.setValue("TMG_TASKID", owner.getString("TMG_TASKID"))
        
        # Set line type to SERVICE
        mbo.setValue("TMG_LINETYPE", "SERVICE", 7)
        
        # Calculate line cost: (hours * rate) + address costs
        regular_hrs = mbo.getFloat("TMG_REGULARHRS")
        rate = mbo.getDouble("TMG_RATE")
        addr_cost = mbo.getDouble("TMG_TOTADDRCOST")
        
        line_cost = (regular_hrs * rate) + addr_cost
        mbo.setValue("TMG_LINECOST", line_cost, 2)
        
        logger.debug(className + ": Line cost calculated: " + str(line_cost))
        
        # Lock parent PO number field (TR019335)
        owner.setFieldFlag("tmg_ponum", "READONLY", True)
        
        logger.debug(className + ": Labor line added successfully")
    
    except Exception as e:
        logger.error(className + ": Error adding labor line", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    add_labor_line()

except Exception as e:
    logger.error(className + ": Error in add script", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TSLINELAB.OBJ.ADD",
    "description": "Add labor line with auto-generated line number and cost calculation (TR019335)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINELAB_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize new labor line on timesheet",
            "objectName": "TMG_TSLINELAB",
            "save": True,
            "add": True,        # Only runs on new records
            "update": False,    # Does not run on updates
            "delete": False,    # Does not run on deletes
            "afterSave": True   # Runs after save operation
        }
    ]
}
