################
# Script: Work Plan Labor Craft Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPLABORCRAFT_LISTFILTER
# Object: WPLABOR
# Attribute: CRAFT
#
# Author: SDK Conversion Tool
#
# Naming Convention: wplabor.craft.listfilter.py
#
# Conversion: Converted from TMG_FldWPLaborCraft.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWPLaborCraft.java
#
# ** PWC Recommendation **
# Complexity: Simple
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPLABOR.CRAFT
# Purpose: Filters labor craft list by organization
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field list filter for WP Labor Craft
# 2013-10-18  SS                          Added restriction to group, removed extended code in getList
# 2013-10-10  SS                          EMR 262828-84353 Restrict vendor based on login user groups
# 2012-06-22  KC                          Created for Clarify Case 4616789-1 - Security restrict labor view
################

# Note: getList() override not directly supported in automation scripts
# The list criteria logic is documented here for Application Designer configuration

# Get the Work Plan Labor MBO
wplabor = mbo

# List criteria to apply:
# Filter crafts by organization
listCriteria = "orgid=:orgid"

# Log the criteria for debugging
from psdi.server import MXServer
logger = MXServer.getMXServer().lookup("LOGGING")
logger.debug("TMG_WPLABORCRAFT_LISTFILTER: Applying craft list criteria: " + listCriteria)

# Alternative Implementation:
# Configure this criteria in the WPLABOR.CRAFT attribute domain definition
# in Application Designer, or create a custom relationship with this WHERE clause

scriptConfig="""{
    "autoscript": "TMG.WPLABORCRAFT.LISTFILTER",
    "description": "Filters labor craft list by organization",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPLABORCRAFT_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Labor Craft List Filter",
            "objectName": "WPLABOR",
            "attributeName": "CRAFT",
            "retrieveList": true
        }
    ]
}"""
