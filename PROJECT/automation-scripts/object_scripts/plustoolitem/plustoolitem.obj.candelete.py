################################################################################
# Script:
# Object Launch Point - CAN DELETE
#
# Launch Point: PLUSTOOLITEM.OBJ.CANDELETE
# Object: TMG_PLUSTOOLITEM
#
# Author: Converted from Java MBO TMG_PlusToolItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusToolItem.java canDelete() method
#                                         Validate deletion restrictions
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Tool Management
#
################################################################################
#
# DESCRIPTION:
#   Validates that a tool item can be deleted by checking for references in
#   data sheets, work orders, and job plans. Prevents deletion if tool is
#   referenced in active records.
#
# BUSINESS REQUIREMENTS:
#   - Check for PLUSCTLASSETSLINK (data sheet) references
#     * Error: "plusctool/noDeleteDataSheet" if exists
#   - Check for WPTOOL (work order tool) references
#     * Error: "tool/refwoCannotDelete" if exists
#   - Check for JOBTOOL (job plan tool) references
#     * Error: "tool/refjpCannotDelete" if exists
#   - Only allow deletion if no references found
#
# CONVERTED FROM: tmg.plus.app.item.TMG_PlusToolItem.canDelete()
#   Original: Java MBO canDelete() method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSTOOLITEM")
className = "plustoolitem.obj.candelete"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.info(className + ": Starting canDelete validation")
    
    # Check for data sheet references (PLUSCTLASSETSLINK)
    plusctl_set = mbo.getMboSet("PLUSCTLASSETSLINK")
    if not plusctl_set.isEmpty():
        logger.warn(className + ": Cannot delete - tool has data sheet references")
        raise MXApplicationException("plusctool", "noDeleteDataSheet")
    
    logger.info(className + ": No data sheet references found")
    
    # Check for work order tool references (WPTOOL)
    wptool_set = mbo.getMboSet("$wptool", "WPTOOL", "itemnum = :itemnum and itemsetid = :itemsetid")
    if not wptool_set.isEmpty():
        logger.warn(className + ": Cannot delete - tool referenced in work orders")
        raise MXApplicationException("tool", "refwoCannotDelete")
    
    logger.info(className + ": No work order references found")
    
    # Check for job plan tool references (JOBTOOL)
    jptool_set = mbo.getMboSet("$jptool", "JOBTOOL", "itemnum = :itemnum and itemsetid = :itemsetid")
    if not jptool_set.isEmpty():
        logger.warn(className + ": Cannot delete - tool referenced in job plans")
        raise MXApplicationException("tool", "refjpCannotDelete")
    
    logger.info(className + ": No job plan references found")
    logger.info(className + ": canDelete validation passed")
    
except MXApplicationException as e:
    # Re-raise Maximo exceptions
    raise
except Exception as e:
    logger.error(className + ": Error during canDelete validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSTOOLITEM.OBJ.CANDELETE",
    "description": "Validate tool item deletion restrictions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO"
}
