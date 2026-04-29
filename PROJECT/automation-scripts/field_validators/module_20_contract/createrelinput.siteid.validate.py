################
# Script: Create Release Input Site ID List Filter & Validation
# Object/Field: CREATERELINPUT.SITEID
# Event: RETRIEVE_LIST + ACTION + VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: createrelinput.siteid.validate.py
#
# Conversion: Converted from TMG_FldCreateRelInputSiteID.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\virtual\TMG_FldCreateRelInputSiteID.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Constructor to initialize field with custom lookup key mappings for orgid and siteid.
#          Retrieves filtered list of authorized sites for Master Contract. Executes actions
#          when field value changes, clearing related fields and setting vendor information.
#
# Business Logic:
# - Filters and validates authorized sites for master contract release creation
# - Virtual dialog field restricts site selection to authorized sites from CONTRACTAUTH
# - RETRIEVE_LIST: Filters site lookup to authorized sites only
# - ACTION: Populates related fields (orgid, vendor, location, etc.) on site change
# - VALIDATE: Placeholder for future validation if needed
# - Initializes field with lookup key mappings (commented out site value setting)
# - Retrieves filtered list of authorized sites based on contract/revision
# - If owner is PurchViewRemote: nullifies PONUM field
# - If site ID not null: nullifies GLDEBITACCT, LOCATION, WONUM, ASSETNUM, STORELOC
# - Sets vendor and vendescription from CONTRACTAUTH and VENDOR records
# - Contract compliance - prevents unauthorized release creation
# - Multi-site control - enforces master contract authorization
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Site authorization enforcement for contract release creation
#
# Launch Points: 2 (minimum)
# - SCCREATERELINPUTSITEID_LIST (CREATERELINPUT.SITEID, RETRIEVE_LIST event)
# - SCCREATERELINPUTSITEID_ACTION (CREATERELINPUT.SITEID, ACTION event)
#
# Dependencies: Virtual object CREATERELINPUT, CONTRACTAUTH relationship, PurchViewRemote
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldCreateRelInputSiteID.java (SC-2.26 Amendment 1, CC#4811787-4)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.app.contract.purch import PurchViewRemote

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.createrelinput.siteid")

try:
    # Get the MboValue and MBO
    mbo_value = mbo
    createrelinput_mbo = mbo_value.getMbo()
    
    # Determine which event we're handling based on context
    event_type = launchpoint.get("event") if "launchpoint" in dir() else "ACTION"
    
    logger.debug("=== Create Release Input Site ID - Event: {} ===".format(event_type))
    
    # Get parent contract (owner)
    parent_contract = createrelinput_mbo.getOwner()
    
    if parent_contract is None:
        logger.warn("No parent contract found")
        scriptExit()
    
    contract_num = parent_contract.getString("contractnum")
    revision_num = parent_contract.getString("revisionnum")
    
    logger.debug("Parent contract: {}, revision: {}".format(contract_num, revision_num))
    
    # ========== RETRIEVE_LIST Event ==========
    if event_type == "RETRIEVE_LIST":
        logger.debug("Filtering site list to authorized sites only")
        
        # Get the site list
        site_list = mbo_value.getList()
        
        if site_list is not None:
            # Build WHERE clause to filter to authorized sites
            where_clause = "siteid in (select authsiteid as siteid from contractauth where contractnum ='{}' and revisionnum ='{}')".format(
                contract_num, revision_num)
            
            site_list.setWhere(where_clause)
            
            logger.debug("Applied authorized site filter: {}".format(where_clause))
    
    # ========== ACTION Event ==========
    elif event_type == "ACTION":
        logger.debug("Processing site selection action")
        
        # Check if owner is PurchView and clear ponum if so
        if isinstance(parent_contract, PurchViewRemote):
            createrelinput_mbo.setValueNull("PONUM", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            logger.debug("Cleared PONUM (parent is PurchView)")
        
        # Check if site ID is null
        if mbo_value.isNull():
            logger.debug("Site ID is null - no action taken")
        else:
            site_id = mbo_value.getString()
            logger.debug("Site selected: {}".format(site_id))
            
            # Clear dependent fields
            createrelinput_mbo.setValueNull("GLDEBITACCT", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            createrelinput_mbo.setValueNull("LOCATION", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            createrelinput_mbo.setValueNull("WONUM", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            createrelinput_mbo.setValueNull("ASSETNUM", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            createrelinput_mbo.setValueNull("STORELOC", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            logger.debug("Cleared dependent fields")
            
            # Get vendor from CONTRACTAUTH
            contractauth_set = createrelinput_mbo.getMboSet("CONTRACTAUTH")
            
            if not contractauth_set.isEmpty():
                contractauth_mbo = contractauth_set.getMbo(0)
                
                if contractauth_mbo is not None:
                    vendor = contractauth_mbo.getString("vendor")
                    createrelinput_mbo.setValue("vendor", vendor,
                                              MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    logger.debug("Set vendor: {}".format(vendor))
                    
                    # Get vendor description
                    vendor_set = createrelinput_mbo.getMboSet("VENDOR")
                    
                    if not vendor_set.isEmpty():
                        vendor_mbo = vendor_set.getMbo(0)
                        
                        if vendor_mbo is not None:
                            vendor_name = vendor_mbo.getString("name")
                            createrelinput_mbo.setValue("vendescription", vendor_name,
                                                      MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                            logger.debug("Set vendor description: {}".format(vendor_name))
            
            logger.debug("=== Site Action Complete ===")
    
    # ========== VALIDATE Event (Future) ==========
    elif event_type == "VALIDATE":
        # Placeholder for future validation logic if needed
        logger.debug("Validate event - no custom validation currently implemented")
        pass
    
except Exception as e:
    logger.error("Error in Create Release Input Site ID handler: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "createrelinput.siteid.validate",
    "description": "Filter and validate authorized sites for contract release creation",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCREATERELINPUTSITEID_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter sites to authorized sites from master contract",
            "objectName": "CREATERELINPUT",
            "attributeName": "SITEID",
            "event": "RETRIEVE_LIST"
        },
        {
            "launchPointName": "SCCREATERELINPUTSITEID_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Populate vendor and org fields when site is selected",
            "objectName": "CREATERELINPUT",
            "attributeName": "SITEID",
            "event": "ACTION"
        }
    ]
}
