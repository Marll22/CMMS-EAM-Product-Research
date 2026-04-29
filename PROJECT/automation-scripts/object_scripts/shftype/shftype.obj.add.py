################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: SHFTYPE.OBJ.ADD
# Object: TMG_SHFTYPE
#
# Author: Converted from Java MBO TMG_Shftype
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_Shftype.java add()
#                                         SC-9.2: Auto-populate orgid from parent
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory / Financial
#
################################################################################
#
# DESCRIPTION:
#   Automatically populates the tmg_orgid field when a new store handling fee
#   type record is created. Inherits the organization ID from the owning MBO
#   to ensure proper organizational context for the fee type.
#
# BUSINESS REQUIREMENTS (SC-9.2 Store Handling Fees):
#   - Auto-populate tmg_orgid from parent/owner MBO
#   - Ensure organizational context is maintained
#   - Support store handling fee type configuration by organization
#
# CONVERTED FROM: tmg.app.inventory.TMG_Shftype.add()
#   Original: Java MBO add() method
#   Related: customAdd() helper method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_SHFTYPE")
className = "shftype.obj.add"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Get owner MBO and populate orgid
    owner = mbo.getOwner()
    
    if owner is not None:
        # Copy orgid from parent to child
        # NOACCESSCHECK | NOVALIDATION
        orgid = owner.getString("orgid")
        mbo.setValue("tmg_orgid", orgid, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
        
        logger.debug(className + ": Set tmg_orgid to " + orgid + " from owner")
    else:
        logger.warn(className + ": No owner found, tmg_orgid not populated")
    
except Exception as e:
    logger.error(className + ": Error populating tmg_orgid", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SHFTYPE.OBJ.ADD",
    "description": "Auto-populate tmg_orgid for store handling fee type (SC-9.2)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "SHFTYPE_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Populate orgid when store handling fee type added",
        "objectName": "TMG_SHFTYPE",
        "save": True,
        "add": True,
        "update": False,
        "delete": False,
        "afterSave": True
    }]
}
