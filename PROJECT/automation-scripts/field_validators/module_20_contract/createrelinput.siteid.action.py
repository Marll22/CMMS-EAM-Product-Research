################################################################################
# Script: createrelinput.siteid.action.py
# Purpose: Manage fields when site is selected for release contract creation
# Original Java: TMG_FldCreateRelInputSiteID.java (80 lines)
# Module: 24 - Virtual Field Validators
# Business Area: Contract Management - Release Contract Creation
# TR/PPM: TR4376, TR4373, CC#4811787-4
#
# PWC Analysis:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.CREATERELINPUT.SITEID
#
# Business Logic:
# This script manages field behavior when creating release contracts from
# master contracts. When a site is selected, it clears PONUM if the owner is
# a purchase view, and clears several related fields (GL account, location,
# work order, asset, store location). It also automatically populates vendor
# information from the CONTRACTAUTH table.
#
# Key Methods:
# - retrieveList(): Returns only authorized sites for the contract
# - runAction(): Clears fields and sets vendor when site is selected
#
# Expected Outcome:
# - List shows only authorized sites from CONTRACTAUTH
# - When siteid selected and owner is PurchView: Clears PONUM
# - When siteid selected and not null:
#   * Clears: GLDEBITACCT, LOCATION, WONUM, ASSETNUM, STORELOC
#   * Sets vendor from CONTRACTAUTH
#   * Sets vendescription from VENDOR (company name)
# - Uses lookup key mapping for orgid and siteid
#
# Conversion Notes:
# - Java used instanceof PurchViewRemote check
# - Python checks owner type name
# - Java used flag 11L (NOVALIDATION_AND_NOACTION)
# - Python uses MboConstants.NOVALIDATION_AND_NOACTION
# - CC#4811787-4: Removed automatic siteid setValue in init()
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.createrelinput.siteid")


def retrieveList(mboValue, mbo):
    # Return list of authorized sites for the master contract.
    # Only shows sites in CONTRACTAUTH table for the contract.
    #
    # Args:
    #   mboValue: The MboValue object for the SITEID field
    #   mbo: The current CREATERELINPUT MBO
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


def runAction(mboValue, mbo):
    # Clear related fields and set vendor when site is selected.
    # Handles special logic for purchase view and vendor population.
    #
    # Args:
    #   mboValue: The MboValue object for the SITEID field
    #   mbo: The current CREATERELINPUT MBO
    
    contractAuthSet = None
    vendorSet = None
    
    try:
        owner = mbo.getOwner()
        
        # Check if owner is a PurchView (TR4376)
        owner_class = owner.getThisMboSet().getName()
        if owner_class and "PURCHVIEW" in owner_class.upper():
            logger.debug("Owner is PurchView, clearing PONUM")
            mbo.setValue("PONUM", None, MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Process site selection if not null
        if not mboValue.isNull():
            site = mboValue.getString()
            logger.debug("Site selected: " + site + ", clearing related fields")
            
            # Clear related fields (TR4373)
            mbo.setValue("GLDEBITACCT", None, MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("LOCATION", None, MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("WONUM", None, MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("ASSETNUM", None, MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("STORELOC", None, MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Set vendor from CONTRACTAUTH
            contractAuthSet = mbo.getMboSet("CONTRACTAUTH")
            if not contractAuthSet.isEmpty():
                contractAuth = contractAuthSet.getMbo(0)
                if contractAuth is not None:
                    vendor = contractAuth.getString("vendor")
                    logger.debug("Setting vendor from CONTRACTAUTH: " + str(vendor))
                    mbo.setValue("vendor", vendor, MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Set vendor description from VENDOR (company name)
            vendorSet = mbo.getMboSet("VENDOR")
            if not vendorSet.isEmpty():
                vendorMbo = vendorSet.getMbo(0)
                if vendorMbo is not None:
                    vendor_name = vendorMbo.getString("name")
                    logger.debug("Setting vendescription from VENDOR: " + str(vendor_name))
                    mbo.setValue("vendescription", vendor_name, MboConstants.NOVALIDATION_AND_NOACTION)
        else:
            logger.debug("Site is null, no action taken")
            
    except Exception as e:
        logger.error("Error processing site selection: " + str(e))
        raise
    finally:
        if contractAuthSet is not None:
            try:
                contractAuthSet.close()
            except:
                pass
        if vendorSet is not None:
            try:
                vendorSet.close()
            except:
                pass


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "createrelinput.siteid",
    "description": "Manage fields when site is selected for release contract creation",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCREATERELSITE_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "CREATERELINPUT",
            "attributeName": "SITEID",
            "description": "Show only authorized sites for contract",
            "retrieveList": True
        },
        {
            "launchPointName": "SCCREATERELSITE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "CREATERELINPUT",
            "attributeName": "SITEID",
            "description": "Clear fields and set vendor when site selected",
            "runAction": True
        }
    ]
}
