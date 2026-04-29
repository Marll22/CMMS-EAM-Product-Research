################
# Script: FEG Criticality Field Action Handler
# Object/Field: TMG_FEGS.TMG_CRITICALITY
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_fegs.tmg_criticality.action.py
#
# Conversion: Converted from TMG_FldFegCriticality.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\asset\TMG_FldFegCriticality.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Updates the criticality of Field Engineering Groups (FEGs) when criticality changes on locations
#
# Business Logic:
# - Extends MboValueAdapter for TMG_CRITICALITY field in TMG_FEGS
# - ACTION: Updates parent FEG criticality based on child FEGs and locations
#   * Gets current criticality value
#   * Gets parent FEG from TMG_FEGPARENT relationship
#   * If current criticality is CRIT-1 (top rank):
#     - Sets parent criticality to CRIT-1 immediately
#   * Otherwise:
#     - Collects all child FEG criticalities from TMG_CHILDFEGS
#     - Collects all location criticalities from TMG_FEGLOCSTOFEG where status is ACTIVE/NOT READY/DWIP
#     - Uses findCriticality() to determine best (highest priority) criticality
#     - Sets parent FEG TMG_CRITICALITY to calculated value
#   * Criticality ranking: CRIT-1 (1) > CRIT-2 (2) > NONCRT-1 (3) > NONCRT-2 (4) > RTF (5)
#
# PWC Recommendation:
# - Complexity: Medium (103 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Asset Management, ALM 3819
# - Additional Comments: Updates FEG criticality based on children and locations
#
# Launch Points: 1
# - SCFEGCRITICALITY_ACTION (TMG_FEGS.TMG_CRITICALITY, ACTION event)
#
# Dependencies: 
# - TMG_FEGS table (Field Engineering Groups)
# - TMG_FEGRELATE table (FEG relationships)
# - LOCATIONS table (with PLUSCRITICAL field)
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
# 2015-07-28  SK                          ALM 3819 - Created
################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.tmg_fegs.tmg_criticality.action")

def find_criticality(criticalities_set):
    """
    Calculate the best (highest priority) criticality from a set of criticality values.
    
    Args:
        criticalities_set: Set of criticality string values
        
    Returns:
        String representing the highest priority criticality
    """
    # Define ranking (lower number = higher priority)
    ranks = {
        "CRIT-1": 1,
        "CRIT-2": 2,
        "NONCRT-1": 3,
        "NONCRT-2": 4,
        "RTF": 5
    }
    
    best_criticality = None
    best_rank = 999
    
    for crit in criticalities_set:
        rank = ranks.get(crit, 999)
        if rank < best_rank:
            best_rank = rank
            best_criticality = crit
    
    return best_criticality if best_criticality else "RTF"

try:
    # Get current FEG MBO
    feg_mbo = mbo
    
    # Get current criticality and top rank
    curr_crit = feg_mbo.getString("TMG_CRITICALITY")
    top_rank = "CRIT-1"
    
    logger.debug("Processing criticality update for FEG: " + feg_mbo.getString("TMG_FEGID") + 
                 ", current criticality: " + curr_crit)
    
    # Get parent FEG
    parent_set_feg = feg_mbo.getMboSet("TMG_FEGPARENT")
    
    try:
        if not parent_set_feg.isEmpty():
            parent_crit = parent_set_feg.getMbo(0)
            
            # If current criticality is top rank, set parent to top rank immediately
            if curr_crit.upper() == top_rank:
                parent_crit.setValue("TMG_CRITICALITY", top_rank)
                logger.info("Set parent FEG to top rank CRIT-1")
            else:
                # Collect criticalities from child FEGs and locations
                criticalities_set = set()
                
                # Get child FEGs
                child_fegs = parent_crit.getMboSet("TMG_CHILDFEGS")
                
                try:
                    if not child_fegs.isEmpty():
                        curr_mbo = child_fegs.moveFirst()
                        while curr_mbo is not None:
                            test_set = curr_mbo.getMboSet("TMG_FEGS").getMbo(0)
                            
                            # If this is the current FEG, use current criticality
                            if curr_mbo.getString("TMG_FEGID").upper() == feg_mbo.getString("TMG_FEGID").upper():
                                criticalities_set.add(curr_crit)
                            else:
                                criticalities_set.add(test_set.getString("TMG_CRITICALITY"))
                            
                            curr_mbo = child_fegs.moveNext()
                finally:
                    child_fegs.close()
                
                # Get locations associated with parent FEG
                loc_feg = parent_crit.getMboSet("TMG_FEGLOCSTOFEG")
                
                try:
                    if not loc_feg.isEmpty():
                        curr_mbo1 = loc_feg.moveFirst()
                        while curr_mbo1 is not None:
                            test_set = curr_mbo1.getMboSet("TMG_FEGLOCSTOLOCS").getMbo(0)
                            status = test_set.getString("STATUS")
                            
                            # Only include locations with specific statuses
                            if status.upper() in ["ACTIVE", "NOT READY", "DWIP"]:
                                crit = test_set.getString("PLUSCRITICAL")
                                criticalities_set.add(crit)
                                
                                # Break early if top rank found
                                if crit.upper() == top_rank:
                                    break
                            
                            curr_mbo1 = loc_feg.moveNext()
                finally:
                    loc_feg.close()
                
                # Calculate and set best criticality
                if criticalities_set:
                    best_crit = find_criticality(criticalities_set)
                    parent_crit.setValue("TMG_CRITICALITY", best_crit)
                    logger.info("Updated parent FEG criticality to: " + best_crit)
    finally:
        parent_set_feg.close()
    
except Exception as e:
    logger.error("Error updating FEG criticality: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_fegs.tmg_criticality.action",
    "description": "FEG Criticality Action - Update parent FEG criticality based on children and locations",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCFEGCRITICALITY_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_FEGS",
            "attributeName": "TMG_CRITICALITY",
            "description": "Update parent FEG criticality when child FEG or location criticality changes",
            "runAction": True
        }
    ]
}
