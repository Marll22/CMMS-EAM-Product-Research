################################################################################
# Script: assoccontinput.contracttype.action.py
# Purpose: Manage SITEID field readonly state based on contract type
# Original Java: TMG_FldContractType.java (41 lines)
# Module: 24 - Virtual Field Validators
# Business Area: Contract Management - Contract Type Selection
# TR/PPM: ALM 4470
#
# PWC Analysis:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.ASSOCCONTINPUT.CONTRACTTYPE
#
# Business Logic:
# This script manages the SITEID field behavior based on the selected contract
# type. When the contract type is "PO", the SITEID is set to the user's insert
# site and made read-only. For other contract types, the SITEID is cleared and
# made read-only. This ensures proper site assignment based on contract type.
# The CONTRACTNUM field is always cleared when contract type changes.
#
# Key Methods:
# - runAction(): Manages SITEID readonly state and value based on contract type
#
# Expected Outcome:
# - CONTRACTNUM is always cleared (set to null)
# - When CONTRACTTYPE = "PO":
#   * SITEID set to user's insert site
#   * SITEID made read-only
# - When CONTRACTTYPE != "PO":
#   * SITEID cleared (set to null)
#   * SITEID made read-only
# - Prevents duplicate PO numbers (ALM 4470 fix)
#
# Conversion Notes:
# - Java used getMboValue() to get other fields
# - Java used NOVALIDATION_AND_NOACTION flag
# - Python uses same flag pattern: MboConstants.NOVALIDATION_AND_NOACTION
# - Java used setFlag(READONLY, true/false)
# - Python uses setFieldFlag() with MboConstants.READONLY
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.assoccontinput.contracttype.action")


def runAction(mboValue, mbo):
    # Manage SITEID field readonly state and value based on contract type.
    # Clears CONTRACTNUM and sets SITEID appropriately for the contract type.
    #
    # Args:
    #   mboValue: The MboValue object for the CONTRACTTYPE field
    #   mbo: The current ASSOCCONTINPUT MBO
    
    try:
        # Get the contract type value
        contract_type = mboValue.getString()
        
        logger.debug("Contract type: " + str(contract_type))
        
        # Always clear CONTRACTNUM when contract type changes (ALM 4470 fix)
        mbo.setValue("CONTRACTNUM", None, MboConstants.NOVALIDATION_AND_NOACTION)
        logger.debug("Cleared CONTRACTNUM field")
        
        if contract_type and contract_type == "PO":
            # For PO contracts: Set SITEID to user's insert site
            logger.debug("Contract type is PO, setting SITEID to user's insert site")
            
            # Make SITEID editable temporarily
            mbo.setFieldFlag("SITEID", MboConstants.READONLY, False)
            
            # Get user's insert site
            userInfo = mbo.getOwner().getUserInfo()
            insert_site = userInfo.getInsertSite()
            
            logger.debug("Setting SITEID to: " + str(insert_site))
            mbo.setValue("SITEID", insert_site)
            
            # Make SITEID read-only
            mbo.setFieldFlag("SITEID", MboConstants.READONLY, True)
            
        else:
            # For non-PO contracts: Clear SITEID
            logger.debug("Contract type is not PO, clearing SITEID")
            
            # Make SITEID editable temporarily
            mbo.setFieldFlag("SITEID", MboConstants.READONLY, False)
            
            # Clear SITEID
            mbo.setValue("SITEID", None, MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Make SITEID read-only
            mbo.setFieldFlag("SITEID", MboConstants.READONLY, True)
            
    except Exception as e:
        logger.error("Error managing SITEID for contract type: " + str(e))
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "assoccontinput.contracttype.action",
    "description": "Manage SITEID field readonly state based on contract type",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCASSOCCONTTYPE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ASSOCCONTINPUT",
            "attributeName": "CONTRACTTYPE",
            "description": "Set SITEID based on contract type (PO vs non-PO)",
            "runAction": True
        }
    ]
}
