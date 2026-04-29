################################################################################
# Script:
# Object Launch Point - SAVE afterSave
#
# Launch Point: TMG_PLUSPOTERM.OBJ.ADD
# Object: TMG_PLUSPOTERM
#
# Author: Converted from Java MBO TMG_PlusPOTerm
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_PlusPOTerm.java add()
#                                         CC5080564-1: PO term table updates
#                                         ALM-3178: Set revision number on add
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
#   Automatically populates PO term record fields when a new term is added to a
#   purchase order. Sets PO number, sequence number, edit flag, send-to-vendor
#   flag, and revision number from the parent PO.
#
# BUSINESS REQUIREMENTS (CC5080564-1, ALM-3178: PO Term Management):
#   - Auto-populate ponum from parent purchase order
#   - Set canedit flag to true for new terms
#   - Generate unique sequence number for term ordering
#   - Set sendtovendor flag to true by default
#   - Copy revision number from parent PO (ALM-3178)
#   - All fields set with flag 11 (NOACCESSCHECK | NOVALIDATION_AND_NOACTION)
#
# CONVERTED FROM: tmg.plus.app.po.TMG_PlusPOTerm.add()
#   Original: Java MBO add() method
#   CC: 5080564-1 - PO Term table updates
#   ALM: 3178 - Revision number tracking
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSPOTERM")
className = "pluspoterm.obj.add"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Get the parent PO owner
    owner = mbo.getOwner()
    
    if owner is None:
        logger.error(className + ": No parent PO found for TMG_PLUSPOTERM record")
        raise MXApplicationException("po", "needpotomodify")
    
    # Set PO number from parent
    # NOACCESSCHECK | NOVALIDATION_AND_NOACTION
    ponum = owner.getString("ponum")
    mbo.setValue("ponum", ponum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    logger.debug(className + ": Set ponum to " + ponum)
    
    # Set canedit flag to true (allow term editing)
    mbo.setValue("canedit", True, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    logger.debug(className + ": Set canedit to true")
    
    # Generate and set sequence number for term ordering
    seqnum = mbo.generateSeqNumID()
    mbo.setValue("seqnum", seqnum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    logger.debug(className + ": Generated seqnum " + str(seqnum))
    
    # Set sendtovendor flag to true by default
    mbo.setValue("sendtovendor", True, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    logger.debug(className + ": Set sendtovendor to true")
    
    # Set revision number from parent PO (ALM-3178)
    revisionnum = owner.getInt("revisionnum")
    mbo.setValue("revisionnum", revisionnum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    logger.debug(className + ": Set revisionnum to " + str(revisionnum))
    
    logger.debug(className + ": Successfully populated PO term fields for PO " + ponum + 
                ", seqnum " + str(seqnum))
    
except MXApplicationException as e:
    logger.error(className + ": Application error populating PO term fields", e)
    raise
except Exception as e:
    logger.error(className + ": Unexpected error populating PO term fields", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSPOTERM.OBJ.ADD",
    "description": "Auto-populate PO term fields from parent PO (CC5080564-1, ALM-3178: PO Term Management)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_PLUSPOTERM_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Populate PO term fields from parent PO on add",
        "objectName": "TMG_PLUSPOTERM",
        "save": True,
        "afterSave": True,
        "add": True,
        "update": False,
        "delete": False
    }]
}
