################################################################################
# Script: prline.tmg_shipto.init.py
# Purpose: Initialize Ship To address field with organization-based list criteria
# Original Java: TMG_FldPRLineShipTo.java (20 lines)
# Module: 21 - PR (Purchase Requisition)
# Business Area: Purchase Requisition Line Ship To Address
# TR/PPM: CC4590163-1
#
# PWC Analysis:
# - Complexity: Simple
# - Convert to AutoScript: No
# - No External Libraries used
# - Quality: Good
# - Usage: Not found in MAXATTRIBUTE
#
# Business Logic:
# This script initializes the TMG_SHIPTO field on PRLINE with a list criteria
# that filters organizations based on the site's organization. The list is
# restricted to show only organizations that match the orgid of the site 
# associated with the current siteid.
#
# Key Methods:
# - runInitialize(): Sets list criteria for Ship To address lookup
#
# Expected Outcome:
# - List criteria set to: "orgid = (select orgid from site where siteid = :siteid)"
# - Only organizations linked to the current site are shown in the lookup
# - Ensures Ship To addresses are valid for the site's organization
#
# Conversion Notes:
# - Java used setListCriteria() in constructor
# - Python uses setListCriteria() in runInitialize() event
# - Uses bind variable :siteid for dynamic filtering
# - Extends FldAddressCode functionality
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.prline.tmg_shipto.init")


def runInitialize(mboValue, mbo):
    # Initialize the TMG_SHIPTO field with organization-based list criteria.
    # Filters organizations to show only those linked to the current site's orgid.
    #
    # Args:
    #   mboValue: The MboValue object for the TMG_SHIPTO field
    #   mbo: The current PRLINE MBO
    
    try:
        # Set list criteria to filter organizations by site's orgid
        # This ensures only organizations linked to the current site are shown
        list_criteria = "orgid = (select orgid from site where siteid = :siteid)"
        
        logger.debug("Setting Ship To list criteria: " + list_criteria)
        mboValue.setListCriteria(list_criteria)
        
    except Exception as e:
        logger.error("Error initializing TMG_SHIPTO field: " + str(e))
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "prline.tmg_shipto.init",
    "description": "Initialize Ship To address field with organization-based list criteria",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRLINESHIPTO_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PRLINE",
            "attributeName": "TMG_SHIPTO",
            "description": "Filter Ship To addresses by site organization",
            "runInitialize": True
        }
    ]
}
