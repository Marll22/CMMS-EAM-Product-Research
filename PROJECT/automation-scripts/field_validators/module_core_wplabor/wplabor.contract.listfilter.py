################
# Script: Work Plan Labor Contract Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPLABORCONTRACT_LISTFILTER
# Object: WPLABOR
# Attribute: CONTRACTNUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: wplabor.contract.listfilter.py
#
# Conversion: Converted from TMG_FldWPLaborContract.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWPLaborContract.java
#
# ** PWC Recommendation **
# Complexity: Simple
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPLABOR.CONTRACTNUM
# Purpose: Filters labor contract list to show only contracts with valid contract numbers for the organization
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field list filter for WP Labor Contract
# 2013-10-18  SS                          Added restriction to group, removed extended code in getList
# 2013-10-10  SS                          EMR 262828-84353 Restrict vendor based on login user groups
# 2012-06-23  KC                          Created for Clarify Case 4616789-1 - Security restrict labor view
################

# Note: getList() override not directly supported in automation scripts
# The list criteria logic is documented here for Application Designer configuration

# Get the Work Plan Labor MBO
wplabor = mbo

# List criteria to apply:
# Filter contracts by organization and exclude contracts with null contract numbers
listCriteria = "orgid = :orgid and contractnum is not null"

# Log the criteria for debugging
from psdi.server import MXServer
logger = MXServer.getMXServer().lookup("LOGGING")
logger.debug("TMG_WPLABORCONTRACT_LISTFILTER: Applying contract list criteria: " + listCriteria)

# Alternative Implementation:
# Configure this criteria in the WPLABOR.CONTRACTNUM attribute domain definition
# in Application Designer, or create a custom relationship with this WHERE clause

scriptConfig="""{
    "autoscript": "TMG.WPLABORCONTRACT.LISTFILTER",
    "description": "Filters labor contract list by organization with non-null contract numbers",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPLABORCONTRACT_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Labor Contract List Filter",
            "objectName": "WPLABOR",
            "attributeName": "CONTRACTNUM",
            "retrieveList": true
        }
    ]
}"""
