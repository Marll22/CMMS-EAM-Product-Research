################################################################################
# Script: incident.obj.validate.py
# Object Launch Point - VALIDATE
#
# Launch Point: INCIDENT.OBJ.VALIDATE
# Object: INCIDENT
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
#   Validate INCIDENT record before save/update. Ensures internal priority is
#   provided for ORG1 org Priority 4 Technical Evaluations.
#
# BUSINESS REQUIREMENTS:
#   - For ORG1 org, Priority 4 TEs must have Internal Priority set
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule ID: 0543495266675263000
#   TRM Event: OnAppValidate
#   appfamily: INCIDENT
#   Original JS: Validation check for internal priority requirement
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "incident.obj.validate"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Validating INCIDENT record")
    
    # Get record values
    orgid = mbo.getString("ORGID")
    reportedpriority = mbo.getInt("REPORTEDPRIORITY")
    internalpriority_null = mbo.isNull("INTERNALPRIORITY")
    
    # Rule 1: ORG1 org Priority 4 must have internal priority
    if orgid == "ORG1" and reportedpriority == 4 and internalpriority_null:
        error_msg = "An Internal Priority is Required for all Reported Priority 4 Technical Evaluations"
        logger.error(className + ": " + error_msg)
        raise MXApplicationException("incident", "internalpriority_required", [])
    
    logger.debug(className + ": INCIDENT validation passed")

except MXApplicationException as e:
    # Re-raise Maximo exceptions
    raise
except Exception as e:
    logger.error(className + ": Error validating INCIDENT record: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INCIDENT.OBJ.VALIDATE",
    "description": "Validate INCIDENT internal priority requirements",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INCIDENT_OBJ_VALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate INCIDENT record before save",
            "objectName": "INCIDENT",
            "validate": True
        }
    ]
}
