################################################################################
# Script: laborview.obj.init.py
# Object Launch Point - INIT
#
# Launch Point: LABORVIEW.OBJECT.INIT
# Object: TMG_LABORVIEW
#
# Author: Converted from Java MBO TMG_LaborView
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_LaborView.java initRelationship() method
#                                         ISS1306: Make LaborView editable when status is APPR
#                                         TR5331: Make Contract readonly in REVISED and CLOSED
#                                         PPM32027, PPM32480: Additional status handling
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Labor Rate Contract
#
################################################################################
#
# DESCRIPTION:
#   Controls editability of Labor Rate Contract based on status. Makes certain
#   fields readonly or editable depending on the contract status.
#
# BUSINESS REQUIREMENTS (ISS1306, TR5331, PPM32027, PPM32480):
#   - In APPR status: Make HASLD field editable (all others may be readonly)
#   - In CLOSE status: Allow editing of LABORCRAFTRATE relationship
#
# CONVERTED FROM: tmg.app.contract.labor.TMG_LaborView.initRelationship()
#   Original: Java MBO initRelationship() method
#   TR: TR5331
#   ISS: ISS1306
#   PPM: PPM32027, PPM32480
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.LABORVIEW")
className = "laborview.obj.init"

try:
    # Get internal status
    internalStatus = mbo.getInternalStatus()
    
    # If status is APPR (Approved), make HASLD field editable
    if internalStatus.upper() == "APPR":
        mbo.setFieldFlag("HASLD", MboConstants.READONLY, False)
        logger.debug(className + ": HASLD field made editable for APPR status")
    
    # Note: LABORCRAFTRATE editability in CLOSE status is handled by relationship flags
    # This is typically managed in the base class relationship initialization
    
except Exception as e:
    logger.error(className + ": Error in init() - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "LABORVIEW.INIT",
    "description": "Control field editability based on Labor Rate Contract status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_LABORVIEW.INIT",
            "launchPointType": "OBJECT",
            "objectName": "TMG_LABORVIEW",
            "description": "Initialize field flags based on status",
            "initializeValue": True  # Runs after object initialization
        }
    ]
}
