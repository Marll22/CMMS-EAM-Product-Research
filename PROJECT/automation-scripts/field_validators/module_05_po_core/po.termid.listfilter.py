################################################################################
# Script: po.termid.listfilter.py
# Author: Krishna Chinnaswamy
# Date: 2010-10-07
# Clarify Case: 4568587-1
#
# Description:
# Field validation script for PO term filtering that prevents disabled terms
# from appearing in lookups. Handles both general PO terms (PLUSPOTERM) and
# technical terms (PLUS_PO_TECHTERM) with custom filtering logic.
#
# Business Logic:
# - PLUSPOTERM relationship: Shows only non-TECHNICAL/non-QUALITY terms with APPR status
# - PLUS_PO_TECHTERM relationship: Shows TECHNICAL terms with APPR status
# - Technical terms: Excludes terms already assigned to the same item (prevents duplicates)
# - Sets lookup key mapping for termid, plustype, plusrev fields
#
# TR/PPM References:
# - Clarify Case: 4568587-1 (Prevent disabled terms in PO)
#
# Dependencies:
# - PlusFldTermId (parent class logic)
# - TERM table (term definitions with type/status)
# - PLUSPOTERM relationship (general PO terms)
# - PLUS_PO_TECHTERM relationship (technical terms for items)
#
# Launch Point: SCPOTERM_LISTFILTER
# Object: PO
# Event: LISTFILTER
################################################################################

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# retrieveList - Filter term lookup list
################################################################################
def retrieveList():
    """
    Filters the term lookup list based on relationship type:
    1. PLUSPOTERM: Shows general PO terms (non-TECHNICAL, non-QUALITY, APPR status)
    2. PLUS_PO_TECHTERM: Shows technical terms (TECHNICAL type, APPR status, 
       excludes terms already assigned to the same item)
    
    Returns:
        MboSetRemote: Filtered term list
    """
    # Get the term list from parent class logic
    term_set = get_parent_list()
    
    # Get the owner set to determine relationship type
    owner_set = mbo_value.getMbo().getThisMboSet()
    relation_name = owner_set.getRelationName()
    
    where_clause = None
    
    # General PO terms - exclude TECHNICAL and QUALITY types
    if relation_name == "PLUSPOTERM":
        where_clause = "(plustype IS NULL OR plustype NOT IN ('TECHNICAL','QUALITY') and plusstatus = 'APPR') "
    
    # Technical terms for PO items
    elif relation_name == "PLUS_PO_TECHTERM":
        where_clause = get_technical_terms_filter()
    
    # Apply the where clause if one was built
    if where_clause:
        term_set.setUserWhere(where_clause)
    
    return term_set


################################################################################
# Helper Functions
################################################################################
def get_parent_list():
    """
    Gets the term list from parent class behavior.
    This represents the unfiltered term list.
    
    Returns:
        MboSetRemote: Unfiltered term list
    """
    # In Python automation scripts, we don't have direct access to parent class
    # We need to get the term list directly
    poline_mbo = mbo_value.getMbo()
    
    # Get term set - the parent uses standard lookup
    term_set = poline_mbo.getMboSet("TERM", "TERM", "")
    return term_set


def get_technical_terms_filter():
    """
    Builds where clause for technical terms that:
    1. Shows TECHNICAL type with APPR status
    2. Excludes terms already assigned to the same item (prevents duplicates)
    
    Returns:
        str: SQL where clause for technical terms
    """
    where_clause = "(plustype = 'TECHNICAL' and plusstatus='APPR') "
    terms_in_po = []
    
    # Get the current item number
    poline_mbo = mbo_value.getMbo()
    items_set = poline_mbo.getThisMboSet()
    
    curr_item_id = None
    if not poline_mbo.isNull("plusitemnum"):
        curr_item_id = poline_mbo.getString("plusitemnum")
    
    # Collect all term IDs already assigned to this item
    for i in range(items_set.count()):
        loop_item = items_set.getMbo(i)
        
        # Skip deleted records
        if loop_item.toBeDeleted():
            continue
        
        loop_po_item = loop_item.getString("plusitemnum")
        loop_po_term_id = loop_item.getString("termid")
        
        # Check if this is the same item and has a term
        if curr_item_id and curr_item_id == loop_po_item and loop_po_term_id:
            terms_in_po.append("'" + loop_po_term_id + "'")
    
    # Exclude terms already in use for this item
    if terms_in_po:
        where_clause += " and termid not IN(" + ",".join(terms_in_po) + ")"
    
    return where_clause


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.PO.TERMID.LISTFILTER",
    "description": "PO term filtering - prevents disabled terms and duplicate technical terms",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2010-10-07",
    "references": ["Clarify Case 4568587-1"],
    "launchpoints": [
        {
            "name": "SCPOTERM_LISTFILTER",
            "object": "PO",
            "attribute": "TERMID",
            "event": "LISTFILTER",
            "description": "Filter term list to exclude disabled and duplicate terms"
        }
    ]
}
