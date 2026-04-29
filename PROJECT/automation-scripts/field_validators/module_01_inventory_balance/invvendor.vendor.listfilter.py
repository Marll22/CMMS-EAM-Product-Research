################
# Script: Inventory Vendor Vendor LIST Filter
# Object/Field: INVVENDOR.VENDOR
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: invvendor.vendor.listfilter.py
#
# Conversion: Converted from TMG_FldInvVendorVendor.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\item\TMG_FldInvVendorVendor.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter vendor list to show only suppliers with active status for current organization
#
# Business Logic:
# - Restricts vendor lookup to type='SUPPLIER' with tmg_status='ACTIVE'
# - Filters by current organization (orgid)
# - If organization not set, uses profile's default organization
# - Ensures only valid supplier vendors appear in lookups
# - Updates parent MATRECTRANS with default org if not set
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Vendor master filtering
#
# Launch Points: 1
# - SCINVVENDORVENDOR_LIST (INVVENDOR.VENDOR, RETRIEVE_LIST event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20090127    Umesh                       Original Java implementation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.invvendor.vendor.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get organization ID from parent INVVENDOR record
    org_id = mbo_obj.getString("orgid")
    
    # If orgid is empty, use profile default organization
    if not org_id or org_id == "":
        org_id = mbo_obj.getProfile().getInsertOrg()
        mbo_obj.setValue("orgid", org_id, 11)
    
    # Set list criteria to filter by organization
    if org_id:
        mbo_value.setListCriteria("orgid = :orgid")
    
    # Get the vendor list
    vendor_list = mbo_value.getList()
    
    # Apply additional filter for SUPPLIER type with ACTIVE status
    if vendor_list and vendor_list.count() > 0:
        vendor_list.setWhere("TYPE = 'SUPPLIER' and tmg_status = 'ACTIVE'")
        vendor_list.cleanup()
    
    logger.warning("Inventory vendor list filtered for suppliers: " + org_id)
    
except Exception as e:
    logger.error("Error filtering inventory vendor list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invvendor.vendor.listfilter",
    "description": "Inventory Vendor LIST Filter - Filter to SUPPLIER type with ACTIVE status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVVENDORVENDOR_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter vendor list to show only active suppliers for current organization",
            "objectName": "INVVENDOR",
            "attributeName": "VENDOR",
            "event": "RETRIEVE_LIST"
        }
    ]
}
