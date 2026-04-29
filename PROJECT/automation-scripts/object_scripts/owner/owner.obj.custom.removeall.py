################################################################################
# Script:
# Action Launch Point - REMOVEALL
#
# Launch Point: TMG_OWNER.ACT.REMOVEALL
# Object: TMG_OWNER
#
# Author: Converted from Java MBO TMG_Owner
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_Owner.java REMOVEALL() method
#                                         Bulk owner removal from all related records
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Good
# - Business Area: Owner Management
#
################################################################################
#
# DESCRIPTION:
#   Custom action to remove owner value from all related TMG_OWNER records.
#   Clears TMG_OWNER and TMG_APPLYOWNER flag on all related records.
#
# CONVERTED FROM: tmg.app.tmg_owner.TMG_Owner.REMOVEALL()
#   Original: Java MBO custom action method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_OWNER")
className = "owner.act.removeall"

try:
    logger.debug(className + ": Entering REMOVEALL action")
    
    mboset = mbo.getMboSet("TMG_OWNER")
    
    if mboset is not None:
        logger.debug(className + ": Removing owner from all related records")
        
        i = 0
        related_mbo = mboset.getMbo(i)
        
        while related_mbo is not None:
            related_mbo.setValueNull("TMG_OWNER", MboConstants.NOACCESSCHECK)
            related_mbo.setValue("TMG_APPLYOWNER", False, MboConstants.NOACCESSCHECK)
            
            i += 1
            related_mbo = mboset.getMbo(i)
        
        mboset.save()
        logger.debug(className + ": Removed owner from " + str(i) + " records")
    
    logger.debug(className + ": Exiting REMOVEALL action")
    
except Exception as e:
    logger.error(className + ": Error in REMOVEALL action", e)
    raise

scriptConfig = {
    "autoscript": "TMG_OWNER.ACT.REMOVEALL",
    "description": "Remove owner from all related TMG_OWNER records",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_OWNER_ACT_REMOVEALL",
            "launchPointType": "ACTION",
            "objectName": "TMG_OWNER",
            "description": "Bulk remove owner value from all related records",
            "active": True
        }
    ]
}
# Object: TMG_OWNER
# Active: True
