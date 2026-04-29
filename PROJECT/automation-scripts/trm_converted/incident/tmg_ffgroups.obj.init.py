################################################################################
# Script: tmg_ffgroups.obj.init.py
# Object Launch Point - INIT
#
# Launch Point: TMG_FFGROUPS.OBJ.INIT
# Object: TMG_FFGROUPS
#
# Author: TRM Conversion
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-12  TRM Conversion             Initial conversion from incident_rules.xml
#
################################################################################
#
# DESCRIPTION:
#   Initialize TMG_FFGROUPS child record. Set readonly based on parent INCIDENT
#   status - if parent is CLOSED, child records should be readonly.
#
# BUSINESS REQUIREMENTS:
#   - FF Groups records readonly when parent INCIDENT is CLOSED
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule ID: 04243447062974477648
#   TRM Event: OnInit
#   appfamily: TMG_FFGROUPS
#   Original JS: Check owner status and set readonly flag
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "tmg_ffgroups.obj.init"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Initializing TMG_FFGROUPS record")
    
    # Get owner (parent INCIDENT) record
    owner = mbo.getOwner()
    
    if owner:
        owner_status = owner.getString("STATUS")
        
        # If owner is CLOSED, make this record readonly
        if owner_status == "CLOSED":
            mbo.setFlag(MboConstants.READONLY, True)
            logger.debug(className + ": TMG_FFGROUPS set to readonly - parent INCIDENT is CLOSED")
        else:
            mbo.setFlag(MboConstants.READONLY, False)
            logger.debug(className + ": TMG_FFGROUPS set to editable - parent INCIDENT is " + owner_status)
    
    logger.debug(className + ": TMG_FFGROUPS initialized successfully")

except Exception as e:
    logger.error(className + ": Error initializing TMG_FFGROUPS: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_FFGROUPS.OBJ.INIT",
    "description": "Initialize TMG_FFGROUPS based on parent INCIDENT status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_FFGROUPS_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set readonly flag based on parent INCIDENT status",
            "objectName": "TMG_FFGROUPS",
            "initializeValue": True
        }
    ]
}
