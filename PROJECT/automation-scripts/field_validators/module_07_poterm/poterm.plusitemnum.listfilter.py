################
# Script: PO Term Plus Item Number LIST Filter
# Object/Field: POTERM.PLUSITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: poterm.plusitemnum.listfilter.py
#
# Conversion: Converted from TMG_PlusFldPOTermPlusItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldPOTermPlusItemNum.java
# PWC Analysis: Not documented (low priority)
#
# Purpose: Filters item lookup for PO terms to show only valid assignable items
#
# Business Logic:
# - Shows items from PO lines that are NOT receipt-complete
# - Excludes items already assigned to this term in other POTERM records
# - Builds dynamic SQL to include only valid item/itemset combinations
#
# Algorithm:
# 1. Collect already-assigned items: Loop through POTERM records, store item+termid combinations
# 2. Collect available items: Loop through POLINE records, find non-receipt-complete lines
# 3. Filter available items: Exclude items already assigned to this termid
# 4. Build where clause: Create OR'd list of (itemnum='X' AND itemsetid='Y') conditions
# 5. If no items available: Return "1=2" (false condition) to show empty list
#
# PWC Recommendation:
# - Not documented in PWC sheet
# - Low priority conversion
# - Complex dynamic filtering logic
#
# Launch Points: 1
# - SCPOTERMPLUSITEMNUM_LIST (POTERM.PLUSITEMNUM, RETRIEVE_LIST)
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion
# Unknown     Unknown                     Original Java implementation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.poterm.plusitemnum.listfilter")

# Get the current MboValue object
mbo_value = mbo

try:
    # Get the current POTERM mbo and its parent PO
    term_mbo = mbo_value.getMbo()
    term_set = term_mbo.getThisMboSet()
    
    # Get POLINE set from owner
    po_mbo = term_mbo.getOwner()
    if po_mbo is not None and po_mbo.isBasedOn("POLINE"):
        poline_set = po_mbo.getThisMboSet()
    else:
        poline_set = po_mbo.getMboSet("POLINE")
    
    # Get current termid
    termid = ""
    if not term_mbo.isNull("termid"):
        termid = term_mbo.getString("termid")
    
    # Step 1: Collect items already assigned to this term
    # Format: "ITEMNUM" + "TERMID" concatenated as string
    assigned_items = []
    for i in range(term_set.count()):
        term_record = term_set.getMbo(i)
        item_num = term_record.getString("plusitemnum")
        term_id = term_record.getString("termid")
        
        if item_num != "" and not term_record.toBeDeleted():
            assigned_items.append(item_num + term_id)
    
    # Step 2: Collect available items from non-receipt-complete PO lines
    # Format: List of [itemnum, itemsetid] arrays
    available_items = []
    for j in range(poline_set.count()):
        poline_mbo = poline_set.getMbo(j)
        
        # Check if line is PlusPOLine and not receipt complete
        # Note: In Python Jython, type checking is more flexible
        try:
            if hasattr(poline_mbo, 'isReceiptComplete'):
                if not poline_mbo.isReceiptComplete():
                    item_num = poline_mbo.getString("itemnum")
                    item_setid = poline_mbo.getString("itemsetid")
                    available_items.append([item_num, item_setid])
        except:
            # If not PlusPOLine or method doesn't exist, skip
            pass
    
    # Step 3: Build where clause from available items (excluding already assigned)
    where_parts = []
    for item_info in available_items:
        item_num = item_info[0]
        item_setid = item_info[1]
        
        # Skip if this item is already assigned to this term
        if (item_num + termid) in assigned_items:
            continue
        
        # Add to where clause
        where_parts.append("( itemnum = '" + item_num + "' AND itemsetid = '" + item_setid + "' )")
    
    # Step 4: Combine where clause
    if len(where_parts) > 0:
        where_clause = "( " + " OR ".join(where_parts) + " )"
    else:
        # No items available - return false condition
        where_clause = "1=2"
    
    # Set list criteria if not already set
    if mbo_value.getListCriteria() is None:
        mbo_value.setListCriteria(where_clause)
    
    # Return filtered list
    list_set = mbo_value.getMboSet(where_clause)
    
except Exception as e:
    logger.error("Error in POTERM.PLUSITEMNUM list filter: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "poterm.plusitemnum.listfilter",
    "description": "PO Term Plus Item Number LIST Filter - Shows only non-receipt-complete items not already assigned",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOTERMPLUSITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters item list to exclude receipt-complete and already-assigned items",
            "objectName": "POTERM",
            "attributeName": "PLUSITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
