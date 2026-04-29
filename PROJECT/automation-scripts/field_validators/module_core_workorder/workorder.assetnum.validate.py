################
# Script: Work Order Asset Number Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WOASSETNUM_VALIDATE
# Object: WORKORDER
# Attribute: ASSETNUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: workorder.assetnum.validate.py
#
# Conversion: Converted from TMG_FldWOAssetnum.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWOAssetnum.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WORKORDER.ASSETNUM
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WO Asset Number
################

from psdi.mbo import MboConstants

# Script: TMG_FldWOAssetnum - action() method
# Purpose: Set GLACCOUNT field to readonly when ASSETNUM is set

# Set the GLACCOUNT field to readonly
# This prevents users from modifying the GL account once an asset is selected
mbo.setFieldFlag("GLACCOUNT", MboConstants.READONLY, True)

scriptConfig="""{
    "autoscript": "TMG.WOASSETNUM.VALIDATE",
    "description": "Sets GLACCOUNT field readonly when asset is selected on work order",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WOASSETNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Work Order Asset Number Validator",
            "objectName": "WORKORDER",
            "attributeName": "ASSETNUM",
            "runAction": true
        }
    ]
}"""
