# ============================================================================
# Script: tsaddr.obj.delete.py
# Object: TMG_TSADDR
# Launch Point: Object (DELETE - afterDelete)
# 
# Description:
# Update parent labor line totals when address record is deleted
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TsAddr.java
# Method: delete(long), updateLabor()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSADDR_OBJ_DELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSADDR
#   Delete: Yes
#   After Delete: Yes
#
# Script Settings:
#   Script Name: TMG_TSADDR.OBJ.DELETE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       ALM 3328: Fixed total cost calculation on delete
# ============================================================================

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSADDR")
className = "tsaddr.obj.delete"


def update_labor_on_delete():
    # Update parent labor line totals on address delete.
    #
    # Business Rules (ALM 3328):
    # - Subtract adder cost from parent TMG_TOTADDRCOST
    # - Subtract adder cost from parent TMG_LINECOST
    # - Only update if parent exists and is not being deleted
    #
    # Formula:
    # - New Total Addr Cost = Old Total - Adder Cost
    # - New Line Cost = Old Line Cost - Adder Cost
    #
    # ALM References:
    # - ALM 3328: Fixed delete method so totals are correct
    
    logger.debug(className + ": Updating labor line on address delete")
    
    try:
        owner = mbo.getOwner()
        
        if owner is not None and not owner.toBeDeleted():
            adder_cost = mbo.getDouble("TMG_ADDERCOST")
            
            # Update total address cost
            total_addr_cost = owner.getDouble("TMG_TOTADDRCOST")
            new_total_addr = total_addr_cost - adder_cost
            owner.setValue("TMG_TOTADDRCOST", new_total_addr, "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
            
            # Update line cost
            line_cost = owner.getDouble("tmg_linecost")
            new_line_cost = line_cost - adder_cost
            owner.setValue("TMG_LINECOST", new_line_cost)
            
            logger.debug(className + ": Updated parent - Addr cost: " + str(new_total_addr) +
                        ", Line cost: " + str(new_line_cost) +
                        " (subtracted: " + str(adder_cost) + ")")
    
    except Exception as e:
        logger.error(className + ": Error updating labor on delete", e)
        raise


try:
    update_labor_on_delete()
except Exception as e:
    logger.error(className + ": Error in delete script", e)
    raise


scriptConfig = {
    "autoscript": "TMG_TSADDR.OBJ.DELETE",
    "description": "Update parent labor line totals on address delete (ALM 3328)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSADDR_OBJ_DELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Subtract adder cost from parent labor line totals",
            "objectName": "TMG_TSADDR",
            "save": True,
            "add": False,       # Does not run on add
            "update": False,    # Does not run on update
            "delete": True,     # Only runs on delete
            "afterSave": True   # Runs after save operation (which includes delete)
        }
    ]
}
