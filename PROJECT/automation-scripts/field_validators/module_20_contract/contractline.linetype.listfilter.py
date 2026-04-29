################
# Script: Contract Line Type List Filter
# Object/Field: CONTRACTLINE.LINETYPE
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: contractline.linetype.listfilter.py
#
# Conversion: Converted from TMG_FldContractLineLineType.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\TMG_FldContractLineLineType.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter line type domain values - remove MATERIAL/SERVICE for ORG1 organization.
#          Provides customized list of contract line types based on organization.
#
# Business Logic:
# - Checks if organization is 'ORG1'
# - For ORG1: Removes MATERIAL and SERVICE from line type list
# - For other orgs: Shows all line types (default behavior)
# - Uses reverse iteration to safely remove items during loop
# - Filters applied at runtime to domain value list
# - Retrieves filtered list of line types via getList method
# - Removes line types MATERIAL and SERVICE if organization is ORG1
# - Contract line configuration - enforces ORG1 procurement rules
# - Custom business rule for specialized organizational requirements
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Organization-specific line type restrictions for contracts
#
# Launch Points: 1
# - SCCONTRACTLINETYPE_LIST (CONTRACTLINE.LINETYPE, RETRIEVE_LIST event)
#
# Dependencies: Organization context, LINETYPE domain
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldContractLineLineType.java (v1.1)
################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.contractline.linetype")

# Get the MboValue and MBO
mbo_value = mbo
contractline_mbo = mbo_value.getMbo()

try:
    logger.debug("=== Contract Line Type List Filter ===")
    
    # Get the organization ID
    org_id = contractline_mbo.getString("orgid")
    logger.debug("Organization: {}".format(org_id))
    
    # Get the line type list
    linetype_list = mbo_value.getList()
    
    # Check if organization is ORG1
    if org_id is not None and org_id.upper() == "ORG1":
        logger.debug("ORG1 organization detected - removing MATERIAL and SERVICE line types")
        
        # Get count before filtering
        number_of_types = linetype_list.count()
        logger.debug("Total line types before filter: {}".format(number_of_types))
        
        # Iterate in reverse to safely remove items
        for i in range(number_of_types - 1, -1, -1):
            linetype_mbo = linetype_list.getMbo(i)
            
            if linetype_mbo is not None:
                maxvalue = linetype_mbo.getString("maxvalue")
                
                # Remove MATERIAL or SERVICE line types for ORG1
                if maxvalue is not None and (maxvalue.upper() == "MATERIAL" or maxvalue.upper() == "SERVICE"):
                    logger.debug("Removing line type: {}".format(maxvalue))
                    linetype_list.remove(linetype_mbo)
        
        logger.debug("ORG1 line type restrictions applied")
        logger.debug("Removed MATERIAL and SERVICE line types from selection")
    else:
        logger.debug("Non-ORG1 organization - no line type restrictions applied")

except Exception as e:
    logger.error("Error in contract line type list filter: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "contractline.linetype.listfilter",
    "description": "Contract Line Type List Filter - Remove MATERIAL/SERVICE for ORG1 organization",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTRACTLINETYPE_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters line type list based on organization (ORG1 restrictions)",
            "objectName": "CONTRACTLINE",
            "attributeName": "LINETYPE",
            "event": "RETRIEVE_LIST"
        }
    ]
}
