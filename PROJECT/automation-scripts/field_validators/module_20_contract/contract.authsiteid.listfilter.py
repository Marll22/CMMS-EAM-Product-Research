################
# Script: Contract Authorized Site ID List Filter
# Object/Field: CONTRACT.AUTHSITEID
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: contract.authsiteid.listfilter.py
#
# Conversion: Converted from TMG_FldContractAuthSiteID.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\TMG_FldContractAuthSiteID.java
# PWC Analysis: Convert to AutoScript: No, Complexity: Medium, Status: Good
#
# Purpose: Overrides the base Maximo constructor to set the list criteria based on
#          whether the Mbo is marked as a zombie (new record).
#
# Business Logic:
# - Filters sites sharing itemset AND companyset with contract organization
# - Zombie (new record): Uses user's default organization for hierarchy lookup
# - Existing record: Uses :orgid bind variable for current record organization
# - Configures selection criteria for ContractAuthSiteID field appropriately
# - If parent Mbo is zombie: sets static where clause based on default org ID
# - If existing: uses parameterized criteria to dynamically filter by current org
# - SOX compliance - restricts contract visibility by organizational boundaries
# - Multi-site contract access control and organizational security
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: No
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Contract site authorization enforcement, SOX compliance
#
# Launch Points: 1
# - SCCONTRACTAUTHSITEID_LIST (CONTRACTAUTH.AUTHSITEID, RETRIEVE_LIST event)
#
# Dependencies: ORGANIZATION table, user profile default organization
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldContractAuthSiteID.java (TR15730)
################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.contract.authsiteid")

# Get the MboValue and MBO
mbo_value = mbo
contract_mbo = mbo_value.getMbo()

try:
    logger.debug("=== Contract Authorized Site ID List Filter ===")
    logger.debug("Contract: {}".format(contract_mbo.getString("contractnum") if not contract_mbo.isNull("contractnum") else "NEW"))
    
    # Get the list to filter
    list_mbo_set = mbo_value.getList()
    
    # Get the owner MBO (may be zombie/new)
    owner = contract_mbo.getOwner()
    
    # Check if this is a new (zombie) contract
    is_zombie = owner.isZombie() if owner is not None else contract_mbo.isZombie()
    
    logger.debug("Is zombie (new record): {}".format(is_zombie))
    
    if is_zombie:
        # For new records, use user's default organization
        user_profile = contract_mbo.getProfile()
        default_org_id = user_profile.getDefaultOrg()
        
        logger.debug("Default organization for new record: {}".format(default_org_id))
        
        # Build WHERE clause with literal orgid (since no :orgid bind available for zombie)
        where_clause = """
            orgid in (
                select orgid from organization 
                where itemsetid in (
                    select itemsetid from organization where orgid='{0}'
                )
                and companysetid in (
                    select companysetid from organization where orgid='{0}'
                )
            )
        """.format(default_org_id)
        
    else:
        # For existing records, use bind variable for current record's orgid
        where_clause = """
            orgid in (
                select orgid from organization 
                where itemsetid in (
                    select itemsetid from organization where orgid=:orgid
                ) 
                and companysetid in (
                    select companysetid from organization where orgid=:orgid
                )
            )
        """
    
    # Apply the WHERE clause
    list_mbo_set.setWhere(where_clause)
    logger.debug("Applied WHERE clause for authorized site filtering")
    logger.debug("Filtered to sites sharing itemset and companyset with contract org")

except Exception as e:
    logger.error("Error in contract authorized site ID list filter: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "contract.authsiteid.listfilter",
    "description": "Contract Authorized Site ID List Filter - Organization hierarchy filtering",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTRACTAUTHSITEID_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters authorized site lookup based on itemset and companyset",
            "objectName": "CONTRACTAUTH",
            "attributeName": "AUTHSITEID",
            "event": "RETRIEVE_LIST"
        }
    ]
}
