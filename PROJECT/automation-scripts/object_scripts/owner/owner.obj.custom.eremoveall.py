################################################################################
# Script:
# Action Launch Point - EREMOVEALL
#
# Launch Point: TMG_OWNER.ACT.EREMOVEALL
# Object: TMG_OWNER
#
# Author: Converted from Java MBO TMG_Owner
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_Owner.java EREMOVEALL() method
#                                         Bulk engineer removal from all related records
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Good
# - Business Area: Engineer Management
#
################################################################################
#
# DESCRIPTION:
#   Custom action to remove engineer value from all related TMG_OWNER records.
#   Clears TMG_ENGINEER and TMG_ENGTOALL flag on all related records.
#
# CONVERTED FROM: tmg.app.tmg_owner.TMG_Owner.EREMOVEALL()
#   Original: Java MBO custom action method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_OWNER")
className = "owner.act.eremoveall"

try:
    logger.debug(className + ": Entering EREMOVEALL action")
    
    mboset = mbo.getMboSet("TMG_OWNER")
    
    if mboset is not None:
        logger.debug(className + ": Removing engineer from all related records")
        
        i = 0
        related_mbo = mboset.getMbo(i)
        
        while related_mbo is not None:
            related_mbo.setValueNull("TMG_ENGINEER", MboConstants.NOACCESSCHECK)
            related_mbo.setValue("TMG_ENGTOALL", False, MboConstants.NOACCESSCHECK)
            
            i += 1
            related_mbo = mboset.getMbo(i)
        
        mboset.save()
        logger.debug(className + ": Removed engineer from " + str(i) + " records")
    
    logger.debug(className + ": Exiting EREMOVEALL action")
    
except Exception as e:
    logger.error(className + ": Error in EREMOVEALL action", e)
    raise

scriptConfig = {
    "autoscript": "TMG_OWNER.ACT.EREMOVEALL",
    "description": "Remove engineer from all related TMG_OWNER records",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_OWNER_ACT_EREMOVEALL",
            "launchPointType": "ACTION",
            "objectName": "TMG_OWNER",
            "description": "Bulk remove engineer value from all related records",
            "active": True
        }
    ]
}
# Object: TMG_OWNER
# Active: True
