"""
================================================================================
Maximo Automation Script: Warranty View Line Item Number List Filter
================================================================================

SCRIPT METADATA
---------------
Script Name:    warrantyline.itemnum.listfilter.py
Description:    Filters item lookup on Warranty Contract lines to exclude items
                in PENDING or OBSOLETE status. Ensures only active/valid items
                can be selected for warranty contracts.
                
Object/Attribute: WARRANTYVIEWLINE.ITEMNUM
Event:          RETRIEVE_LIST
Launch Point:   SCWARRANTYLINEITEMNUM_LIST

BUSINESS CONTEXT (PWC Analysis)
--------------------------------
Purpose:        Item status restriction for warranty contract line items
Business Rule:  Warranty contracts can only reference items that are:
                - NOT in PENDING status (not yet approved for use)
                - NOT in OBSOLETE status (phased out/discontinued)
Impact:         Contract integrity - prevents warranty coverage for unavailable items
                Inventory management - enforces item lifecycle controls
Compliance:     Master data governance - status-based access control

IMPLEMENTATION DETAILS
----------------------
- Filters ITEM lookup based on ITEMORGINFO status
- Uses synonymdomain to resolve PENDING and OBSOLETE status values
- Respects organization context (orgid from current record)
- Only shows items with valid status for the contract organization

FILTER LOGIC
------------
Include items WHERE:
  itemnum IN (
    SELECT itemnum FROM itemorginfo 
    WHERE orgid = current_record.orgid
    AND status NOT IN (
      SELECT value FROM synonymdomain 
      WHERE domainid='TMG_ITEMSTATUS' 
      AND maxvalue IN ('PENDING','OBSOLETE')
    )
  )

FIELD DEPENDENCIES
------------------
Input Field:   WARRANTYVIEWLINE.orgid (organization context)
Lookup:        ITEMORGINFO.status, SYNONYMDOMAIN.value
Filter Target: ITEM lookup list

ERROR HANDLING
--------------
- Safely handles missing organization ID
- Returns restricted list even if no valid items found

CONVERSION NOTES
----------------
Java Source:    TMG_FldWarrantyViewLineItemNum.java
Complexity:     Low - Standard list filter with subquery
Pattern:        RETRIEVE_LIST event with WHERE clause override
Dependencies:   ITEMORGINFO, SYNONYMDOMAIN, TMG_ITEMSTATUS domain
Original:       Amlaan Kumar (SC-6.15_Item_Status Extension)
                TR004466, TR006318

CHANGE HISTORY
--------------
Date        Developer   Version   Description
----------  ----------  --------  ---------------------------------------------
2025-01-15  SDK/PWC     1.0       Initial Python conversion from Java
                                  Source: TMG_FldWarrantyViewLineItemNum.java

================================================================================
"""

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.warrantyline.itemnum")

# Script configuration for Launch Point reference
scriptConfig = {
    "autoscript": "SCWARRANTYLINEITEMNUM",
    "description": "Filter warranty line item lookup to exclude PENDING/OBSOLETE items",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR"
}

# Launch Point Configuration
launchPointConfig = {
    "launchpoint": "SCWARRANTYLINEITEMNUM_LIST",
    "description": "Restrict warranty line items to active status only",
    "type": "ATTRIBUTE",
    "object": "WARRANTYVIEWLINE",
    "attribute": "ITEMNUM",
    "event": "RETRIEVE_LIST",
    "condition": None,
    "autokey": "SCWARRANTYLINEITEMNUM"
}

try:
    # Get the MboValue and the warranty line MBO
    mbo_value = mbo
    warrantyline_mbo = mbo_value.getMbo()
    
    logger.debug("=== Warranty Line Item Number List Filter ===")
    
    # Get organization ID for filter
    org_id = warrantyline_mbo.getString("orgid") if not warrantyline_mbo.isNull("orgid") else None
    
    logger.debug("Organization: {}".format(org_id))
    
    # Get the item list from base functionality
    item_set = mbo_value.getList()
    
    if item_set is not None:
        # Build WHERE clause to exclude PENDING and OBSOLETE items
        # Uses SYNONYMDOMAIN to get internal status values for PENDING and OBSOLETE
        where_clause = """
            itemnum in (
                select itemnum from itemorginfo 
                where orgid=:orgid 
                and status not in (
                    select value from synonymdomain 
                    where domainid='TMG_ITEMSTATUS' 
                    and maxvalue in ('PENDING','OBSOLETE')
                )
            )
        """
        
        # Apply the WHERE clause to filter the list
        sqf = SqlFormat(warrantyline_mbo, where_clause)
        item_set.setWhere(sqf.format())
        
        logger.debug("Applied item status filter to exclude PENDING/OBSOLETE items")
    else:
        logger.warn("Item list is None - cannot apply filter")
    
except Exception as e:
    logger.error("Error filtering warranty line item list: {}".format(str(e)))
    # Don't raise - return unfiltered list
