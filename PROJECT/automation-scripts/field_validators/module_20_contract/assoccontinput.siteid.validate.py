################
# Script: Associate Contract Input Site ID Handler
# Object/Field: ASSOCCONTINPUT.SITEID
# Event: RETRIEVE_LIST + ACTION + VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: assoccontinput.siteid.validate.py
#
# Conversion: Converted from TMG_FldSiteId.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\contract\virtual\TMG_FldSiteId.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Updates orgid field based on selected siteid. Retrieves filtered list of
#          authorized sites for master contract. Validates that selected SITEID is
#          authorized for the contract.
#
# Business Logic:
# - Filters authorized sites and handles site selection in Associate Contract dialog
# - Restricts sites to those authorized on master contract
# - Sets organization and validates authorization
# - RETRIEVE_LIST: Filters site lookup to CONTRACTAUTH.authsiteid only
# - Shows sites authorized for parent contract number and revision
# - ACTION: Gets organization from SITE table for selected site
# - Sets ASSOCCONTINPUT.orgid based on site's organization
# - VALIDATE: Validates selected site is actually authorized on contract
# - Throws error if site not in CONTRACTAUTH for contract/revision
# - Prevents creation of releases for unauthorized sites
# - Multi-org support - properly sets organization from site
# - Master contract control - enforces site authorization
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Site authorization for contract association (Plus module)
#
# Launch Points: 3
# - SCASSOCCONTINPUTSITEID_LIST (ASSOCCONTINPUT.SITEID, RETRIEVE_LIST event)
# - SCASSOCCONTINPUTSITEID_ACTION (ASSOCCONTINPUT.SITEID, ACTION event)
# - SCASSOCCONTINPUTSITEID_VALIDATE (ASSOCCONTINPUT.SITEID, VALIDATE event)
#
# Dependencies: Virtual object ASSOCCONTINPUT, CONTRACTAUTH, SITE relationships
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldSiteId.java (Plus module, TR18324, ALM 1374)
################
"""
BUSINESS CONTEXT (PWC Analysis)
--------------------------------
Purpose:        Site authorization for contract association (Plus module)
Business Rule:  - Only authorized sites from master contract can be selected
                - Site selection triggers organization population
                - Validation ensures site is authorized on selected contract
Impact:         Master contract control - enforces site authorization
                Multi-org support - properly sets organization from site
Compliance:     TR18324 (PO org differs from master contract org)
                ALM 1374 (Master contract unauthorized site validation)

BUSINESS CONTEXT (PWC Analysis)
--------------------------------
Purpose:        Site authorization for contract association (Plus module)
Business Rule:  - Only authorized sites from master contract can be selected
                - Site selection triggers organization population
                - Validation ensures site is authorized on selected contract
Impact:         Master contract control - enforces site authorization
                Multi-org support - properly sets organization from site
Compliance:     TR18324 (PO org differs from master contract org)
                ALM 1374 (Master contract unauthorized site validation)

IMPLEMENTATION DETAILS
----------------------
RETRIEVE_LIST Event:
- Filters site lookup to CONTRACTAUTH.authsiteid only
- Shows sites authorized for parent contract number and revision

ACTION Event:
- Gets organization from SITE table for selected site
- Sets ASSOCCONTINPUT.orgid based on site's organization

VALIDATE Event (ALM 1374):
- Validates selected site is actually authorized on contract
- Throws error if site not in CONTRACTAUTH for contract/revision
- Prevents creation of releases for unauthorized sites

FILTER LOGIC (RETRIEVE_LIST)
-----------------------------
Show only sites WHERE:
  siteid IN (
    SELECT authsiteid FROM contractauth 
    WHERE contractnum = parent.contractnum
    AND revisionnum = parent.revisionnum
  )

VALIDATION LOGIC (ALM 1374)
----------------------------
Check that selected site exists in:
  contractauth WHERE 
    contractnum = parent.contractnum
    AND revisionnum = parent.revisionnum  
    AND authsiteid = selected.siteid

FIELD DEPENDENCIES
------------------
Input Field:   ASSOCCONTINPUT.siteid (user selection)
Parent:        Contract.contractnum, Contract.revisionnum
Lookup:        CONTRACTAUTH.authsiteid, SITE.orgid
Output Field:  ASSOCCONTINPUT.orgid
Validation:    CONTRACTAUTH existence check

ERROR HANDLING
--------------
Error Code:     contract, tmg_NotValidSite
Error Message:  "Site {siteid} is not authorized for contract {contractnum}"
Parameters:     [contractnum, siteid]

CONVERSION NOTES
----------------
Java Source:    TMG_FldSiteId.java (plus/app/contract/virtual package)
Complexity:     Medium - Multi-event with list filter, action, and validation
Pattern:        Combined RETRIEVE_LIST + ACTION + VALIDATE events
Dependencies:   Virtual object ASSOCCONTINPUT, CONTRACTAUTH, SITE relationships
Original:       Satyapal Sangwan (IBM) - SC-V5
                SS (TR18324), KC (ALM 1374)

CHANGE HISTORY
--------------
Date        Developer   Version   Description
----------  ----------  --------  ---------------------------------------------
2025-01-15  SDK/PWC     1.0       Initial Python conversion from Java
                                  Source: TMG_FldSiteId.java (Plus module)
                                  Includes TR18324 and ALM 1374 fixes

================================================================================
"""

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.assoccontinput.siteid")

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "assoccontinput.siteid.validate",
    "description": "Filter, populate, and validate authorized sites for contract association",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCASSOCCONTINPUTSITEID_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter to authorized sites from master contract",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "event": "RETRIEVE_LIST"
        },
        {
            "launchPointName": "SCASSOCCONTINPUTSITEID_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Set organization from site selection",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "event": "ACTION"
        }
    ]
}

