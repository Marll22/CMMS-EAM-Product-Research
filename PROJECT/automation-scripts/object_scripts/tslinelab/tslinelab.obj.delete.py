# ============================================================================
# Script: tslinelab.obj.delete.py
# Object: TMG_TSLINELAB
# Launch Point: Object (DELETE - afterSave with delete flag)
# 
# Description:
# Delete labor line with address cleanup and parent TS total cost update
#
# Converted From:
# Java Class: tmg.app.clr.TMG_TslineLab.java
# Method: delete(long)
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TSLINELAB_OBJ_DELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_TSLINELAB
#   Save: Yes
#   Add: No
#   Update: No
#   Delete: Yes
#   After Save: Yes
#
# Script Settings:
#   Script Name: TMG_TSLINELAB.OBJ.DELETE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       ALM 3328: Fixed total cost calculation on delete
#                       TR019335: PO number field protection
# ============================================================================

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSLINELAB")
className = "tslinelab.obj.delete"

# Delete labor line with address cleanup and cost update.
#
# Business Rules (ALM 3328):
# - Delete all associated address records (TMG_TSLINELAB_TSADDR)
# - Update parent TS total cost: subtract line cost from TS total
# - Update PO number field protection (TR019335)
# - Formula: New TS Total = Old TS Total - Line Cost
#
# TR/ALM References:
# - ALM 3328: Fixed delete method so TS total is correct
# - TR019335: PO number field protection logic

logger.debug(className + ": Deleting labor line")

try:
    # Get line cost before deletion
    line_cost = mbo.getDouble("tmg_linecost")
    
    # Delete associated address records
    addr_set = mbo.getMboSet("TMG_TSLINELAB_TSADDR")
    if addr_set is not None:
        addr_set.deleteAll(MboConstants.NOACCESSCHECK)
        logger.debug(className + ": Deleted address records")
    
    # Update parent timesheet total cost
    owner = mbo.getOwner()
    if owner is not None:
        old_total = owner.getDouble("tmg_totalcost")
        new_total = old_total - line_cost
        owner.setValue("tmg_totalcost", new_total, MboConstants.NOVALIDATION)
        
        logger.debug(className + ": Updated TS total cost: " + str(old_total) + 
                    " - " + str(line_cost) + " = " + str(new_total))
        
        # Update PO number field protection (TR019335)
        # Check if any non-deleted lines remain
        has_lines = False
        
        # Check labor lines
        lab_set = mbo.getThisMboSet()
        if lab_set is not None:
            for i in range(lab_set.count()):
                lab_mbo = lab_set.getMbo(i)
                if lab_mbo is not None and not lab_mbo.toBeDeleted():
                    has_lines = True
                    break
        
        # Check extra lines if no labor lines found
        if not has_lines:
            extra_set = owner.getMboSet("TMG_TS_TSLINE")
            if extra_set is not None:
                for i in range(extra_set.count()):
                    extra_mbo = extra_set.getMbo(i)
                    if extra_mbo is not None and not extra_mbo.toBeDeleted():
                        has_lines = True
                        break
                extra_set.close()
        
        # Update PO number field protection
        owner.setFieldFlag("tmg_ponum", MboConstants.READONLY, has_lines)
        logger.debug(className + ": PO number readonly: " + str(has_lines))
    
    logger.debug(className + ": Labor line deleted successfully")

except Exception as e:
    logger.error(className + ": Error deleting labor line - " + str(e))
    raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG_TSLINELAB.OBJ.DELETE",
    "description": "Delete labor line with address cleanup and TS cost update (ALM 3328)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSLINELAB_OBJ_DELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Cleanup addresses and update parent TS total cost on delete",
            "objectName": "TMG_TSLINELAB",
            "save": True,
            "add": False,       # Does not run on add
            "update": False,    # Does not run on update
            "delete": True,     # Only runs on delete
            "afterSave": True   # Runs after save operation (which includes delete)
        }
    ]
}
