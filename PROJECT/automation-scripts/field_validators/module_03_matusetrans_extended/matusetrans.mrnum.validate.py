################
# Script: Material Use Transaction MR Number VALIDATE
# Object/Field: MATUSETRANS.MRNUM
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: matusetrans.mrnum.validate.py
#
# Conversion: Converted from TMG_FldMatUseTransMRNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransMRNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Validate Material Request (MR) number and approval status
#
# Business Logic:
# - Validates that selected MR is in APPR (approved) status
# - Handles CC4932686-3: Prevents null pointer error when same item reserved through both WO Plans and DTR
# - Removed super.validate() call to avoid null reference with DTR reservations
# - Updated condition to properly check if MR exists before accessing approval status
# - Falls back to integration service validation if MR lookup fails
# - Throws exception if MR is not approved or invalid
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CC4932686-3 (DTR/WO Plan conflict resolution)
#
# Launch Points: 1
# - SCMATUTRANSMRNUM_VALIDATE (MATUSETRANS.MRNUM, VALIDATE event)
#
# Dependencies: INTEGRATION service (fallback for MR validation)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20120424    SJ                          Original Java fix CC4932686-3 (null error fix)
# Original      MG                          Original Java implementation
################

from psdi.util import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.app.integration import IntegrationServiceRemote
from psdi.server import AppService

logger = MXLoggerFactory.getLogger("maximo.script.matusetrans.mrnum.validate")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get MR from MboSet (if available)
    mr = None
    mbo_set = mbo_value.getMboSet()
    
    if mbo_set and mbo_set.count() > 0:
        mr = mbo_set.getMbo(0)
    
    # Validate MR exists and is approved (CC4932686-3 fix)
    if mr is not None and hasattr(mr, 'isAPPR') and not mr.isAPPR():
        # MR exists but is not approved
        params = ["", mbo_value.getString()]
        raise MXApplicationException("mr", "notValidApprovedMR", params)
    else:
        # Try integration service fallback if MR check failed
        try:
            purchasing_remote = mbo_obj.getOwner()
            app_service = mbo_obj.getMboServer()
            mx_server = app_service.getMXServer()
            intserv = mx_server.lookup("INTEGRATION")
            
            use_integration = intserv.useIntegrationRules(
                purchasing_remote.getString("ownersysid"), 
                "EXT",
                "MRCHECK", 
                purchasing_remote.getUserInfo()
            )
            
            if not use_integration:
                raise MXApplicationException("mr", "InvalidMRNum")
        
        except Exception as e:
            if isinstance(e, MXApplicationException):
                raise
            else:
                raise MXApplicationException("mr", "InvalidMRNum")
    
    logger.warning("MR number validation completed: " + mbo_value.getString())
    
except MXApplicationException as e:
    logger.error("MR validation error: " + str(e))
    raise
except Exception as e:
    logger.error("Error validating MR number: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matusetrans.mrnum.validate",
    "description": "Material Use MR Number VALIDATE - Validate MR is approved",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUTRANSMRNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate that selected MR is approved, with fallback to integration service",
            "objectName": "MATUSETRANS",
            "attributeName": "MRNUM",
            "event": "VALIDATE"
        }
    ]
}
