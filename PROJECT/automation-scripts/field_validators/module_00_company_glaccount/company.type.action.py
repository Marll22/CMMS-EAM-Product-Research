################
# Script: Company Type Field Action Handler
# Object/Field: COMPANIES.TYPE
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: company.type.action.py
#
# Conversion: Converted from TMG_FldCompanyType.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\company\TMG_FldCompanyType.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Set company account attributes from defaults when company type is selected
#
# Business Logic:
# - Overrides core class to use NOACCESSCHECK when setting account values
# - Sets company account attributes without access checks
# - Retrieves default account definitions from COMPANYACCDEF table
# - Configures apcontrolacc (AP Control Account)
# - Configures apsuspenseacc (AP Suspense Account)
# - Configures rbniacc (RBNI Account - Received But Not Invoiced)
# - Applies predefined account definitions based on company type and organization
# - Bypasses access control validations for account setup
# - Only executes if TYPE field is not null
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Company accounting configuration, financial integration
#
# Launch Points: 1
# - SCCOMPANYTYPE_ACTION (COMPANIES.TYPE, ACTION event)
#
# Dependencies: 
# - COMPANYACCDEF table (company account defaults)
# - Financial GL accounts configuration
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20090814    John Koteles                Original Java implementation - Modified core class
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.company.type.action")

try:
    # Get the current company Mbo
    company_mbo = mbo
    
    # Only proceed if TYPE field is not null
    if company_mbo.isNull("TYPE"):
        logger.debug("Company type is null, skipping action")
    else:
        company_type = company_mbo.getString("TYPE")
        
        # Get company account defaults for this type and organization
        comp_def_set = company_mbo.getMboSet("$companyaccdef", "COMPANYACCDEF", 
                                              "type=:type and orgid=:orgid")
        
        try:
            if comp_def_set.isEmpty():
                logger.warn("No company account defaults found for type: " + company_type)
            else:
                # Get the first (and should be only) account default record
                comp_def = comp_def_set.getMbo(0)
                
                # Set account attributes using NOACCESSCHECK to bypass security
                # This allows system to set financial accounts regardless of user permissions
                company_mbo.setValue("apcontrolacc", 
                                   comp_def.getString("apcontrolacc"), 
                                   MboConstants.NOACCESSCHECK)
                
                company_mbo.setValue("apsuspenseacc", 
                                   comp_def.getString("apsuspenseacc"), 
                                   MboConstants.NOACCESSCHECK)
                
                company_mbo.setValue("rbniacc", 
                                   comp_def.getString("rbniacc"), 
                                   MboConstants.NOACCESSCHECK)
                
                logger.info("Company account attributes set for type: " + company_type + 
                          ", company: " + company_mbo.getString("company"))
                
        finally:
            comp_def_set.close()
    
except Exception as e:
    logger.error("Error in company type action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "company.type.action",
    "description": "Company Type Action - Set account attributes from defaults",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCOMPANYTYPE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "COMPANIES",
            "attributeName": "TYPE",
            "description": "Set company account attributes from COMPANYACCDEF defaults",
            "runAction": True
        }
    ]
}
