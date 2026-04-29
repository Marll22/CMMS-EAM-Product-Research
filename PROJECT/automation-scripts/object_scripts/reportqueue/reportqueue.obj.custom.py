################################################################################
# Script:
# Action Launch Point - CHANGESTATUS
#
# Launch Point: TMG_REPORTQUEUE.ACT.CHANGESTATUS
# Object: TMG_REPORTQUEUE
#
# Author: Converted from Java MBO TMG_ReportQueue
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_ReportQueue.java changeStatus() method
#                                         B-42877: DPA status workflow management
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Good
# - Business Area: Reporting/DPA
#
################################################################################
#
# DESCRIPTION:
#   Custom action to change status of a DPA record with validation.
#   Enforces status workflow rules and error message requirements.
#
# BUSINESS REQUIREMENTS (B-42877):
#   - Validate status transitions (RECEIVED → PROCESSED/ERROR/RETRY)
#   - PROCESSED status cannot have error text
#   - ERROR/RETRY status must have error text
#   - Cannot reset to RECEIVED status
#   - Auto-update TMG_STATUSDATE on status change
#
# CONVERTED FROM: tmg.app.tmg_reportqueue.TMG_ReportQueue.changeStatus()
#   Original: Java MBO custom method
#   TR: B-42877
#
################################################################################

from psdi.util import MXApplicationException
from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_REPORTQUEUE")
className = "reportqueue.act.changestatus"

# Status workflow constants
STATUS_RECEIVED = "RECEIVED"
STATUS_PROCESSED = "PROCESSED"
STATUS_ERROR = "ERROR"
STATUS_RETRY = "RETRY"

try:
    logger.debug(className + ": Entering CHANGESTATUS action")
    
    # Get parameters from scriptVariables
    newStatus = scriptVariables.get("newStatus")
    errorText = scriptVariables.get("errorText")
    
    currentDate = mbo.getMXServer().getDate()
    
    if newStatus is None or len(newStatus.strip()) == 0:
        # Null status is not allowed
        params = [str(newStatus)]
        raise MXApplicationException("DPA", "nullSataus", params)
    
    current_status = mbo.getString("TMG_STATUS")
    
    if current_status.upper() == newStatus.upper():
        # Status already exists
        params = [newStatus]
        raise MXApplicationException("DPA", "statusAlreadyExist", params)
    
    if newStatus.upper() == "PROCESSED":
        if errorText is not None and len(errorText.strip()) > 0:
            # PROCESSED status cannot have an error message
            params = [newStatus]
            raise MXApplicationException("DPA", "nullError", params)
        
        mbo.setValue("TMG_STATUS", newStatus, MboConstants.NOACCESSCHECK)
        mbo.setValue("TMG_STATUSDATE", currentDate, MboConstants.NOACCESSCHECK)
        
    elif newStatus.upper() in ["ERROR", "RETRY"]:
        if errorText is None or len(errorText.strip()) == 0:
            # RETRY or ERROR status also requires an error message
            params = [newStatus]
            raise MXApplicationException("DPA", "errorReq", params)
        
        mbo.setValue("TMG_STATUS", newStatus, MboConstants.NOACCESSCHECK)
        mbo.setValue("TMG_ERRORTEXT", errorText, MboConstants.NOACCESSCHECK)
        mbo.setValue("TMG_STATUSDATE", currentDate, MboConstants.NOACCESSCHECK)
        
    elif newStatus.upper() == "RECEIVED":
        # Existing record cannot be reset to RECEIVED status
        params = [newStatus]
        raise MXApplicationException("DPA", "recvStatus", params)
        
    else:
        # Not a valid status
        params = [newStatus]
        raise MXApplicationException("DPA", "notValidStatus", params)
    
    logger.debug(className + ": Exiting CHANGESTATUS action")
    
except Exception as e:
    logger.error(className + ": Error in CHANGESTATUS action", e)
    raise

scriptConfig = {
    "autoscript": "TMG_REPORTQUEUE.ACT.CHANGESTATUS",
    "description": "Change status of DPA record with validation (B-42877)",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_REPORTQUEUE_ACT_CHANGESTATUS",
            "launchPointType": "ACTION",
            "objectName": "TMG_REPORTQUEUE",
            "description": "Custom action to change status with DPA workflow validation",
            "active": True
        }
    ],
    "scriptVariables": [
        {
            "varname": "newStatus",
            "description": "New status value (PROCESSED/ERROR/RETRY)",
            "vartype": "IN"
        },
        {
            "varname": "errorText",
            "description": "Error message text (required for ERROR/RETRY)",
            "vartype": "IN"
        }
    ]
}
