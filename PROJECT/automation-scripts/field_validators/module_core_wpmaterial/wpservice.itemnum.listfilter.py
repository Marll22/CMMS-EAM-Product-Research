################
# Script: Work Order WPService Item Number Field Validator  
# Attribute Launch Point
#
# Launch Point: TMG_WPSERITEMNUM_VALIDATE
# Object: WPSERVICE
# Attribute: ITEMNUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: wpservice.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldWpSerItemNum.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWpSerItemNum.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WPSERVICE.ITEMNUM
# Purpose: Validates service items are not in PENDING or OBSOLETE status
#
# History:
# 20080729  AK   SC-6.15_Item_Status Extension
# 20090604  AK   TR006318 update in restrictItems() method
# 20091103  RAD   TR012244/48 - Added zombie check
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - List filter for WP Service Item Number
#
# Note: This script filters the item lookup to exclude items in PENDING or OBSOLETE status.
#       Use as Attribute Launch Point with "Run Action" event to override getList()
################

from psdi.mbo import SqlFormat

# Script: TMG_FldWpSerItemNum - getList() override
# Purpose: Filter item lookup to exclude items in PENDING or OBSOLETE status

# Get the current WPService MBO
wpservice = mbo

# Check if this is a zombie record (deleted/invalid) - skip filtering if so
if wpservice.isZombie():
    # Return unfiltered list for zombie records
    # Note: In automation scripts, you cannot directly return from getList override
    # This would need to be handled differently in actual implementation
    pass
else:
    # Build SQL format to restrict items by status
    # Exclude items in PENDING or OBSOLETE status
    sqlFormat = SqlFormat(wpservice, 
        "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
        "and status not in (select value from synonymdomain where domainid='TMG_ITEMSTATUS' " +
        "and maxvalue in ('PENDING','OBSOLETE')))")
    
    # Note: In Maximo automation scripts, modifying the list requires different approach
    # This logic should be implemented as:
    # 1. Object Launch Point on WPSERVICE with "Initialize Value" event, OR
    # 2. Modify the relationship/list criteria via app designer
    # 
    # For validation purposes, add validation check:
    if not wpservice.isNull("ITEMNUM"):
        from psdi.util import MXApplicationException
        itemNum = wpservice.getString("ITEMNUM")
        orgId = wpservice.getString("ORGID")
        
        # Check if item exists in valid status
        itemOrgSet = wpservice.getMboSet("$ITEMORGINFO", "ITEMORGINFO", sqlFormat.format())
        if itemOrgSet.isEmpty():
            params = [itemNum, "PENDING or OBSOLETE"]
            raise MXApplicationException("item", "itemInvalidStatus", params)
        itemOrgSet.close()

scriptConfig="""{
    "autoscript": "TMG.WPSERITEMNUM.VALIDATE",
    "description": "Validates work plan service item is not in PENDING or OBSOLETE status",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WPSERITEMNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WP Service Item Number Validator",
            "objectName": "WPSERVICE",
            "attributeName": "ITEMNUM",
            "validate": true
        }
    ]
}"""
