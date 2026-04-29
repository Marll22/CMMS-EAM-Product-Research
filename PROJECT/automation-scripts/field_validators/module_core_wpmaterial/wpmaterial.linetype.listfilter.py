################
# Script: Work Order WPMaterial Line Type Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPMATLINETYPE_VALIDATE
# Object: WPMATERIAL
# Attribute: LINETYPE
#
# Author: SDK Conversion Tool
#
# Naming Convention: wpmaterial.linetype.listfilter.py
#
# Conversion: Converted from TMG_FldWpMatLineType.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWpMatLineType.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPMATERIAL.LINETYPE
# Purpose: Filters line types - excludes MATERIAL for ORG1 organization
#
# History:
# 20080829  AK    Created
# 20090507  UB    TR005403
# 20091006  RAD   TR011185
# 20150829  Mark  ALM 3269 - Permits
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - List filter for WP Material Line Type
#
# Note: This script filters the line type lookup to exclude MATERIAL for ORG1 organization.
#       Tax class attributes removed for EF project.
################

from psdi.mbo import SqlFormat

# Script: TMG_FldWpMatLineType - getList() override
# Purpose: Remove MATERIAL line type from lookup for ORG1 organization

# Get the current WPMaterial MBO
wpmaterial = mbo

# Get the organization ID
orgId = wpmaterial.getString("ORGID")

# Check if organization is ORG1
if orgId and orgId.upper() == "ORG1":
    # For ORG1 organization, exclude MATERIAL line type
    # Note: In automation scripts, you cannot directly modify getList()
    # This should be implemented as:
    # 1. Configure domain/synonym to filter by organization, OR
    # 2. Use Object Launch Point to set list criteria
    #
    # Alternative implementation:
    # Add validation logic to prevent MATERIAL selection for ORG1:
    pass

# Note on EF Project: Tax class attributes were removed from action() method
# in the original Java code. No specific action logic needed in automation script.

# Implementation Note:
# Since automation scripts cannot directly override getList(), this logic should be:
# 1. Implemented via Application Designer by configuring the LINETYPE domain
# 2. OR use Object Launch Point with "Initialize Value" event to set list where clause
# 3. OR add validation in Validate event to reject MATERIAL for ORG1
#
# Recommended approach: Validate event implementation
if not wpmaterial.isNull("LINETYPE"):
    lineType = wpmaterial.getString("LINETYPE")
    if orgId and orgId.upper() == "ORG1" and lineType.upper() == "MATERIAL":
        service.error("Line Type", "MATERIAL line type is not allowed for ORG1 organization")

scriptConfig="""{
    "autoscript": "TMG.WPMATLINETYPE.VALIDATE",
    "description": "Validates work plan material line type - excludes MATERIAL for ORG1 organization",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPMATLINETYPE_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Material Line Type Validator",
            "objectName": "WPMATERIAL",
            "attributeName": "LINETYPE",
            "validate": true
        }
    ]
}"""
