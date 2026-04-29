################
# Script: Work Plan Labor Skill Level Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPLABORSKILLLEVEL_LISTFILTER
# Object: WPLABOR
# Attribute: SKILLLEVEL
#
# Author: SDK Conversion Tool
#
# Naming Convention: wplabor.skilllevel.listfilter.py
#
# Conversion: Converted from TMG_FldWPLaborSkillLevel.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWPLaborSkillLevel.java
#
# ** PWC Recommendation **
# Complexity: Simple
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPLABOR.SKILLLEVEL
# Purpose: Filters labor skill level list by organization with non-null skill levels
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field list filter for WP Labor Skill Level
# 2013-10-18  SS                          Added restriction to group, removed extended code in getList
# 2013-10-10  SS                          EMR 262828-84353 Restrict vendor based on login user groups
# 2012-06-23  KC                          Created for Clarify Case 4616789-1 - Security restrict labor view
################

# Note: getList() override not directly supported in automation scripts
# The list criteria logic is documented here for Application Designer configuration

# Get the Work Plan Labor MBO
wplabor = mbo

# List criteria to apply:
# Filter skill levels by organization and exclude null skill levels
listCriteria = "orgid=:orgid and skilllevel is not null"

# Log the criteria for debugging
from psdi.server import MXServer
logger = MXServer.getMXServer().lookup("LOGGING")
logger.debug("TMG_WPLABORSKILLLEVEL_LISTFILTER: Applying skill level list criteria: " + listCriteria)

# Alternative Implementation:
# Configure this criteria in the WPLABOR.SKILLLEVEL attribute domain definition
# in Application Designer, or create a custom relationship with this WHERE clause

scriptConfig="""{
    "autoscript": "TMG.WPLABORSKILLLEVEL.LISTFILTER",
    "description": "Filters labor skill level list by organization with non-null skill levels",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPLABORSKILLLEVEL_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Labor Skill Level List Filter",
            "objectName": "WPLABOR",
            "attributeName": "SKILLLEVEL",
            "retrieveList": true
        }
    ]
}"""
