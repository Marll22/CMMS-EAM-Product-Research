################################################################################
# Script:
# Action Launch Point - APPLYALL
#
# Launch Point: TMG_OWNER.ACT.APPLYALL
# Object: TMG_OWNER
#
# Author: Converted from Java MBO TMG_Owner
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_Owner.java APPLYALL() method
#                                         Bulk owner assignment to all related records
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
#   Custom action to apply owner value to all related TMG_OWNER records.
#   Sets TMG_OWNER and TMG_APPLYOWNER flag on all related records.
#
# CONVERTED FROM: tmg.app.tmg_owner.TMG_Owner.APPLYALL()
#   Original: Java MBO custom action method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_OWNER")
className = "owner.act.applyall"

try:
    logger.debug(className + ": Entering APPLYALL action")
    
    mboset = mbo.getMboSet("TMG_OWNER")
    
    if mboset is not None:
        owner_value = mbo.getString("TMG_OWNER")
        logger.debug(className + ": Applying owner value: " + str(owner_value))
        
        i = 0
        related_mbo = mboset.getMbo(i)
        
        while related_mbo is not None:
            related_mbo.setValue("TMG_OWNER", owner_value, MboConstants.NOACCESSCHECK)
            related_mbo.setValue("TMG_APPLYOWNER", True, MboConstants.NOACCESSCHECK)
            
            i += 1
            related_mbo = mboset.getMbo(i)
        
        mboset.save()
        logger.debug(className + ": Applied owner to " + str(i) + " records")
    
    logger.debug(className + ": Exiting APPLYALL action")
    
except Exception as e:
    logger.error(className + ": Error in APPLYALL action", e)
    raise

scriptConfig = {
    "autoscript": "TMG_OWNER.ACT.APPLYALL",
    "description": "Apply owner to all related TMG_OWNER records",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_OWNER_ACT_APPLYALL",
            "launchPointType": "ACTION",
            "objectName": "TMG_OWNER",
            "description": "Bulk apply owner value to all related records",
            "active": True
        }
    ]
}
# Object: TMG_OWNER
# Active: True
