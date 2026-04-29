################
# Script: Location Plus Criticality Field Action Handler
# Object/Field: LOCATIONS.PLUSCRITICAL
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: locations.pluscritical.action.py
#
# Conversion: Converted from TMG_FldPlusCriticality.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\location\TMG_FldPlusCriticality.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Update criticality levels for related Field Engineering Groups (FEGs) based on location criticality
#
# Business Logic:
# - When location's PLUSCRITICAL field changes, cascades criticality to related FEGs
# - Retrieves all related FEGs via TMG_LOC2SC_FEGS relationship
# - If current criticality is top rank (CRIT-1), sets all related FEGs to CRIT-1
# - Otherwise, evaluates criticality based on:
#   * FEG locations' criticality (via TMG_FEGLOCSTOFEG and TMG_FEGLOCSTOLOCS)
#   * Child FEGs' criticality (via TMG_CHILDFEGS)
#   * Only considers locations with status: ACTIVE, NOT READY, or DWIP
# - Determines least criticality level using predefined ranking system:
#   1. CRIT-1 (highest priority)
#   2. CRIT-2
#   3. NONCRT-1
#   4. NONCRT-2
#   5. RTF
#   6. NOT SET (lowest priority)
# - Sets FEG's TMG_CRITICALITY to the least criticality level found
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Location criticality management, FEG criticality synchronization
#
# Launch Points: 1
# - SCPLUSCRITICALITY_ACTION (LOCATIONS.PLUSCRITICAL, ACTION event)
#
# Dependencies: 
# - TMG_LOC2SC_FEGS relationship (location to FEGs)
# - TMG_FEGLOCSTOFEG relationship (FEG to FEG locations)
# - TMG_FEGLOCSTOLOCS relationship (FEG locations to locations)
# - TMG_CHILDFEGS relationship (parent FEG to child FEGs)
# - TMG_FEGS table (FEG records)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.locations.pluscritical.action")

def find_criticality(criticalities_set):
    # Determine the least (most critical) criticality level from a set
    # Rankings: 1=CRIT-1 (highest), 2=CRIT-2, 3=NONCRT-1, 4=NONCRT-2, 5=RTF, 6=NOT SET (lowest)
    #
    # Args:
    #     criticalities_set: Set of criticality strings to evaluate
    #
    # Returns:
    #     String with the least (most critical) criticality level found
    
    ranks = {
        1: "CRIT-1",
        2: "CRIT-2",
        3: "NONCRT-1",
        4: "NONCRT-2",
        5: "RTF",
        6: "NOT SET"
    }
    
    # Iterate through ranks in order to find least criticality
    for rank_value in sorted(ranks.keys()):
        criticality_str = ranks[rank_value]
        if criticality_str in criticalities_set:
            return criticality_str
    
    return None

try:
    # Get the current location Mbo
    location_mbo = mbo
    curr_crit = location_mbo.getString("PLUSCRITICAL")
    top_rank = "CRIT-1"
    
    # Get related FEGs
    related_fegs = location_mbo.getMboSet("TMG_LOC2SC_FEGS")
    
    try:
        if not related_fegs.isEmpty():
            rel_feg = related_fegs.moveFirst()
            
            while rel_feg is not None:
                if curr_crit and curr_crit.upper() == top_rank:
                    # If current location is CRIT-1, set all related FEGs to CRIT-1
                    rel_feg.setValue("TMG_CRITICALITY", top_rank)
                else:
                    # Otherwise, determine criticality based on locations and child FEGs
                    criticalities_set = set()
                    
                    # Check FEG locations for criticality
                    loc_feg = rel_feg.getMboSet("TMG_FEGLOCSTOFEG")
                    
                    try:
                        if not loc_feg.isEmpty():
                            curr_loc_mbo = loc_feg.moveFirst()
                            
                            while curr_loc_mbo is not None:
                                # Get the location record for this FEG location
                                test_set = curr_loc_mbo.getMboSet("TMG_FEGLOCSTOLOCS").getMbo(0)
                                
                                if test_set is not None:
                                    status = test_set.getString("STATUS")
                                    
                                    # Only consider active, not ready, or DWIP locations
                                    if status and (status.upper() == "ACTIVE" or 
                                                 status.upper() == "NOT READY" or 
                                                 status.upper() == "DWIP"):
                                        if curr_loc_mbo.getString("TMG_LOCATION") == location_mbo.getString("LOCATION"):
                                            criticalities_set.add(curr_crit)
                                        else:
                                            criticalities_set.add(test_set.getString("PLUSCRITICAL"))
                                
                                curr_loc_mbo = loc_feg.moveNext()
                    finally:
                        loc_feg.close()
                    
                    # Check child FEGs for criticality
                    child_fegs = rel_feg.getMboSet("TMG_CHILDFEGS")
                    
                    try:
                        if not child_fegs.isEmpty():
                            curr_child_mbo = child_fegs.moveFirst()
                            
                            while curr_child_mbo is not None:
                                child_feg_set = curr_child_mbo.getMboSet("TMG_FEGS")
                                
                                if not child_feg_set.isEmpty():
                                    crit = child_feg_set.getMbo(0).getString("TMG_CRITICALITY")
                                    
                                    if crit and crit.upper() == top_rank:
                                        criticalities_set.add(crit)
                                        break  # CRIT-1 found, no need to check further
                                    elif crit:
                                        criticalities_set.add(crit)
                                
                                curr_child_mbo = child_fegs.moveNext()
                    finally:
                        child_fegs.close()
                    
                    # Set FEG criticality to the least (most critical) found
                    least_critical = find_criticality(criticalities_set)
                    if least_critical is not None:
                        rel_feg.setValue("TMG_CRITICALITY", least_critical)
                
                rel_feg = related_fegs.moveNext()
    finally:
        related_fegs.close()
    
    logger.debug("Location plus criticality action completed for location: " + 
                location_mbo.getString("LOCATION"))
    
except Exception as e:
    logger.error("Error in location plus criticality action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "locations.pluscritical.action",
    "description": "Location Plus Criticality Action - Update FEG criticality based on location criticality",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPLUSCRITICALITY_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCATIONS",
            "attributeName": "PLUSCRITICAL",
            "description": "Update related FEG criticality when location criticality changes",
            "runAction": True
        }
    ]
}
