################
# Script: Contract Labor Address Skill Level Validation
# Object/Field: TMG_CONTLABORADDR.TMG_SKILLLEVEL
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: contractlaboraddr.skilllevel.action.py
#
# Conversion: Converted from TMG_FldContLaborAddrSkillLevel.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\labor\TMG_FldContLaborAddrSkillLevel.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Validates uniqueness of labor rate adders on Labor Rate Contracts.
#          Ensures only one rate adder exists per combination of material type,
#          craft, and skill level.
#
# Business Logic:
# - Validates on ACTION event (after user input)
# - Checks for existing records with same combination
# - Query includes: contractnum, revisionnum, rateaddrtype, craft, skilllevel, orgid
# - Throws error if duplicate combination found
# - Only validates against other existing records (not self)
# - Validates uniqueness based on specific attributes (contract, revision, rate type, craft, skill)
# - Throws MXApplicationException if duplicate contract labor address entry exists
# - Ensures data integrity by preventing duplicate entries
# - Contract pricing integrity - prevents duplicate labor rate adders
# - Ensures accurate labor costing on work orders
# - Financial controls - single rate per craft/skill combination
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Labor rate contract adder uniqueness enforcement
#
# Launch Points: 1
# - SCCONTLABORADDRSKILLLEVEL_ACTION (TMG_CONTLABORADDR.TMG_SKILLLEVEL, ACTION event)
#
# Dependencies: TMG_CONTLABORADDR custom table, parent CONTRACT relationship
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldContLaborAddrSkillLevel.java (SS 06/07/2010)
################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.contractlaboraddr.skilllevel")

try:
    # Get the contract labor address MBO
    contlaboraddr_mbo = mbo
    
    if contlaboraddr_mbo is not None:
        logger.debug("=== Contract Labor Address Skill Level Validation ===")
        
        # Get parent contract
        contract_mbo = contlaboraddr_mbo.getOwner()
        
        if contract_mbo is None:
            logger.debug("No parent contract found - skipping validation")
            scriptExit()
        
        # Get values for uniqueness check
        contract_num = contract_mbo.getString("contractnum")
        revision_num = contract_mbo.getString("revisionnum")
        rate_adder_type = contlaboraddr_mbo.getString("tmg_rateaddrtype")
        craft = contlaboraddr_mbo.getString("tmg_craft")
        skill_level = contlaboraddr_mbo.getString("tmg_skilllevel")
        org_id = contract_mbo.getString("orgid")
        
        logger.debug("Checking uniqueness for: Contract={}, Rev={}, Type={}, Craft={}, Skill={}".format(
            contract_num, revision_num, rate_adder_type, craft, skill_level))
        
        # Build query to check for duplicates
        sqf = SqlFormat(contlaboraddr_mbo, 
                       "tmg_contractnum=:1 and tmg_revisionnum=:2 and tmg_rateaddrtype=:3 and tmg_craft=:4 and tmg_skilllevel=:5 and orgid=:6")
        
        sqf.setObject(1, "TMG_CONTLABORADDR", "tmg_contractnum", contract_num)
        sqf.setObject(2, "TMG_CONTLABORADDR", "tmg_revisionnum", revision_num)
        sqf.setObject(3, "TMG_CONTLABORADDR", "tmg_rateaddrtype", rate_adder_type)
        sqf.setObject(4, "TMG_CONTLABORADDR", "tmg_craft", craft)
        sqf.setObject(5, "TMG_CONTLABORADDR", "tmg_skilllevel", skill_level)
        sqf.setObject(6, "TMG_CONTLABORADDR", "orgid", org_id)
        
        # Query for existing records with this combination
        existing_set = contlaboraddr_mbo.getMboSet("$TMG_CONTLABORADDR", "TMG_CONTLABORADDR", sqf.format())
        
        # Check if a duplicate exists
        existing_mbo = existing_set.getMbo(0)
        
        if existing_mbo is not None:
            # Found an existing record with same combination - this is a duplicate
            logger.error("Duplicate labor rate adder found: Contract={}, Type={}, Craft={}, Skill={}".format(
                contract_num, rate_adder_type, craft, skill_level))
            
            # Close the set before throwing exception
            existing_set.close()
            
            # Throw application exception
            raise MXApplicationException("tmg_contlaboraddr", "tmg_uniquecontlaborrateadder")
        
        logger.debug("No duplicate found - validation passed")
        
        # Close the temporary set
        existing_set.close()
        
except MXApplicationException:
    # Re-raise application exceptions (these are business rule violations)
    raise
    
except Exception as e:
    logger.error("Error validating contract labor address skill level: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "contractlaboraddr.skilllevel.action",
    "description": "Validate uniqueness of labor rate adder by craft/skill level",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTLABORADDRSKILLLEVEL_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Ensure unique labor rate adder per craft/skill combination",
            "objectName": "TMG_CONTLABORADDR",
            "attributeName": "TMG_SKILLLEVEL",
            "event": "ACTION"
        }
    ]
}
