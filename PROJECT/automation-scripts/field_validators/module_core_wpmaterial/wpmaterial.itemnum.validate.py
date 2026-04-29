################
# Script: Work Order WPMaterial Item Number Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPMATITEMNUM_VALIDATE
# Object: WPMATERIAL
# Attribute: ITEMNUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: wpmaterial.itemnum.validate.py
#
# Conversion: Converted from TMG_FldWpMatItemNum.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWpMatItemNum.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPMATERIAL.ITEMNUM
# Purpose: Validates material items are not in PENDING or OBSOLETE status
#
# History:
# 20080805  SV   Created - Original Java version
# 20080729  AK   SC-6.15_Item_Status Extension
# 20090604  AK   TR006318 update in restrictItems() method
# 20190416  MF   ALM 5787 - No Tax Classes on PM WO WPMaterial
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WP Material Item Number
################

from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

# Script: TMG_FldWpMatItemNum - validate() method
# Purpose: Validate that selected item is not in PENDING or OBSOLETE status

# Get the current WPMaterial MBO
wpmaterial = mbo

# Only validate if ITEMNUM has a value
if not wpmaterial.isNull("ITEMNUM"):
    itemNum = wpmaterial.getString("ITEMNUM")
    orgId = wpmaterial.getString("ORGID")
    
    # Check if item exists in valid status for this organization
    # Create SQL format to check item status
    sqlFormat = SqlFormat(wpmaterial, 
        "itemnum = :1 and orgid = :2 and status not in " +
        "(select value from synonymdomain where domainid='TMG_ITEMSTATUS' " +
        "and maxvalue in ('PENDING','OBSOLETE'))")
    
    sqlFormat.setObject(1, "ITEMORGINFO", "ITEMNUM", itemNum)
    sqlFormat.setObject(2, "ITEMORGINFO", "ORGID", orgId)
    
    # Get item organization info set to validate status
    itemOrgSet = wpmaterial.getMboSet("$ITEMORGINFO", "ITEMORGINFO", sqlFormat.format())
    
    # If no records found, item is in invalid status
    if itemOrgSet.isEmpty():
        # Item is in PENDING or OBSOLETE status - show error
        params = [itemNum, "PENDING or OBSOLETE"]
        raise MXApplicationException("item", "itemInvalidStatus", params)
    
    # Close the temporary set
    itemOrgSet.close()

scriptConfig="""{
    "autoscript": "TMG.WPMATITEMNUM.VALIDATE",
    "description": "Validates work plan material item is not in PENDING or OBSOLETE status",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPMATITEMNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Material Item Number Validator",
            "objectName": "WPMATERIAL",
            "attributeName": "ITEMNUM",
            "validate": true
        }
    ]
}"""
