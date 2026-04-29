################################################################################
# Script:
# Object Launch Point - SAVE (afterSave)
#
# Launch Point: INVRESERVE.OBJ.AFTERSAVE
# Object: INVRESERVE
#
# Author: Converted from Java MBO TMG_InvReserve
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_InvReserve.java save() method
#                                         TR22053: Clear future review date on reservation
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
#   Handles INVRESERVE after save event. Clears the future review date on 
#   inventory when a reservation is made after the scheduled review date.
#
# BUSINESS REQUIREMENTS (TR22053):
#   - Only process new reservation records (toBeAdded)
#   - Only if REQUESTEDDATE is not null
#   - Get associated INVENTORY record via relationship
#   - Clear tmg_futurereview if REQUESTEDDATE is after tmg_futurereview
#   - Uses NOACCESSCHECK | NOVALIDATION_AND_NOACTION for performance
#
# CONVERTED FROM: tmg.app.inventory.TMG_InvReserve.save()
#   Original: Java MBO save() method
#   TR: TR 22053
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INVRESERVE")
className = "invreserve.obj.aftersave"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Only process new reservation records with requested date
    if mbo.toBeAdded() and not mbo.isNull("REQUESTEDDATE"):
        logger.debug(className + ": Processing new reservation with requested date")
        
        # Get associated INVENTORY record using relationship
        sqf = SqlFormat(mbo, "itemnum = :itemnum and location = :location and itemsetid = :itemsetid")
        invSet = mbo.getThisMboSet().getSharedMboSet("INVENTORY", sqf.format())
        
        try:
            if not invSet.isEmpty():
                inventoryMbo = invSet.getMbo(0)
                
                # Check if future review date exists and is before requested date
                if (not inventoryMbo.isNull("tmg_futurereview") and 
                    mbo.getDate("REQUESTEDDATE").after(inventoryMbo.getDate("tmg_futurereview"))):
                    
                    # Clear the future review date
                    inventoryMbo.setValueNull("tmg_futurereview",
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    logger.debug(className + ": Cleared tmg_futurereview on inventory - reservation date after review date")
        
        finally:
            # MboSet cleanup handled by Maximo shared set
            pass
    
    logger.debug(className + ": INVRESERVE save completed successfully")

except Exception as e:
    logger.error(className + ": Error in INVRESERVE save", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INVRESERVE.OBJ.AFTERSAVE",
    "description": "INVRESERVE after save - Clear future review date on reservation (TR22053)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVRESERVE_OBJ_AFTERSAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Clear future review date when reservation made after review date",
            "objectName": "INVRESERVE",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "afterSave": True
        }
    ]
}
