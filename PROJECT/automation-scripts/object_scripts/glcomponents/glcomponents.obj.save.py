################################################################################
# Script: glcomponents.obj.save.py
# Object Launch Point - SAVE
#
# Launch Point: GLCOMPONENTS.OBJECT.SAVE
# Object: TMG_GLCOMPONENTS
#
# Author: Converted from Java MBO TMG_GLComponents
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_GLComponents.java modify() method
#                                         TR15263: GL Components active flag logic
#                                         TR18830: Active/Deactivate COA based on dates
#                                         ALM162: Moved code from changeActive to modify
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Financial
#
################################################################################
#
# DESCRIPTION:
#   Updates the ACTIVE flag of GL Components based on TMG_STARTDATE and TMG_ENDDATE
#   values. This logic determines whether a GL Component should be active based on
#   the current system date falling within the start/end date range.
#
# BUSINESS REQUIREMENTS (TR15263, TR18830, ALM162):
#   - Set ACTIVE=false if no start date and no end date
#   - Set ACTIVE=true if current date is after start date (no end date)
#   - Set ACTIVE=false if current date is before start date (no end date)
#   - Set ACTIVE=true if current date is before end date (no start date)
#   - Set ACTIVE=false if current date is after end date (no start date)
#   - Set ACTIVE=true if current date is between start and end dates (both provided)
#   - Set ACTIVE=false if current date is outside start/end date range
#   - TR18830: Activating/Deactivating COA is done on save based on ACTIVE flag
#
# CONVERTED FROM: tmg.app.financial.TMG_GLComponents.modify()
#   Original: Java MBO modify() method
#   TR: TR15263, TR18830
#   ALM: ALM162
#
################################################################################

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory
from java.util import Date

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.GLCOMPONENTS")
className = "glcomponents.obj.save"

try:
    # Only process if this is a new record or if start/end dates have been modified
    if (mbo.toBeAdded() or 
        mbo.getMboValue("TMG_STARTDATE").isModified() or 
        mbo.getMboValue("TMG_ENDDATE").isModified()):
        
        # Get current system date
        sysDate = MXServer.getMXServer().getDate()
        startDate = mbo.getDate("TMG_STARTDATE")
        endDate = mbo.getDate("TMG_ENDDATE")
        
        activeFlag = False  # Default to inactive
        
        # Case 1: Both start and end dates are null
        if startDate is None and endDate is None:
            activeFlag = False
            logger.debug(className + ": No start/end dates - setting ACTIVE=false")
        
        # Case 2: Only end date is null
        elif endDate is None and startDate is not None:
            if sysDate.before(startDate):
                activeFlag = False
                logger.debug(className + ": Before start date - setting ACTIVE=false")
            else:
                activeFlag = True
                logger.debug(className + ": After start date - setting ACTIVE=true")
        
        # Case 3: Only start date is null
        elif startDate is None and endDate is not None:
            if sysDate.before(endDate):
                activeFlag = True
                logger.debug(className + ": Before end date - setting ACTIVE=true")
            else:
                activeFlag = False
                logger.debug(className + ": After end date - setting ACTIVE=false")
        
        # Case 4: Both start and end dates are provided
        elif startDate is not None and endDate is not None:
            # Add 1 day to end date for comparison (to include the end date itself)
            adjustedEndDate = Date(endDate.getTime())
            adjustedEndDate.setDate(adjustedEndDate.getDate() + 1)
            
            if sysDate.after(startDate) and sysDate.before(adjustedEndDate):
                activeFlag = True
                logger.debug(className + ": Within date range - setting ACTIVE=true")
            else:
                activeFlag = False
                logger.debug(className + ": Outside date range - setting ACTIVE=false")
        
        # Set the ACTIVE flag (NOVALIDATION to avoid circular validation)
        mbo.setValue("ACTIVE", activeFlag, MboConstants.NOVALIDATION)
        
        logger.debug(className + ": ACTIVE flag updated for GL Component: " + 
                    mbo.getString("GLCOMPONENTS"))
    
except Exception as e:
    logger.error(className + ": Error updating ACTIVE flag - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "GLCOMPONENTS.SAVE",
    "description": "Update ACTIVE flag based on TMG_STARTDATE and TMG_ENDDATE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_GLCOMPONENTS.SAVE",
            "launchPointType": "OBJECT",
            "objectName": "TMG_GLCOMPONENTS",
            "description": "Update ACTIVE flag based on start/end dates",
            "save": True,
            "add": True,       # Runs on add
            "update": True,    # Runs on update
            "delete": False,   # Does not run on deletion
            "beforeSave": True # Runs before save to update ACTIVE flag
        }
    ]
}
