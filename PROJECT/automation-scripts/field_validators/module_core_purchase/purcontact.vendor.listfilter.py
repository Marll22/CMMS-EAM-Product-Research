################
# Script: Purchase Contact Vendor List Filter
# Object/Field: Multiple Purchase Objects.CONTACT
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: purcontact.vendor.listfilter.py
#
# Conversion: Converted from TMG_FldPurContact.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurContact.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Filters contact list based on vendor company and organization ID for purchasing.
#
# PWC Business Context:
#   - Business Area: Purchasing - Contact Management
#   - Module: Common Purchasing Contact Selection
#   - Purpose: Provides filtered contact lookup for purchase orders and requisitions
#   - Filters contacts by vendor's company and organization ID (ORGID)
#   - If company not specified, filters by ORGID only
#   - Ensures only relevant vendor contacts appear in purchasing lookups
#
# Business Logic:
# - RETRIEVE_LIST event: Filters contact list based on vendor and org criteria
# - Gets vendor's company from parent purchasing MBO
# - If company specified: filters by both company and orgid
# - If company not specified: filters by orgid only
# - Returns filtered MboSetRemote with matching contact records
# - Enhances data quality by showing only relevant vendor contacts
#
# PWC Recommendation:
# - Complexity: Medium (37 lines Java source)
# - Convert to AutoScript: Partially
# - Status: Good
# - No external libraries required
#
# Launch Points: Multiple (PO, PR contact fields)
# - TMG_PURCONTACT_LIST (Multiple objects.CONTACT, RETRIEVE_LIST event)
#
# Dependencies:
# - Parent purchasing MBO (PO/PR) for vendor company lookup
# - ORGID from purchasing context
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################################################################################

from psdi.mbo import MboConstants

# Main script execution
try:
    # Get the parent purchasing MBO (PO or PR)
    parent_mbo = mbo.getOwner()
    
    # Get vendor company from parent
    vendor_company = None
    if parent_mbo:
        vendor_company = parent_mbo.getString("VENDOR")
    
    # Get organization ID from parent
    orgid = None
    if parent_mbo:
        orgid = parent_mbo.getString("ORGID")
    
    # Build filter criteria based on available data
    where_clause = ""
    
    if vendor_company and vendor_company.strip() != "":
        # Filter by both company and orgid
        where_clause = f"company='{vendor_company}' and orgid='{orgid}'"
    elif orgid and orgid.strip() != "":
        # Filter by orgid only if company not specified
        where_clause = f"orgid='{orgid}'"
    
    # Apply filter to contact list
    if where_clause:
        list_name = mbo.getListName()
        contact_set = mbo.getMboSet(list_name)
        if contact_set:
            contact_set.setWhere(where_clause)
    
except Exception as e:
    # Log error but allow default behavior
    service.log_error(f"Error filtering purchase contact list: {str(e)}")

# Script configuration
scriptConfig = {
    "autoscript": "purcontact.vendor.listfilter",
    "description": "Filters contact list by vendor company and organization for purchasing",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PURCONTACT_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "GENERIC",
            "attributeName": "CONTACT",
            "event": "RETRIEVE_LIST",
            "condition": "",
            "description": "Filters contact list by vendor company and orgid for purchase orders and requisitions"
        }
    ]
}
