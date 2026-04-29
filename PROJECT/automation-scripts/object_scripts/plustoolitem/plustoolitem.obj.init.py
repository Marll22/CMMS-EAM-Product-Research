################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: PLUSTOOLITEM.OBJ.INIT
# Object: TMG_PLUSTOOLITEM
#
# Author: Converted from Java MBO TMG_PlusToolItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusToolItem.java init() method
#                                         ALM 4388, 4389, PPM 32842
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
#   Controls field readonly states based on tool item state and MTE classification.
#   Manages the OUTSIDE field based on ITEMORGINFO existence and PLUSCISMTECLASS
#   field based on PLUSCISMTE flag.
#
# BUSINESS REQUIREMENTS (ALM 4388, 4389, PPM 32842):
#   - For existing tools (not toBeAdded):
#     * If ITEMORGINFO is empty, make OUTSIDE field editable
#     * If ITEMORGINFO exists, make OUTSIDE field readonly
#     * If PLUSCISMTE is False, make PLUSCISMTECLASS readonly
#     * If PLUSCISMTE is True, make PLUSCISMTECLASS editable
#
# CONVERTED FROM: tmg.plus.app.item.TMG_PlusToolItem.init()
#   Original: Java MBO init() method
#   TR: ALM 4388, 4389, PPM 32842
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSTOOLITEM")
className = "plustoolitem.obj.init"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.info(className + ": Starting init operation")
    
    # Only process for existing records
    if not mbo.toBeAdded():
        try:
            # Check ITEMORGINFO existence to control OUTSIDE field
            itemorginfo_set = mbo.getMboSet("ITEMORGINFO")
            
            if itemorginfo_set.isEmpty():
                # No org info exists, allow editing OUTSIDE
                mbo.setFieldFlag("OUTSIDE", MboConstants.READONLY, False)
                logger.info(className + ": Set OUTSIDE to editable (no ITEMORGINFO)")
            else:
                # Org info exists, make OUTSIDE readonly
                mbo.setFieldFlag("OUTSIDE", MboConstants.READONLY, True)
                logger.info(className + ": Set OUTSIDE to readonly (ITEMORGINFO exists)")
        except Exception as e:
            logger.error(className + ": Error checking ITEMORGINFO", e)
        
        try:
            # Check PLUSCISMTE flag to control PLUSCISMTECLASS field
            is_mte = mbo.getBoolean("PLUSCISMTE")
            
            if not is_mte:
                # Not MTE, make PLUSCISMTECLASS readonly
                mbo.setFieldFlag("PLUSCISMTECLASS", MboConstants.READONLY, True)
                logger.info(className + ": Set PLUSCISMTECLASS to readonly (not MTE)")
            else:
                # Is MTE, allow editing PLUSCISMTECLASS
                mbo.setFieldFlag("PLUSCISMTECLASS", MboConstants.READONLY, False)
                logger.info(className + ": Set PLUSCISMTECLASS to editable (is MTE)")
        except Exception as e:
            logger.error(className + ": Error checking PLUSCISMTE", e)
    
    logger.info(className + ": Init operation completed successfully")
    
except Exception as e:
    logger.error(className + ": Error during init operation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSTOOLITEM.OBJ.INIT",
    "description": "Control field readonly states for tool items (ALM 4388, 4389, PPM 32842)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO"
}
