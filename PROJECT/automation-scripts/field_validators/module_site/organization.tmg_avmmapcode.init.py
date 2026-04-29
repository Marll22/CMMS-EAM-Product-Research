################################################################################
# Script: organization.tmg_avmmapcode.init.py
# Purpose: Make TMG_AVMMAPCODE field read-only after first save
# Original Java: TMG_FldOrganizationScavmmapcode.java (132 lines)
# Module: 23 - Site
# Business Area: Organization AVM Map Code Management
# TR/PPM: None specified
#
# PWC Analysis:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.ORGANIZATION.TMG_AVMMAPCODE
#
# Business Logic:
# This script manages the TMG_AVMMAPCODE field on the ORGANIZATION object by
# making it read-only after a value is entered and saved for the first time.
# This prevents modification of the AVM map code once it has been established,
# ensuring data integrity and preventing accidental changes to critical
# organizational mapping information. The field remains editable only during
# initial record creation (when toBeAdded() is true).
#
# Key Methods:
# - runInitialize(): Checks if record exists and field has value, then sets read-only
#
# Expected Outcome:
# - When record is being added (new): Field remains editable
# - When record exists and TMG_AVMMAPCODE has value: Field becomes read-only (flag 7L)
# - When record exists but TMG_AVMMAPCODE is null: Field remains editable
# - Prevents accidental modification of established AVM map codes
#
# Conversion Notes:
# - Java used flag 7L (READONLY flag in MboConstants)
# - Java checked !toBeAdded() to identify existing records
# - Java used isNull() to check if field has value
# - Python uses same pattern: check toBeAdded(), check isNull(), set field flag
# - Flag 7L = MboConstants.READONLY (prevents user modification)
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.organization.tmg_avmmapcode.init")


def runInitialize(mboValue, mbo):
    # Make TMG_AVMMAPCODE field read-only after first save to prevent
    # modification of established AVM map codes.
    #
    # Args:
    #   mboValue: The MboValue object for the TMG_AVMMAPCODE field
    #   mbo: The current ORGANIZATION MBO
    
    try:
        # Check if this is an existing record (not being added)
        if not mbo.toBeAdded():
            # Check if TMG_AVMMAPCODE field has a value
            if not mbo.isNull("TMG_AVMMAPCODE"):
                # Make field read-only (flag 7L = READONLY)
                logger.debug("TMG_AVMMAPCODE has value on existing record, setting read-only")
                mbo.setFieldFlag("TMG_AVMMAPCODE", MboConstants.READONLY, True)
            else:
                logger.debug("TMG_AVMMAPCODE is null on existing record, field remains editable")
        else:
            logger.debug("New organization record, TMG_AVMMAPCODE field remains editable")
            
    except Exception as e:
        logger.error("Error initializing TMG_AVMMAPCODE field: " + str(e))
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "organization.tmg_avmmapcode.init",
    "description": "Make TMG_AVMMAPCODE field read-only after first save",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCORGAVMMAPCODE_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ORGANIZATION",
            "attributeName": "TMG_AVMMAPCODE",
            "description": "Set TMG_AVMMAPCODE read-only after initial save to prevent modification",
            "runInitialize": True
        }
    ]
}
