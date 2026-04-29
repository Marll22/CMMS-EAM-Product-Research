################
# Script: PO Term ID LIST Filter
# Object/Field: POTERM.TERMID
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: poterm.termid.listfilter.py
#
# Conversion: Converted from TMG_PlusFldTermId.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldTermId.java
# PWC Analysis: Not documented (2 launch points total)
#
# Purpose: Filters term lookups based on relationship and prevents disabled terms
#
# Business Logic:
# - PLUSPOTERM relationship (general terms):
#   * Excludes TECHNICAL and QUALITY terms
#   * Shows only APPR (approved) status terms
#   * Allows NULL plustype (standard terms)
#
# - PLUS_PO_TECHTERM relationship (technical terms):
#   * Shows only TECHNICAL type with APPR status
#   * Excludes terms already assigned to same item in this PO
#   * Builds exclusion list from existing POTERM records for current item
#
# PWC Recommendation:
# - Not documented in PWC sheet
# - Business case: Clarify #4568587-1
# - Prevents disabled terms from appearing in lookups
#
# Launch Points: 2
# - SCPOTERM_TERMID_LIST (POTERM.TERMID on PLUSPOTERM relationship, RETRIEVE_LIST)
# - SCPOTECHTERM_TERMID_LIST (POTERM.TERMID on PLUS_PO_TECHTERM relationship, RETRIEVE_LIST)
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion
# 2010-10-07  Krishna Chinnaswamy         Original Java implementation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.poterm.termid.listfilter")

# Get the current MboValue object
mbo_value = mbo

def get_where_clause_allowed_tech_terms():
    """
    Build where clause for technical terms excluding already-assigned terms.
    
    Returns:
        SQL where clause string
    """
    where_clause = "(plustype = 'TECHNICAL' and plusstatus='APPR') "
    terms_in_po = []
    
    term_mbo = mbo_value.getMbo()
    items_set = term_mbo.getThisMboSet()
    
    # Get current item number if populated
    curr_item_id = None
    if not term_mbo.isNull("plusitemnum"):
        curr_item_id = term_mbo.getString("plusitemnum")
    
    # Loop through all terms in this PO
    for i in range(items_set.count()):
        term_record = items_set.getMbo(i)
        if not term_record.toBeDeleted():
            loop_item = term_record.getString("plusitemnum")
            loop_termid = term_record.getString("termid")
            
            # Collect terms already assigned to this item
            if curr_item_id is not None and curr_item_id == loop_item and loop_termid != "":
                terms_in_po.append("'" + loop_termid + "'")
    
    # Exclude already-assigned terms
    if len(terms_in_po) > 0:
        where_clause = where_clause + " and termid not IN(" + ",".join(terms_in_po) + ")"
    
    return where_clause


try:
    # Get the list MboSet
    list_set = mbo_value.getList()
    owner_set = mbo_value.getMbo().getThisMboSet()
    relationship_name = owner_set.getRelationName()
    
    where_clause = None
    
    # Filter based on relationship
    if relationship_name == "PLUSPOTERM":
        # General PO terms - exclude TECHNICAL and QUALITY
        where_clause = "(plustype IS NULL OR plustype NOT IN ('TECHNICAL','QUALITY') and plusstatus = 'APPR') "
    
    elif relationship_name == "PLUS_PO_TECHTERM":
        # Technical terms - show only approved TECHNICAL terms not already assigned
        where_clause = get_where_clause_allowed_tech_terms()
    
    # Apply filter
    if where_clause is not None:
        list_set.setUserWhere(where_clause)
    
except Exception as e:
    logger.error("Error in POTERM.TERMID list filter: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "poterm.termid.listfilter",
    "description": "PO Term ID LIST Filter - Filters terms by type and prevents duplicates",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOTERM_TERMID_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters general PO terms (excludes TECHNICAL/QUALITY)",
            "objectName": "POTERM",
            "attributeName": "TERMID",
            "event": "RETRIEVE_LIST",
            "condition": "relationship=PLUSPOTERM"
        },
        {
            "launchPointName": "SCPOTECHTERM_TERMID_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters technical terms (excludes already-assigned to same item)",
            "objectName": "POTERM",
            "attributeName": "TERMID",
            "event": "RETRIEVE_LIST",
            "condition": "relationship=PLUS_PO_TECHTERM"
        }
    ]
}
