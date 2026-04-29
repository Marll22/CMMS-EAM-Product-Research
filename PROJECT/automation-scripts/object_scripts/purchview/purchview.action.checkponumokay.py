################################################################################
# Script: purchview.action.checkponumokay.py
# Action Launch Point
#
# Launch Point: PURCHVIEW.ACTION.CHECKPONUMOKAY
# Object: TMG_PURCHVIEW
#
# Author: Converted from Java MBO TMG_PurchView
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_PurchView.java checkIfPonumOkay() method
#                                         CC4793768-1: Prevent duplicate PO numbers
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Purchase Contract
#
################################################################################
#
# DESCRIPTION:
#   Validates that the PONUM entered in the Create Release PO dialog has not
#   already been used. This prevents duplicate PO numbers from being created.
#
# BUSINESS REQUIREMENTS (CC4793768-1):
#   - Check if PONUM from CREATERELINPUT already exists in PO table
#   - Return False if PONUM exists (duplicate), True if unique
#   - Prevent creation of Release POs with duplicate numbers
#
# CONVERTED FROM: tmg.app.contract.purch.TMG_PurchView.checkIfPonumOkay()
#   Original: Java MBO custom action method
#   CC: CC4793768-1
#
################################################################################

from psdi.mbo import MboConstants, SqlFormat
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PURCHVIEW")
className = "purchview.action.checkponumokay"

try:
    # Get the CREATERELINPUT record (user input from dialog)
    createRelInputSet = mbo.getMboSet("CREATERELINPUT")
    createRelInput = createRelInputSet.getMbo(0)
    
    # Default to True (okay to use)
    scriptResult = True
    
    if createRelInput is not None and not createRelInput.isNull("PONUM"):
        ponum = createRelInput.getString("PONUM")
        
        # Check if PO with this number already exists
        sqlf = SqlFormat(mbo.getUserInfo(), "PONUM=:1")
        sqlf.setObject(1, "PO", "PONUM", ponum)
        
        poSet = mbo.getMboSet("$po", "PO", sqlf.format())
        
        if poSet.count() > 0:
            # PO number already exists - not okay to use
            scriptResult = False
            logger.warn(className + ": Duplicate PONUM detected: " + ponum)
        else:
            logger.debug(className + ": PONUM is unique: " + ponum)
        
        poSet.close()
    
except Exception as e:
    logger.error(className + ": Error checking PONUM - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "PURCHVIEW.CHECKPONUMOKAY",
    "description": "Check if PONUM is unique before creating Release PO",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_PURCHVIEW.CHECKPONUMOKAY",
            "launchPointType": "ACTION",
            "objectName": "TMG_PURCHVIEW",
            "description": "Validate PONUM uniqueness action",
            "action": "CHECKPONUMOKAY"
        }
    ],
    
    "scriptVariables": [
        {
            "varname": "scriptResult",
            "vartype": "OUT",
            "description": "Returns True if PONUM is unique, False if duplicate exists"
        }
    ]
}
