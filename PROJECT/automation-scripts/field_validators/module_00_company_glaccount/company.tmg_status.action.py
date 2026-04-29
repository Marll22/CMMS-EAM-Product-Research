################
# Script: Company Status Field Action Handler - Disable Company When Inactive
# Object/Field: COMPANIES.TMG_STATUS
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: company.tmg_status.action.py
#
# Conversion: Converted from TMG_FldCompanyStatus.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\company\TMG_FldCompanyStatus.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Disable vendor when tmg_status is "INACTIVE" - updates disabled flag and company master
#
# Business Logic:
# - Initializes domain by setting domain ID to "TMG_COMPSTATUS"
# - Handles logic when TMG_STATUS field is set to "INACTIVE"
# - Updates DISABLED flag to true for current company when status is INACTIVE
# - Checks company status across all other organizations
# - If company is inactive across all organizations, disables company in master record (COMPMASTER)
# - Ensures data integrity by preventing inactive companies from being active in any organization
# - Skips master update for new records (initial load of inactive companies allowed)
# - Excludes MXINTADM user actions from triggering master updates
#
# PWC Recommendation:
# - Complexity: Complex
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Company status management, master data synchronization
#
# Launch Points: 1
# - SCCOMPANYSTATUS_ACTION (COMPANIES.TMG_STATUS, ACTION event)
#
# Dependencies: 
# - COMPMASTER table (company master records)
# - COMPANIES table (company organization records)
# - SiteService for company set ID lookup
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20080507    Sudha Badarinarayana        Original Java implementation
# 20191004    Fawley                      GEP Company app changes (accommodate incoming companies interface)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer

logger = MXLoggerFactory.getLogger("maximo.script.company.tmg_status.action")

def get_company_master_set(company_mbo):
    # Get company master record for a given company
    # Returns MboSetRemote containing the company master record
    #
    # Args:
    #     company_mbo: Current company Mbo object
    #
    # Returns:
    #     MboSetRemote with company master record
    
    try:
        # Get site service to lookup company set ID
        mxserver = MXServer.getMXServer()
        site_service = mxserver.lookup("SITE")
        company_set_id = site_service.getCompanySetIdForOrg(
            company_mbo.getUserInfo(), 
            company_mbo.getString("orgid")
        )
        
        # Build query for company master
        sqf = SqlFormat(company_mbo, "company = :1 and companysetid = :2")
        sqf.setObject(1, "COMPMASTER", "company", company_mbo.getString("company"))
        sqf.setObject(2, "COMPMASTER", "companysetid", company_set_id)
        
        comp_master_set = company_mbo.getMboSet("$compmaster", "COMPMASTER", sqf.format())
        return comp_master_set
        
    except Exception as e:
        logger.error("Error retrieving company master set: " + str(e))
        raise

try:
    # Get the current company Mbo
    curr_company_mbo = mbo
    tmg_status = curr_company_mbo.getString("TMG_STATUS")
    
    # When inactivating (from UI only), check if company master should be deactivated
    # Skip if user is MXINTADM (interface user)
    if tmg_status and tmg_status.upper() == "INACTIVE" and curr_company_mbo.getUserName() != "MXINTADM":
        # Set DISABLED flag to true for current company
        curr_company_mbo.setValue("DISABLED", True, MboConstants.NOACCESSCHECK)
        
        # Added isnew check to allow initial load of inactive companies
        if not curr_company_mbo.isNew():
            # Check if this company exists in other organizations
            # If it exists and tmg_status='INACTIVE' in all other orgs, then set COMPMASTER.DISABLED='true'
            sqf = SqlFormat(curr_company_mbo, "company = :1")
            sqf.setObject(1, "COMPANIES", "company", curr_company_mbo.getString("company"))
            
            comp_set = curr_company_mbo.getMboSet("$companies", "COMPANIES", sqf.format())
            
            try:
                # This set will contain the company record in current organization, so exclude it
                where_clause = "orgid not in ('" + curr_company_mbo.getString("orgid") + "')"
                comp_set.setWhere(where_clause)
                comp_set.reset()
                
                comp_inactive = False
                
                if comp_set.isEmpty():
                    # This is the only company in the system, so set compmaster.disabled='true'
                    comp_inactive = True
                else:
                    # Check if company is inactive in all other organizations
                    index = 0
                    comp_mbo = comp_set.getMbo(index)
                    
                    while comp_mbo is not None:
                        comp_mbo_sc_status = comp_mbo.getString("TMG_STATUS")
                        
                        if comp_mbo_sc_status and comp_mbo_sc_status.upper() == "INACTIVE":
                            comp_inactive = True
                        else:
                            # If company is active in one org, we can't set COMPMASTER.DISABLED='True'
                            # Break out of while loop
                            comp_inactive = False
                            break
                        
                        index += 1
                        comp_mbo = comp_set.getMbo(index)
                
                # This company is 'INACTIVE' in all other orgs, so set compmaster.disabled='true'
                if comp_inactive:
                    comp_master_set = get_company_master_set(curr_company_mbo)
                    
                    try:
                        # This set should contain only one mbo
                        if not comp_master_set.isEmpty():
                            comp_master_mbo = comp_master_set.getMbo(0)
                            comp_master_mbo.setValue("Disabled", True, MboConstants.NOACCESSCHECK)
                            logger.info("Company master disabled for company: " + 
                                      curr_company_mbo.getString("company"))
                    finally:
                        comp_master_set.close()
                        
            finally:
                comp_set.close()
    
    logger.debug("Company status action completed for company: " + 
                curr_company_mbo.getString("company"))
    
except Exception as e:
    logger.error("Error in company status action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "company.tmg_status.action",
    "description": "Company Status Action - Disable company when status is INACTIVE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCOMPANYSTATUS_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "COMPANIES",
            "attributeName": "TMG_STATUS",
            "description": "Disable company and update master when status set to INACTIVE",
            "runAction": True
        }
    ]
}
