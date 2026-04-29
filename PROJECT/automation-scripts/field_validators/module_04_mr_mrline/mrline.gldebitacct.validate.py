################################################################################
# Script: mrline.gldebitacct.validate.py
# Description: Field validator for MRLINE.GLDEBITACCT attribute
#              Validates GL debit account and checks FERC segment restrictions
#
# PWC Business Context:
#   - Business Area: Financial Management within Material Requirements
#   - Module: Material Request (MR) Line GL Account Management
#   - Purpose: Validates GL debit account to prevent use of inventory summary
#     accounts (FERC segments) for MR line charges
#   - Ensures proper financial posting and prevents inventory account misuse
#   - Critical for FERC (Federal Energy Regulatory Commission) compliance
#
# Business Logic:
#   - Extends base GL account validation
#   - Validates FERC (Federal Energy Regulatory Commission) segment
#   - Checks against TMG_STKINVFERCSUBS domain for inventory summary accounts
#   - Throws error if GL account uses restricted FERC codes
#   - Ensures MR charges post to correct expense accounts, not inventory accounts
#
# Launch Points:
#   1. SCMRLINEGLDEBITACCT_VALIDATE (MRLINE.GLDEBITACCT, VALIDATE)
#
# History:
#   Date       Developer  Description
#   ---------- ---------- -------------------------------------------------------
#   2025-01-18 SDK        Converted from TMG_FldMRLineGlDebitAcct.java
#                         (TR7792, TR15423, TR22218 fixes incorporated)
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import GLFormat

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    ############################################################################
    # Main script logic
    ############################################################################
    
    # Get the MR line Mbo
    mrline = mbo
    
    # Only validate if there's an owner (parent MR exists)
    owner = mrline.getOwner()
    
    if owner is not None:
        # Get the GL account value
        glacct = mrline.getString("GLDEBITACCT")
        
        if glacct and glacct != "":
            # Get organization for GL formatting
            orgid = mrline.getOrgForGL("GLDEBITACCT")
            
            # Parse GL account into segments
            gl_format = GLFormat(glacct, orgid)
            segments = gl_format.getSegments()
            
            # Get FERC segment (first segment)
            if segments and len(segments) > 0:
                ferc = str(segments[0])
                
                if ferc and len(ferc) > 0:
                    # Get valid FERC values from TMG_STKINVFERCSUBS domain
                    sql_format = "domainid = 'TMG_STKINVFERCSUBS'"
                    ferc_set = mrline.getMboSet("$ALNDOMAIN", "ALNDOMAIN", sql_format)
                    
                    # Check if FERC is in the restricted list
                    valid_ferc = False
                    ferc_mbo = ferc_set.getMbo(0)
                    idx = 0
                    
                    while ferc_mbo is not None:
                        domain_value = ferc_mbo.getString("VALUE")
                        if ferc.upper() == domain_value.upper():
                            valid_ferc = True
                            break
                        idx += 1
                        ferc_mbo = ferc_set.getMbo(idx)
                    
                    ferc_set.close()
                    
                    # If FERC is in restricted list, throw error
                    if valid_ferc:
                        # Create error with FERC parameter
                        error_group = "scgl"
                        error_key = "scgl"
                        error_params = [ferc]
                        
                        # Build error message
                        from psdi.util import MXApplicationException
                        raise MXApplicationException(error_group, error_key, error_params)

except Exception as e:
    logger.error("Error in mrline.gldebitacct.validate: %s", str(e))
    raise

################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "mrline.gldebitacct.validate",
    "description": "Validates MR Line GL Debit Account and checks FERC segment restrictions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINEGLDEBITACCT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate GL debit account and check FERC segment restrictions",
            "objectName": "MRLINE",
            "attributeName": "GLDEBITACCT",
            "event": "VALIDATE"
        }
    ]
}