launchPointConfig_Validate = {
    "launchpoint": "SCASSOCCONTINPUTSITEID_VALIDATE",
    "description": "Validate site is authorized on contract (ALM 1374)",
    "type": "ATTRIBUTE",
    "object": "ASSOCCONTINPUT",
    "attribute": "SITEID",
    "event": "VALIDATE"
}

try:
    # Get the MboValue and MBO
    mbo_value = mbo
    assoccont_mbo = mbo_value.getMbo()
    
    # Determine event type
    event_type = launchpoint.get("event") if "launchpoint" in dir() else "ACTION"
    
    logger.debug("=== Associate Contract Input Site ID - Event: {} ===".format(event_type))
    
    # Get parent contract
    parent_contract = assoccont_mbo.getOwner()
    
    if parent_contract is None:
        logger.warn("No parent contract found")
        scriptExit()
    
    contract_num = parent_contract.getString("contractnum")
    revision_num = parent_contract.getString("revisionnum")
    
    logger.debug("Parent contract: {}, revision: {}".format(contract_num, revision_num))
    
    # ========== RETRIEVE_LIST Event ==========
    if event_type == "RETRIEVE_LIST":
        logger.debug("Filtering site list to authorized sites")
        
        # Get the site list
        site_list = mbo_value.getList()
        
        if site_list is not None:
            # Build WHERE clause for authorized sites
            where_clause = "siteid in (select authsiteid as siteid from contractauth where contractnum ='{}' and revisionnum ='{}')".format(
                contract_num, revision_num)
            
            site_list.setWhere(where_clause)
            
            logger.debug("Applied authorized site filter")
    
    # ========== ACTION Event ==========
    elif event_type == "ACTION":
        logger.debug("Processing site selection action")
        
        if not mbo_value.isNull():
            site_id = mbo_value.getString()
            logger.debug("Site selected: {}".format(site_id))
            
            # Get organization for this site (TR18324)
            sqf = SqlFormat(assoccont_mbo, "siteid=:1")
            sqf.setObject(1, "SITE", "SITEID", site_id)
            
            site_set = assoccont_mbo.getMboSet("$siteOrg", "SITE", sqf.format())
            
            if not site_set.isEmpty():
                site_mbo = site_set.getMbo(0)
                
                if site_mbo is not None:
                    org_id = site_mbo.getString("ORGID")
                    
                    # Set organization from site
                    assoccont_mbo.setValue("orgid", org_id, MboConstants.NOACCESSCHECK)
                    
                    logger.debug("Set orgid to {} from site {}".format(org_id, site_id))
                
                site_set.close()
            else:
                logger.warn("No SITE record found for siteid: {}".format(site_id))
    
    # ========== VALIDATE Event (ALM 1374) ==========
    elif event_type == "VALIDATE":
        logger.debug("Validating site authorization")
        
        if not mbo_value.isNull():
            site_id = mbo_value.getString()
            
            logger.debug("Validating site: {}".format(site_id))
            
            # Get MXServer and check CONTRACTAUTH
            mx_server = MXServer.getMXServer()
            user_info = mx_server.getUserInfo("maxadmin")
            
            contractauth_set = mx_server.getMboSet("contractauth", user_info)
            
            try:
                # Build WHERE clause to check authorization
                where_clause = "contractnum ='{}' and revisionnum ={} and authsiteid = '{}'".format(
                    contract_num, revision_num, site_id)
                
                contractauth_set.setWhere(where_clause)
                
                # Check if authorized site exists
                if contractauth_set.isEmpty():
                    logger.error("Site {} not authorized for contract {}".format(site_id, contract_num))
                    
                    # Throw application exception with parameters
                    params = [contract_num, site_id]
                    raise MXApplicationException("contract", "tmg_NotValidSite", params)
                else:
                    logger.debug("Site {} is authorized for contract {}".format(site_id, contract_num))
            
            finally:
                # Always close the MboSet
                contractauth_set.close()
        else:
            logger.debug("Site ID is null - no validation performed")
    
except MXApplicationException:
    # Re-raise application exceptions (business rule violations)
    raise
    
except Exception as e:
    logger.error("Error in Associate Contract Input Site ID handler: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "assoccontinput.siteid.validate",
    "description": "Filter, populate, and validate authorized sites for contract association",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCASSOCCONTINPUTSITEID_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter to authorized sites from master contract",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "event": "RETRIEVE_LIST"
        },
        {
            "launchPointName": "SCASSOCCONTINPUTSITEID_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Set organization from site selection",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "SITEID",
            "event": "ACTION"
        }
    ]
}
