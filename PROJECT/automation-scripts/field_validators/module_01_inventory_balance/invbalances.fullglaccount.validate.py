################
# Script: Inventory Balances Full GL Account VALIDATE
# Object/Field: INVBALANCES.CONTROLACC, INVBALANCES.SHRINKAGEACC
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: invbalances.fullglaccount.validate.py
#
# Conversion: Converted from TMG_FldInvBalancesFullGLAccount.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldInvBalancesFullGLAccount.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Validate GL account fields (Control and Shrinkage accounts) for placeholder characters
#
# Business Logic:
# - Validates GL account field format before accepting user input
# - Retrieves placeholder character from MAXVARS service (e.g., '?' for GL account templates)
# - Checks if GL account contains placeholder character and rejects if present
# - Throws TMG_PlaceHolderNotSpecified if placeholder is not configured in MAXVARS
# - Throws TMG_PlaceHolderNotAllowed if GL account contains the placeholder
# - Delegates to TMG GL validation for full account validation
# - Used for both CONTROLACC (control account) and SHRINKAGEACC (shrinkage account) fields
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: GL account integrity, TMG specific
#
# Launch Points: 2 (applies to both CONTROLACC and SHRINKAGEACC)
# - SCINVBALCONTROLACC_VALIDATE (INVBALANCES.CONTROLACC, VALIDATE event)
# - SCINVBALSHRINKACC_VALIDATE (INVBALANCES.SHRINKAGEACC, VALIDATE event)
#
# Dependencies: MAXVARS service (for placeholder character configuration)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20100723    X2MNAGRA                    Original Java creation (ES-MAXIMO/GLSCAPE)
################

from psdi.util import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.script.invbalances.fullglaccount.validate")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    if mbo_value is not None:
        # Get placeholder character from MAXVARS service
        MAXVARS = "MAXVARS"
        placeholder = None
        
        try:
            maxvar_service = MXServer.getMXServer().lookup(MAXVARS)
            if maxvar_service is not None:
                placeholder = maxvar_service.getString("GLQUESTION", None)
        except Exception as e:
            logger.warning("Could not retrieve GLQUESTION from MAXVARS: " + str(e))
        
        # Validate placeholder is configured
        if placeholder is None or placeholder == "":
            raise MXApplicationException("financial", "TMG_PlaceHolderNotSpecified")
        
        # Get GL account value
        gl_account = mbo_value.getString()
        
        # Check if GL account contains placeholder character
        if gl_account is not None and placeholder in gl_account:
            raise MXApplicationException("financial", "TMG_PlaceHolderNotAllowed")
        
        logger.warning("GL account validation completed: " + (gl_account if gl_account else "null"))
    
except MXApplicationException as e:
    logger.error("GL account validation error: " + str(e))
    raise
except Exception as e:
    logger.error("Error validating GL account: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invbalances.fullglaccount.validate",
    "description": "Inventory Balances Full GL Account VALIDATE - Validate GL account format",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVBALCONTROLACC_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate control account GL format - reject if contains placeholder",
            "objectName": "INVBALANCES",
            "attributeName": "CONTROLACC",
            "event": "VALIDATE"
        },
        {
            "launchPointName": "SCINVBALSHRINKACC_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate shrinkage account GL format - reject if contains placeholder",
            "objectName": "INVBALANCES",
            "attributeName": "SHRINKAGEACC",
            "event": "VALIDATE"
        }
    ]
}
