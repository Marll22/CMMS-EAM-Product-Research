"""
================================================================================
Maximo Automation Script: Purchase View Contract Type Action Handler
================================================================================

SCRIPT METADATA
---------------
Script Name:    purchview.contracttype.action.py
Description:    Handles contract type changes on Purchase Contracts. Automatically
                sets/clears related checkbox fields based on contract type selection.
                Sets tmg_autorelease to false and porequired to true.
                
Object/Attribute: PURCHVIEW.CONTRACTTYPE
Event:          ACTION
Launch Point:   SCPURCHVIEWCONTRACTTYPE_ACTION

BUSINESS CONTEXT (PWC Analysis)
--------------------------------
Purpose:        Contract type behavior configuration automation
Business Rule:  When contract type changes:
                - Always set tmg_autorelease = false (no auto-release)
                - Always set porequired = true (PO required)
                - Note: CANEXCEEDVOLUME, CREATEREL, ADDLINESONUSE now handled by base Maximo
Impact:         Contract workflow control - ensures proper PO and release behavior
                Purchasing compliance - PO requirement enforcement
Compliance:     TR7507 fix - PO required flag consistency

IMPLEMENTATION DETAILS
----------------------
- Triggered on ACTION event (after contract type selection)
- Clears tmg_autorelease checkbox (custom field for auto-release control)
- Sets porequired to true (base Maximo field)
- Uses NOVALIDATION_AND_NOACTION flags to prevent circular triggers

FIELD BEHAVIOR
--------------
After contract type change:
- tmg_autorelease → false (no automatic release creation)
- porequired → true (purchase orders required for this contract)

Base Maximo now handles:
- canexceedvolume (can exceed contract volume)
- createrel (create releases)
- addlinesonuse (add lines on use)

FIELD DEPENDENCIES
------------------
Input Field:   PURCHVIEW.contracttype
Output Fields: PURCHVIEW.tmg_autorelease (cleared to false)
               PURCHVIEW.porequired (set to true)

ERROR HANDLING
--------------
- Uses NOACCESSCHECK flag to bypass security
- Uses NOVALIDATION_AND_NOACTION to prevent cascading events

CONVERSION NOTES
----------------
Java Source:    TMG_FldPurchViewContractType.java
Complexity:     Low - Simple field value setting
Pattern:        ACTION event with field updates
Dependencies:   Custom field tmg_autorelease
Original:       RAD, SB (TR006590, TR7507, TR12725)
                TR12725: Removed manual setting of CANEXCEEDVOLUME, CREATEREL, ADDLINESONUSE
                         (now handled by base Maximo code)

CHANGE HISTORY
--------------
Date        Developer   Version   Description
----------  ----------  --------  ---------------------------------------------
2025-01-15  SDK/PWC     1.0       Initial Python conversion from Java
                                  Source: TMG_FldPurchViewContractType.java
                                  Includes TR7507 fix (porequired=true)

================================================================================
"""

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.purchview.contracttype")

# Script configuration for Launch Point reference
scriptConfig = {
    "autoscript": "SCPURCHVIEWCONTRACTTYPE",
    "description": "Set contract checkbox fields when contract type changes",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR"
}

# Launch Point Configuration
launchPointConfig = {
    "launchpoint": "SCPURCHVIEWCONTRACTTYPE_ACTION",
    "description": "Configure purchase contract behavior on type change",
    "type": "ATTRIBUTE",
    "object": "PURCHVIEW",
    "attribute": "CONTRACTTYPE",
    "event": "ACTION",
    "condition": None,
    "autokey": "SCPURCHVIEWCONTRACTTYPE"
}

try:
    # Get the MboValue and MBO
    mbo_value = mbo
    purchview_mbo = mbo_value.getMbo()
    
    logger.debug("=== Purchase View Contract Type ACTION ===")
    
    contract_type = mbo_value.getString() if not mbo_value.isNull() else None
    logger.debug("Contract type: {}".format(contract_type))
    
    # Clear tmg_autorelease flag (custom field for auto-release control)
    purchview_mbo.setValue("tmg_autorelease", False, 
                          MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug("Set tmg_autorelease = false")
    
    # Set porequired to true (fix for TR7507)
    purchview_mbo.setValue("porequired", True,
                          MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug("Set porequired = true")
    
    # Note: TR12725 - Base Maximo now handles:
    # - canexceedvolume
    # - createrel  
    # - addlinesonuse
    # These fields are no longer manually set by this script
    
    logger.debug("=== Purchase View Contract Type ACTION Complete ===")
    
except Exception as e:
    logger.error("Error in Purchase View Contract Type ACTION: {}".format(str(e)))
    raise
