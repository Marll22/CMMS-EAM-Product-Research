################################################################################
# Script: tmg_ffgroups.obj.candelete.py
# Object Launch Point - DELETE
#
# Launch Point: TMG_FFGROUPS.OBJ.CANDELETE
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
#   Validate deletion of TMG_FFGROUPS record. Prevent deletion if parent INCIDENT
#   is in CLOSED status (historical record protection).
#
# BUSINESS REQUIREMENTS:
#   - Cannot delete FF Groups records when parent INCIDENT is CLOSED
#   - Historical data integrity must be maintained
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule ID: 04243447062974777687
#   TRM Event: OnDelete
#   appfamily: TMG_FFGROUPS
#   Original JS: Check owner status and throw error if CLOSED
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "tmg_ffgroups.obj.candelete"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Validating TMG_FFGROUPS deletion")
    
    # Get owner (parent INCIDENT) record
    owner = mbo.getOwner()
    
    if owner:
        owner_status = owner.getString("STATUS")
        owner_ticketid = owner.getString("TICKETID")
        
        # If owner is CLOSED, prevent deletion
        if owner_status == "CLOSED":
            error_msg = "Ticket " + owner_ticketid + " is in history and must remain unchanged"
            logger.error(className + ": " + error_msg)
            raise MXApplicationException("incident", "history_readonly", [owner_ticketid])
    
    logger.debug(className + ": TMG_FFGROUPS deletion validation passed")

except MXApplicationException as e:
    # Re-raise Maximo exceptions
    raise
except Exception as e:
    logger.error(className + ": Error validating TMG_FFGROUPS deletion: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_FFGROUPS.OBJ.CANDELETE",
    "description": "Prevent deletion of FF Groups when parent INCIDENT is CLOSED",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_FFGROUPS_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate deletion based on parent INCIDENT status",
            "objectName": "TMG_FFGROUPS",
            "save": False,
            "add": False,
            "update": False,
            "delete": True,
            "beforeSave": True
        }
    ]
}
