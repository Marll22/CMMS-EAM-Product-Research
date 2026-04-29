################################################################################
# Script:
# Object Launch Point - SAVE (beforeSave)
#
# Launch Point: INVUSELINE.OBJ.BEFORESAVE
# Object: INVUSELINE
#
# Author: Converted from Java MBO TMG_InvUseLine
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_InvUseLine.java appValidate() method
#                                         PPM30875: Validate PENDOBS return quantity
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory Management
#
################################################################################
#
# DESCRIPTION:
#   Handles INVUSELINE validation before save. Validates pending obsolete
#   (PENDOBS) inventory returns to ensure returned quantity does not exceed
#   maximum level when added to current balance.
#
# BUSINESS REQUIREMENTS (PPM30875):
#   - Only validate for interactive users (not batch/integration)
#   - Only for RETURN use type transactions
#   - Check if inventory status is PENDOBS
#   - Prompt user if return will exceed max level
#   - Calculate: total_balance + return_qty > max_level
#   - User can choose to proceed or cancel
#
# CONVERTED FROM: tmg.app.inventory.TMG_InvUseLine.appValidate()
#   Original: Java MBO appValidate() and validatePendObsReturn()
#   PPM: PPM 30875
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXApplicationException
from psdi.util import MXApplicationYesNoCancelException
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INVUSELINE")
className = "invuseline.obj.beforesave"


def validate_pendobs_return():
    """
    Validate pending obsolete inventory return quantity.
    
    Business Rules (PPM30875):
    - Only for interactive users
    - Only for RETURN use type
    - Check if inventory is PENDOBS status
    - Warn if return quantity + current balance > max level
    - Allow user to proceed or cancel
    """
    try:
        # Get user info and check if interactive
        uInfo = mbo.getThisMboSet().getUserInfo()
        
        if not uInfo.isInteractive():
            return
        
        # Only validate RETURN transactions
        if mbo.getString("usetype").upper() != "RETURN":
            return
        
        logger.debug(className + ": Validating PENDOBS return")
        
        # Get inventory record
        inventorySet = mbo.getMboSet("INVENTORY")
        try:
            if inventorySet.isEmpty():
                return
            
            inventoryMbo = inventorySet.getMbo(0)
            
            # Check if inventory status is PENDOBS
            if inventoryMbo.getString("status").upper() != "PENDOBS":
                return
            
            # Get inventory balance set
            invbalanceSet = inventoryMbo.getMboSet("INVBALANCES")
            try:
                if invbalanceSet.isEmpty() or invbalanceSet.getMbo(0) is None:
                    return
                
                # Generate unique ID for this validation dialog
                yesNoId = className
                
                # Get user input (first call will be NULL to display warning)
                userInput = MXApplicationYesNoCancelException.getUserInput(
                    yesNoId, MXServer.getMXServer(), uInfo)
                
                # Process user response
                if userInput == MXApplicationYesNoCancelException.NULL:
                    # First time - check if return will exceed max level
                    total_balance = invbalanceSet.sum("curbal")
                    max_level = inventoryMbo.getInt("tmg_maxlevel")
                    return_qty = mbo.getInt("quantity")
                    
                    if (total_balance + return_qty) > max_level:
                        logger.debug(className + ": Return exceeds max level - prompting user")
                        
                        # Throw exception to prompt user
                        params = []
                        raise MXApplicationYesNoCancelException(
                            yesNoId, "ism", "PendObsReturn", params)
                
                elif userInput == MXApplicationYesNoCancelException.OK:
                    # User clicked OK - allow to proceed
                    pass
                
                elif userInput == MXApplicationYesNoCancelException.YES:
                    # User clicked Yes - allow to proceed
                    pass
                
                elif userInput == MXApplicationYesNoCancelException.NO:
                    # User clicked No - cancel operation
                    raise MXApplicationException("ism", "ChngPendObsReturnItem")
                
                elif userInput == MXApplicationYesNoCancelException.CANCEL:
                    # User clicked Cancel - cancel operation
                    pass
            
            finally:
                invbalanceSet.close()
        
        finally:
            inventorySet.close()
    
    except MXApplicationYesNoCancelException:
        # Re-raise yes/no/cancel exceptions for user interaction
        raise
    except MXApplicationException:
        # Re-raise application exceptions
        raise
    except Exception as e:
        logger.error(className + ": Error validating PENDOBS return", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Validate pending obsolete return
    validate_pendobs_return()
    
    logger.debug(className + ": INVUSELINE validation completed successfully")

except Exception as e:
    logger.error(className + ": Error in INVUSELINE validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INVUSELINE.OBJ.BEFORESAVE",
    "description": "INVUSELINE before save - Validate PENDOBS return quantity (PPM30875)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVUSELINE_OBJ_BEFORESAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate pending obsolete inventory return does not exceed max level",
            "objectName": "INVUSELINE",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
