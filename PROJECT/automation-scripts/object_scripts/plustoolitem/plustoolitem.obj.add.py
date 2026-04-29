################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: PLUSTOOLITEM.OBJ.ADD
# Object: TMG_PLUSTOOLITEM
#
# Author: Converted from Java MBO TMG_PlusToolItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusToolItem.java add() method
#                                         Set default values for new tool items
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Tool Management
#
################################################################################
#
# DESCRIPTION:
#   Sets default values when a new tool item is added.
#   Establishes itemtype as TOOL, sets capitalized flag, and controls
#   readonly states for specific fields.
#
# BUSINESS REQUIREMENTS:
#   - Set ITEMTYPE to TOOL (translated to external value)
#   - Set CAPITALIZED to True
#   - Make CAPITALIZED field readonly
#   - Make PLUSCISMTECLASS field readonly
#
# CONVERTED FROM: tmg.plus.app.item.TMG_PlusToolItem.add()
#   Original: Java MBO add() method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSTOOLITEM")
className = "plustoolitem.obj.add"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.info(className + ": Starting add operation")
    
    # Get translator for external value conversion
    translator = mbo.getTranslator()
    
    # Set itemtype to TOOL (use external value translation)
    tool_external = translator.toExternalDefaultValue("ITEMTYPE", "TOOL", mbo)
    mbo.setValue("ITEMTYPE", tool_external, MboConstants.NOVALIDATION_AND_NOACTION)
    logger.info(className + ": Set ITEMTYPE to TOOL (external value: " + str(tool_external) + ")")
    
    # Set capitalized to True
    mbo.setValue("CAPITALIZED", True, MboConstants.NOVALIDATION_AND_NOACTION)
    logger.info(className + ": Set CAPITALIZED to True")
    
    # Make CAPITALIZED field readonly
    mbo.setFieldFlag("CAPITALIZED", MboConstants.READONLY, True)
    logger.info(className + ": Set CAPITALIZED to readonly")
    
    # Make PLUSCISMTECLASS field readonly
    mbo.setFieldFlag("PLUSCISMTECLASS", MboConstants.READONLY, True)
    logger.info(className + ": Set PLUSCISMTECLASS to readonly")
    
    logger.info(className + ": Add operation completed successfully")
    
except Exception as e:
    logger.error(className + ": Error during add operation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSTOOLITEM.OBJ.ADD",
    "description": "Set default values for new tool items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO",
    "add": True,
    "update": False,
    "delete": False,
    "beforeSave": False
}
