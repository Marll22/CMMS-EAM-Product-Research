################################################################################
# Script: incident.obj.save.py
# Object Launch Point - SAVE
#
# Launch Point: INCIDENT.OBJ.SAVE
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
#   Handle INCIDENT save and status change events. Manages status transitions,
#   approval workflow, actualfinish timestamps, and readonly flag management.
#
# BUSINESS REQUIREMENTS:
#   - When returning to INPROG from APPROVED, remove approval and set editable
#   - Set actualfinish timestamp when moving to APPROVED or CLOSED status
#   - Set record readonly when status becomes APPROVED
#   - Handle manager review requirements based on org and priority
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule ID: 0431606795219414842, 0543495087317543400
#   TRM Event: OnStatusChange (aftermaximo="true"), OnAppValidate
#   appfamily: INCIDENT
#   Original JS: Status change logic, approval management, actualfinish setting
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer
from java.util import Date

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "incident.obj.save"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing INCIDENT save event")
    
    # Get current and initial values
    status = mbo.getString("STATUS")
    status_initial = mbo.getString("STATUS", MboConstants.INITIALVALUE)
    orgid = mbo.getString("ORGID")
    reportedpriority = mbo.getInt("REPORTEDPRIORITY")
    internalpriority = mbo.getInt("INTERNALPRIORITY")
    tmg_critique = mbo.getString("TMG_CRITIQUE")
    actualfinish = mbo.getDate("ACTUALFINISH")
    
    # Rule 1: When returning to INPROG from APPROVED, remove approval
    if status == "INPROG" and status_initial == "APPROVED":
        mbo.setFlag(MboConstants.READONLY, False)
        mbo.setValueNull("TMG_MANAGER", MboConstants.NOACCESSCHECK)
        mbo.setValueNull("TMG_MANDATE", MboConstants.NOACCESSCHECK)
        logger.debug(className + ": Status changed from APPROVED to INPROG - removed approval")
    
    # Rule 2: Set actualfinish when moving to APPROVED or CLOSED (if not already set)
    if actualfinish is None and (status == "APPROVED" or status == "CLOSED"):
        current_date = MXServer.getMXServer().getDate()
        mbo.setValue("ACTUALFINISH", current_date, MboConstants.NOACCESSCHECK)
        logger.debug(className + ": Set ACTUALFINISH to current date for status: " + status)
    
    # Rule 3: Set record readonly when status is APPROVED
    if status == "APPROVED":
        mbo.setFlag(MboConstants.READONLY, True)
        logger.debug(className + ": Record set to readonly - status is APPROVED")
    
    # Rule 4: Manager review logic for ORG1 org (OnAppValidate equivalent)
    if orgid == "ORG1":
        if status in ["NEW", "INPROG"]:
            if reportedpriority == 4 and internalpriority == 2 and tmg_critique == "MREVAL":
                # Turn off manager review requirement
                mbo.setValue("TMG_MANREVREQ", False, MboConstants.NOACCESSCHECK)
                logger.debug(className + ": TMG_MANREVREQ set to false for Priority 4 MREVAL")
    
    logger.debug(className + ": INCIDENT save event processed successfully")

except Exception as e:
    logger.error(className + ": Error processing INCIDENT save event: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INCIDENT.OBJ.SAVE",
    "description": "Handle INCIDENT status changes and save logic",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INCIDENT_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Process status changes and save logic for INCIDENT",
            "objectName": "INCIDENT",
            "save": True,
            "add": False,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
