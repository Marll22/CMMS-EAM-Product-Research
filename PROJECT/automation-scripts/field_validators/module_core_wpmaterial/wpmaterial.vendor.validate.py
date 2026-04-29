################
# Script: Work Order WPMaterial Vendor Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPMATVENDOR_VALIDATE
# Object: WPMATERIAL
# Attribute: VENDOR
#
# Author: SDK Conversion Tool
#
# Naming Convention: wpmaterial.vendor.validate.py
#
# Conversion: Converted from TMG_FldWpMatVendor.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWpMatVendor.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPMATERIAL.VENDOR
# Purpose: Validates vendor is of type SUPPLIER
#
# History:
# 20090612  UB    Created - Validation of vendor Type = Supplier
# 20100601  CMM   TR018567 - Code cleanup
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WP Material Vendor
################

from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

# Script: TMG_FldWpMatVendor - validate() method
# Purpose: Validate that selected vendor is of type SUPPLIER

# Get the current WPMaterial MBO
wpmaterial = mbo

# Only validate if VENDOR has a value
if not wpmaterial.isNull("VENDOR"):
    vendor = wpmaterial.getString("VENDOR")
    orgId = wpmaterial.getString("ORGID")
    
    # Build SQL to check if vendor is of type SUPPLIER
    whereClause = "ORGID = :1 AND COMPANY = :2"
    sqlFormat = SqlFormat(wpmaterial, whereClause)
    sqlFormat.setObject(1, "COMPANIES", "ORGID", orgId)
    sqlFormat.setObject(2, "COMPANIES", "COMPANY", vendor)
    
    # Get the company record to check type
    companySet = wpmaterial.getMboSet("$COMPANIES", "COMPANIES", sqlFormat.format())
    
    if companySet and not companySet.isEmpty():
        company = companySet.getMbo(0)
        companyType = company.getString("TYPE")
        
        # Validate that company type is SUPPLIER
        if companyType.upper() != "SUPPLIER":
            # Vendor is not of type SUPPLIER - show error
            raise MXApplicationException("company", "InvalidCompany")
        
        companySet.close()

scriptConfig="""{
    "autoscript": "TMG.WPMATVENDOR.VALIDATE",
    "description": "Validates work plan material vendor is of type SUPPLIER",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPMATVENDOR_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Material Vendor Validator",
            "objectName": "WPMATERIAL",
            "attributeName": "VENDOR",
            "validate": true
        }
    ]
}"""
