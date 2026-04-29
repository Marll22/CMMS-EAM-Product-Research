################################################################################
# Script: assoccontinput.siteid.action.py
# Purpose: Update orgid when siteid is selected for contract
# Original Java: TMG_FldSiteId.java (59 lines)
# Module: 24 - Virtual Field Validators
# Business Area: Contract Management - Site Selection
# TR/PPM: TR18324, ALM 1374
#
# PWC Analysis:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.ASSOCCONTINPUT.SITEID
#
# Business Logic:
# This script manages site selection for contract associations. When a site is
# selected, it automatically retrieves and sets the corresponding organization
# ID. The script also validates that the selected site is authorized for the
# master contract by checking the CONTRACTAUTH table.
#
# Key Methods:
# - runAction(): Updates orgid based on selected siteid
# - runValidate(): Validates site is authorized for the contract
# - retrieveList(): Returns only authorized sites for the contract
#
# Expected Outcome:
# - When siteid is selected: Automatically sets orgid from SITE table
# - List shows only authorized sites from CONTRACTAUTH
# - Validation ensures site is authorized for the contract
# - Throws tmg_NotValidSite exception if unauthorized site selected
#
# Conversion Notes:
# - Java used SqlFormat for parameterized queries
# - Python uses same pattern for dynamic where clauses
# - Java used NOACCESSCHECK flag for orgid update
# - Python uses MboConstants.NOACCESSCHECK
# - Validation added in ALM 1374 to prevent unauthorized site selection
################################################################################

from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.assoccontinput.siteid")


def runAction(mboValue, mbo):
    # Update orgid when siteid is selected for contract association.
    #
    # Args:
    #   mboValue: The MboValue object for the SITEID field
    #   mbo: The current ASSOCCONTINPUT MBO
    
    siteSet = None
    
    try:
        # Get selected site
        site = mboValue.getString()
        
        if not site:
            logger.debug("No site selected")
            return
        
        logger.debug("Site selected: " + site)
        
        # Use SqlFormat to build parameterized query
        sqfOrg = SqlFormat(mbo, "siteid=:1")
        sqfOrg.setObject(1, "SITE", "SITEID", site)
        
        # Get SITE record to retrieve orgid
        siteSet = mbo.getMboSet("$siteOrg", "SITE", sqfOrg.format())
        
        if not siteSet.isEmpty():
            siteMbo = siteSet.getMbo(0)
            orgid = siteMbo.getString("ORGID")
            
            logger.debug("Setting orgid to: " + str(orgid))
            
            # Set orgid without access check (TR18324)
            mbo.setValue("orgid", orgid, MboConstants.NOACCESSCHECK)
        else:
            logger.warn("Site not found: " + site)
            
    except Exception as e:
        logger.error("Error updating orgid for site: " + str(e))
        raise
    finally:
        if siteSet is not None:
            try:
                siteSet.close()
            except:
                pass


def runValidate(mboValue, mbo):
    # Validate that selected site is authorized for the master contract.
    # Added for ALM 1374 to prevent unauthorized site selection.
    #
    # Args:
    #   mboValue: The MboValue object for the SITEID field
    #   mbo: The current ASSOCCONTINPUT MBO
    
    authSet = None
    
    try:
        # Skip validation if siteid is null
        if mboValue.isNull():
            return
        
        site = mboValue.getString()
        
        # Get contract details from owner
        owner = mbo.getOwner()
        cont_num = owner.getString("contractnum")
        cont_rev = owner.getString("revisionnum")
        
        logger.debug("Validating site " + site + " for contract " + cont_num + " rev " + str(cont_rev))
        
        # Check if site is authorized in CONTRACTAUTH
        maxadmin_userinfo = MXServer.getMXServer().getUserInfo("maxadmin")
        authSet = MXServer.getMXServer().getMboSet("contractauth", maxadmin_userinfo)
        
        where_clause = "contractnum ='" + cont_num + "' and revisionnum =" + str(cont_rev) + " and authsiteid = '" + site + "'"
        authSet.setWhere(where_clause)
        
        if authSet.isEmpty():
            # Site is not authorized for this contract
            logger.error("Site " + site + " is not authorized for contract " + cont_num)
            params = [cont_num, site]
            raise MXApplicationException("contract", "tmg_NotValidSite", params)
        else:
            logger.debug("Site " + site + " is authorized for contract " + cont_num)
            
    except MXApplicationException:
        raise
    except Exception as e:
        logger.error("Error validating site authorization: " + str(e))
        raise
    finally:
        if authSet is not None:
            try:
                authSet.close()
            except:
                pass


def retrieveList(mboValue, mbo):
    # Return list of authorized sites for the master contract.
    # Only shows sites in CONTRACTAUTH table for the contract.
    #
    # Args:
    #   mboValue: The MboValue object for the SITEID field
    #   mbo: The current ASSOCCONTINPUT MBO
    #
    # Returns:
    #   MboSetRemote: Filtered list of authorized sites
    
    try:
        # Get default list of all sites
        site_list = mboValue.getList()
        
        if site_list is None:
            logger.debug("No site list available")
            return None
        
        # Get contract details from owner
        owner = mbo.getOwner()
        cont_num = owner.getString("contractnum")
        cont_rev = owner.getString("revisionnum")
        
        logger.debug("Filtering sites for contract " + cont_num + " rev " + str(cont_rev))
        
        # Filter to show only authorized sites
        where_clause = "siteid in (select authsiteid as siteid from contractauth where contractnum ='" + cont_num + "' and revisionnum ='" + str(cont_rev) + "')"
        
        logger.debug("Site filter: " + where_clause)
        site_list.setWhere(where_clause)
        
        return site_list
        
    except Exception as e:
        logger.error("Error filtering authorized sites: " + str(e))
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "assoccontinput.siteid",
    "description": "Update orgid and validate site authorization for contracts",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCASSOCCONTSITEID_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "description": "Update orgid when site selected",
            "runAction": True
        },
        {
            "launchPointName": "SCASSOCCONTSITEID_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "description": "Validate site is authorized for contract (ALM 1374)",
            "runValidate": True
        },
        {
            "launchPointName": "SCASSOCCONTSITEID_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "description": "Show only authorized sites for contract",
            "retrieveList": True
        }
    ]
}
