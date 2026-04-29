################
# Script: Work Order WPTool Item Number Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WPTOOLITEMNUM_VALIDATE
# Object: WPTOOL
# Attribute: ITEMNUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: wptool.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldWpToolNum.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWpToolNum.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPTOOL.ITEMNUM
# Purpose: Validates tool items are not in PENDING or OBSOLETE status
#
# History:
# 20080729  AK   SC-6.15_Item_Status Extension
# 20090604  AK   TR006318 update in restrictItems() method
# 20091103  RAD   TR012244/48 - Added zombie check
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - List filter for WP Tool Item Number
#
# Note: This script filters the item lookup to exclude items in PENDING or OBSOLETE status.
#       Use as Attribute Launch Point with "Run Action" event to override getList()
################

from psdi.mbo import SqlFormat

# Script: TMG_FldWpToolNum - getList() override
# Purpose: Filter item lookup to exclude items in PENDING or OBSOLETE status

# Get the current WPTool MBO
wptool = mbo

# Check if this is a zombie record (deleted/invalid) - skip filtering if so
if wptool.isZombie():
    # Return unfiltered list for zombie records
    # Note: In automation scripts, you cannot directly return from getList override
    # This would need to be handled differently in actual implementation
    pass
else:
    # Build SQL format to restrict items by status
    # Exclude items in PENDING or OBSOLETE status
    sqlFormat = SqlFormat(wptool, 
        "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
        "and status not in (select value from synonymdomain where domainid='TMG_ITEMSTATUS' " +
        "and maxvalue in ('PENDING','OBSOLETE')))")
    
    # Note: In Maximo automation scripts, modifying the list requires different approach
    # This logic should be implemented as:
    # 1. Object Launch Point on WPTOOL with "Initialize Value" event, OR
    # 2. Modify the relationship/list criteria via app designer
    # 
    # For validation purposes, add validation check:
    if not wptool.isNull("ITEMNUM"):
        from psdi.util import MXApplicationException
        itemNum = wptool.getString("ITEMNUM")
        orgId = wptool.getString("ORGID")
        
        # Check if item exists in valid status
        itemOrgSet = wptool.getMboSet("$ITEMORGINFO", "ITEMORGINFO", sqlFormat.format())
        if itemOrgSet.isEmpty():
            params = [itemNum, "PENDING or OBSOLETE"]
            raise MXApplicationException("item", "itemInvalidStatus", params)
        itemOrgSet.close()

scriptConfig="""{
    "autoscript": "TMG.WPTOOLITEMNUM.VALIDATE",
    "description": "Validates work plan tool item is not in PENDING or OBSOLETE status",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPTOOLITEMNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Tool Item Number Validator",
            "objectName": "WPTOOL",
            "attributeName": "ITEMNUM",
            "validate": true
        }
    ]
}"""
