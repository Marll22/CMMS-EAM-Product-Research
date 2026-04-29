################
# Script: Inventory Vendor RETRIEVE_LIST Validator
# Object/Field: INVENTORY.VENDOR
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: inventory.vendor.listfilter.py
#
# Conversion: Converted from TMG_FldInventoryVendor.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldInventoryVendor.java
# PWC Analysis: Convert to AutoScript: Yes
#
# Purpose: Filters vendor list to show only active suppliers
#
# Business Logic:
# - Restricts vendor lookups to SUPPLIER type records only
# - Filters out inactive vendors (tmg_status != 'ACTIVE')
# - Applied during material receipt and material use transactions
# - Prevents selection of inactive or non-supplier vendor types
# - Ensures data integrity for inventory transactions
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Inventory data validation
#
# Launch Points: 1
# - SCINVENTORYVENDOR_LIST (INVENTORY.VENDOR, RETRIEVE_LIST event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2008-05-08  SB                          Original Java implementation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.inventory.vendor.listfilter")

# Get the current MboValue object
mbo_value = mbo

# Filter vendor list
try:
    # Get the VENDOR field
    vendor_field = mbo_value.getField('VENDOR')
    
    if vendor_field.hasList():
        vendor_set = vendor_field.getList()
        
        # Filter to SUPPLIER type vendors with ACTIVE status only
        where_clause = "type='SUPPLIER' and tmg_status='ACTIVE'"
        vendor_set.setWhere(where_clause)
        
except AttributeError:
    # VENDOR field may not exist in this context - silently fail
    pass
except Exception as e:
    logger.warning("Error filtering INVENTORY.VENDOR list: " + str(e))


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "inventory.vendor.listfilter",
    "description": "Inventory Vendor RETRIEVE_LIST - Filters vendors to SUPPLIER type with ACTIVE status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVENTORYVENDOR_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters vendor list to SUPPLIER type with ACTIVE status",
            "objectName": "INVENTORY",
            "attributeName": "VENDOR",
            "event": "RETRIEVE_LIST"
        }
    ]
}
