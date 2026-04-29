################################################################################
# Script: pluspoterm.obj.delete.py
# Object: TMG_PLUSPOTERM
# Launch Point: Object (DELETE)
#
# Author: Converted from Java MBO TMG_PlusPOTerm
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusPOTerm.java delete()
#                                         CC5080564-1: PO term deletion with bypass
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Purchase Order/Contract Terms
#
################################################################################
#
# DESCRIPTION:
#   Overrides delete method to use NOACCESSCHECK flag
#   Ensures PO terms can be deleted regardless of normal access restrictions.
#   Called during PO modifications when terms are updated or removed.
#
# BUSINESS REQUIREMENTS (CC5080564-1: PO Term Management):
#   - Use NOACCESSCHECK to bypass normal access restrictions
#   - Allow PO term deletion even when locked for editing
#   - Supports PO term updates and revisions
#
# CONVERTED FROM: tmg.plus.app.po.TMG_PlusPOTerm.delete(long accessModifier)
#   Original: Java MBO delete() method with NOACCESSCHECK
#   CC: 5080564-1 - PO Term table updates
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSPOTERM")
className = "pluspoterm.obj.delete"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Delete with NOACCESSCHECK flag to bypass access control restrictions
    mbo.delete(MboConstants.NOACCESSCHECK)
    logger.debug(className + ": PO term deleted successfully with NOACCESSCHECK flag")

except Exception as e:
    logger.error(className + ": Error deleting PO term: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSPOTERM.OBJ.DELETE",
    "description": "Delete PO term with NOACCESSCHECK flag (CC5080564-1: PO Term Management)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_PLUSPOTERM_OBJ_DELETE",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Delete: Remove PO term with access bypass flag",
        "objectName": "TMG_PLUSPOTERM",
        "save": False,
        "afterSave": False,
        "add": False,
        "update": False,
        "delete": True,
        "init": False
    }]
}
