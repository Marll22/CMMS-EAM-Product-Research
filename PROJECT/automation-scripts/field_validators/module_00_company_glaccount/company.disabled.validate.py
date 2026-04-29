################
# Script: Company Disabled Field Validation Handler
# Object/Field: COMPANIES.DISABLED
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: company.disabled.validate.py
#
# Conversion: Converted from TMG_FldCompanyDisabled.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\company\TMG_FldCompanyDisabled.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Prevent disabling company with active purchase orders or contract authorizations
#
# Business Logic:
# - Validates company disable state based on active relationships
# - Prevents disabling company if active purchase orders exist (TMG_PO_ACTIVE relationship)
# - Prevents disabling company if active contract authorizations exist (TMG_CONTRACTAUTH_ACTIVE relationship)
# - If active POs exist, builds comma-separated list of PO numbers for error message
# - Throws MXApplicationException with list of active POs if validation fails
# - Throws MXApplicationException if active contract authorizations exist
# - Clears warnings from company set if DISABLED is set to false
# - Ensures data integrity by preventing disabling companies with outstanding dependencies
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Company management, procurement validation
# - Additional Comments: For ALM 4386
#
# Launch Points: 1
# - SCCOMPANYDISABLED_VALIDATE (COMPANIES.DISABLED, VALIDATE event)
#
# Dependencies: 
# - TMG_PO_ACTIVE relationship (active purchase orders)
# - TMG_CONTRACTAUTH_ACTIVE relationship (active contract authorizations)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20151110    KK                          Original Java implementation (ALM 4386)
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.company.disabled.validate")

try:
    # Get the current company Mbo and disabled field value
    company_mbo = mbo
    is_disabled = company_mbo.getBoolean("DISABLED")
    
    if is_disabled:
        # Call parent validation first
        # Note: In automation scripts, we don't call super.validate()
        # The base validation will be handled by Maximo framework
        
        # Check for active purchase orders
        po_set = company_mbo.getMboSet("TMG_PO_ACTIVE")
        
        try:
            if not po_set.isEmpty():
                # Build comma-separated list of active PO numbers
                po_list = ""
                i = 0
                curr_mbo = po_set.getMbo(i)
                
                while curr_mbo is not None:
                    is_last_one = po_set.getMbo(i + 1) is None
                    
                    # Build string with list of PO numbers
                    # Format: "PO1, PO2, PO3 and PO4"
                    if i != 0 and not is_last_one:
                        po_list += ", "
                    elif i != 0 and is_last_one:
                        po_list += " and "
                    
                    po_list += curr_mbo.getString("ponum")
                    i += 1
                    curr_mbo = po_set.getMbo(i)
                
                # Throw exception with list of active POs
                params = [po_list]
                raise MXApplicationException("company", "activePONoDisable", params)
                
        finally:
            po_set.close()
        
        # Check for active contract authorizations
        contract_auth_set = company_mbo.getMboSet("TMG_CONTRACTAUTH_ACTIVE")
        
        try:
            if not contract_auth_set.isEmpty():
                raise MXApplicationException("company", "activeContractAuthNoDisable")
        finally:
            contract_auth_set.close()
    else:
        # If DISABLED is set to false, clear warnings from company set
        company_set = company_mbo.getThisMboSet()
        company_set.clearWarnings()
    
    logger.debug("Company disabled validation completed for company: " + 
                company_mbo.getString("company"))
    
except MXApplicationException as mxe:
    # Re-raise Maximo exceptions (validation errors)
    logger.warn("Company disabled validation failed: " + str(mxe))
    raise
except Exception as e:
    logger.error("Error in company disabled validation: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "company.disabled.validate",
    "description": "Company Disabled Validation - Prevent disabling company with active POs or contracts",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCOMPANYDISABLED_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "COMPANIES",
            "attributeName": "DISABLED",
            "description": "Validate company can be disabled (no active POs or contracts)",
            "validate": True
        }
    ]
}
