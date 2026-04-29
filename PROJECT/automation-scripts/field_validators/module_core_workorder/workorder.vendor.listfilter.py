################
# Script: Work Order Vendor Field List Filter
# Attribute Launch Point
#
# Launch Point: TMG_WOVENDOR_LISTFILTER
# Object: WORKORDER
# Attribute: VENDOR
#
# Author: SDK Conversion Tool
#
# Naming Convention: workorder.vendor.listfilter.py
#
# Conversion: Converted from TMG_FldWOVendor.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWOVendor.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WOACTIVITY.VENDOR; It is being used in MAXATTRIBUTE.WORKORDER.VENDOR
# Purpose: Customizes vendor list based on user group membership (C2_SCG_SUPPLIER, C2_SNC_SUPPLIER) and organization
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field list filter for WO Vendor
# 2013-10-10  SS                          EMR 262828-84353 Restrict vendor based on login user groups
# 2009-07-07  RAD                         1.0 Updated for TR007938
# 2009-07-07  RAD                         Created
################

# Note: getList() override is not directly supported in automation scripts
# This validation approach checks user group membership and applies filtering logic
# Alternative: Configure domain filtering in Application Designer

# Get the Work Order MBO
workorder = mbo

# Get user info and group names
userInfo = workorder.getUserInfo()
personId = userInfo.getPersonId()
groupNames = workorder.getThisMboSet().getProfile().getGroupNames()

# Initialize list criteria
tempCriteria = None

# Check if user is in supplier groups
if groupNames is not None and not groupNames.isEmpty():
    if groupNames.contains("C2_SCG_SUPPLIER") or groupNames.contains("C2_SNC_SUPPLIER"):
        # For supplier group members, filter to their assigned company
        # Build criteria to show companies where person is assigned
        tempCriteria = "   company is null or company in (select tmg_company from person where personid = '" + personId + "')"
    else:
        # For non-supplier users, show all companies with data
        tempCriteria = " company is not null "
else:
    # Default: show all companies with data
    tempCriteria = " company is not null "

# Add organization filter if work order exists (not zombie)
if not workorder.isZombie():
    tempCriteria = tempCriteria + " and orgid = :orgid"

# Log the criteria for debugging
from psdi.server import MXServer
logger = MXServer.getMXServer().lookup("LOGGING")
logger.debug("TMG_WOVENDOR_LISTFILTER: Applying vendor list criteria: " + tempCriteria)

# Note: Since getList() cannot be directly overridden in automation scripts,
# this logic documents the filtering requirements. Actual implementation requires:
# 1. Application Designer domain configuration with conditional criteria
# 2. Object Launch Point with Initialize event to set list criteria dynamically
# 3. Custom validation after selection to ensure compliance

# Alternative Implementation Approach:
# Create a custom relationship in the WORKORDER object definition that includes
# this WHERE clause logic, then reference that relationship in the VENDOR attribute domain

scriptConfig="""{
    "autoscript": "TMG.WOVENDOR.LISTFILTER",
    "description": "Filters vendor list based on user group membership and organization",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKORDER.VENDOR.LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Work Order Vendor List Filter",
            "objectName": "WORKORDER",
            "attributeName": "VENDOR",
            "retrieveList": true
        },
        {
            "launchPointName": "WOACTIVITY.VENDOR.LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Work Order Activity Vendor List Filter",
            "objectName": "WOACTIVITY",
            "attributeName": "VENDOR",
            "retrieveList": true
        }
    ]
}"""
