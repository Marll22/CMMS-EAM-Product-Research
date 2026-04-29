################
# Script: Work Order WO Number Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WOWONUM_VALIDATE
# Object: WORKORDER
# Attribute: WONUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: workorder.wonum.validate.py
#
# Conversion: Converted from TMG_FldWOWONum.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWOWONum.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WORKORDER.WONUM
# Purpose: Sets GL account editability based on TMG_CAPITAL and TMG_EDITGL flags
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WO Number
# 2010-06-01  CMM                         1.8 TR018567 - Added .close() calls and cosmetic improvements
# 2010-03-26  Koteles                     1.7 TR016866 - Removed updateGLaccount method
# 2009-03-26  JA                          1.1 Updated for CustFS-002-01 Amendment
# 2008-10-21  MNA                         1.0 Defect 001755,001756,001757 fix applied
# 2008-07-29  SRI                         Created
################

from psdi.mbo import MboConstants

# Script: TMG_FldWOWONum - action() method
# Purpose: Set GLACCOUNT field editability based on TMG_CAPITAL and TMG_EDITGL flags
#         Controls GL account editing during work order creation

# Get the Work Order MBO
workorder = mbo

# Check capital and edit GL flags
scCapital = workorder.getInt("TMG_CAPITAL")
scEditGL = workorder.getInt("TMG_EDITGL")

# Added for defect #1756: Skip processing for new child work orders
if scCapital == 0 and scEditGL == 0:
    # Check if this is a new record with a parent
    if workorder.isNew():
        parentSet = workorder.getMboSet("PARENT")
        try:
            if not parentSet.isEmpty():
                # This is a child work order - skip GL account processing
                return
        finally:
            parentSet.close()

# Set GL account field read-only status based on flags
# If TMG_CAPITAL = 1 OR TMG_EDITGL = 1, allow editing
# Otherwise, set to read-only
if scCapital == 1 or scEditGL == 1:
    # Allow GL account editing
    workorder.setFieldFlag("GLACCOUNT", MboConstants.READONLY, False)
else:
    # Lock GL account from editing
    workorder.setFieldFlag("GLACCOUNT", MboConstants.READONLY, True)

# Note: TR016866 removed the updateGLaccount() method that modified GL component
# based on tmg_outagereqd flag for ORG1 organization

scriptConfig="""{
    "autoscript": "TMG.WOWONUM.VALIDATE",
    "description": "Sets GL account editability based on capital and edit GL flags when work order number is set",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WOWONUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Work Order Number Validator",
            "objectName": "WORKORDER",
            "attributeName": "WONUM",
            "runAction": true
        }
    ]
}"""
