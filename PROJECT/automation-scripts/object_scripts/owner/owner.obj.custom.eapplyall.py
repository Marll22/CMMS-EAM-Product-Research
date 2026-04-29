################################################################################
# Script:
# Action Launch Point - EAPPLYALL
#
# Launch Point: TMG_OWNER.ACT.EAPPLYALL
# Object: TMG_OWNER
#
# Author: Converted from Java MBO TMG_Owner
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_Owner.java EAPPLYALL() method
#                                         Bulk engineer assignment to all related records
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
#   Custom action to apply engineer value to all related TMG_OWNER records.
#   Sets TMG_ENGINEER and TMG_ENGTOALL flag on all related records.
#
# CONVERTED FROM: tmg.app.tmg_owner.TMG_Owner.EAPPLYALL()
#   Original: Java MBO custom action method
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.TMG_OWNER")
className = "owner.act.eapplyall"

try:
    logger.debug(className + ": Entering EAPPLYALL action")
    
    mboset = mbo.getMboSet("TMG_OWNER")
    
    if mboset is not None:
        engineer_value = mbo.getString("TMG_ENGINEER")
        logger.debug(className + ": Applying engineer value: " + str(engineer_value))
        
        i = 0
        related_mbo = mboset.getMbo(i)
        
        while related_mbo is not None:
            related_mbo.setValue("TMG_ENGINEER", engineer_value, MboConstants.NOACCESSCHECK)
            related_mbo.setValue("TMG_ENGTOALL", True, MboConstants.NOACCESSCHECK)
            
            i += 1
            related_mbo = mboset.getMbo(i)
        
        mboset.save()
        logger.debug(className + ": Applied engineer to " + str(i) + " records")
    
    logger.debug(className + ": Exiting EAPPLYALL action")
    
except Exception as e:
    logger.error(className + ": Error in EAPPLYALL action", e)
    raise

scriptConfig = {
    "autoscript": "TMG_OWNER.ACT.EAPPLYALL",
    "description": "Apply engineer to all related TMG_OWNER records",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_OWNER_ACT_EAPPLYALL",
            "launchPointType": "ACTION",
            "objectName": "TMG_OWNER",
            "description": "Bulk apply engineer value to all related records",
            "active": True
        }
    ]
}
# Object: TMG_OWNER
# Active: True
