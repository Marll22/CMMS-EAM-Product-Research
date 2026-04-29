################################################################################
# Script: createrelinput.obj.init.py
# Launch Point Type: OBJECT
#
# Launch Point: CREATERELINPUT.OBJ.INIT
# Object: CREATERELINPUT
#
# Author: Converted from Java TMG_CreateRelInput.init()
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_CreateRelInput.java
#                                         TR19850, CC4811787-4, CC4793768-1
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Contract - Purchase/Labor Rate
#
################################################################################
#
# DESCRIPTION:
#   Initialize site field editability based on contract type (Labor or Purchase)
#
# BUSINESS REQUIREMENTS (TR19850, CC4811787-4):
#   - LR-D04: Site should be editable on Create Release PO dialog if the app 
#     is Labor Rate Contract
#   - Site should be editable for Purchase View contracts
#
# CONVERTED FROM: tmg.app.contract.virtual.TMG_CreateRelInput.init()
#   Original: TMG_CreateRelInput.java
#   TR: TR19850, CC4811787-4
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.CONTRACT")
className = "createrelinput.obj.init"

try:
    owner = mbo.getOwner()
    
    if owner is not None:
        ownerClass = owner.getClass().getName()
        
        # Make site editable for Labor Rate or Purchase View contracts
        if "LaborView" in ownerClass or "PurchView" in ownerClass:
            mbo.setFieldFlag("siteid", 7L, False)  # Remove READONLY flag
            logger.debug(className + ": Site field set to editable for " + ownerClass)
        
        # For Purchase View, set site as required
        if "PurchView" in ownerClass:
            mbo.setFieldFlag("SITEID", 8L, True)  # Set REQUIRED flag
            logger.debug(className + ": Site field set to required for PurchView")
            
except Exception as e:
    logger.error(className + ": Error in init: " + str(e))
    raise


scriptConfig = {
    "autoscript": "CREATERELINPUT.OBJ.INIT",
    "description": "Initialize site field editability for contract release PO creation",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CREATERELINPUT_OBJ_INIT",
            "launchPointType": "OBJECT",
            "objectName": "CREATERELINPUT",
            "active": True,
            "description": "Set site field editability based on contract type",
            "initializeValue": True
        }
    ]
}
