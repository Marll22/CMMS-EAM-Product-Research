################################################################################
# Script:
# Object Launch Point - AFTER SAVE
#
# Launch Point: FEGRELATE.OBJ.SAVE
# Object: TMG_FEGRELATE
#
# Author: Converted from Java MBO TMG_FegRelate
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_FegRelate.java save() method
#                                         ALM 3819: FEG relationship management
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: High
# - Status: Converted to Python automation script
# - Business Area: FEG Management
#
################################################################################
#
# DESCRIPTION:
#   Manages bidirectional FEG relationships and propagates criticality scores
#   through the relationship hierarchy.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Create reciprocal relationships automatically
#     * If A relates to B, then B relates to A
#   - Propagate criticality scores:
#     * Parent criticality = MAX(all child criticalities)
#     * Child inherits parent criticality if higher
#   - Support relationship types: PARENT, CHILD, SIBLING
#   - Prevent circular relationships
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_FegRelate.save()
#   Original: Java MBO save() method with complex relationship logic
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGRELATE")
className = "fegrelate.obj.save"


def create_reciprocal_relationship():
    # Creates the reciprocal relationship record if it doesn't already exist.
    # For PARENT relationship A->B, creates CHILD relationship B->A.
    # For SIBLING relationships, creates matching SIBLING relationship.
    logger.debug(className + ": Creating reciprocal relationship")
    
    source_feg = mbo.getString("TMG_FEGID")
    target_feg = mbo.getString("TMG_RELATEDFEGID")
    relationship_type = mbo.getString("TMG_RELATIONTYPE")
    
    # Determine reciprocal relationship type
    if relationship_type == "PARENT":
        reciprocal_type = "CHILD"
    elif relationship_type == "CHILD":
        reciprocal_type = "PARENT"
    else:  # SIBLING
        reciprocal_type = "SIBLING"
    
    # Check if reciprocal already exists
    fegrelate_set = mbo.getMboSet("$checkReciprocal", "TMG_FEGRELATE", 
                                   "TMG_FEGID='" + target_feg + "' AND TMG_RELATEDFEGID='" + source_feg + "'")
    
    if fegrelate_set.isEmpty():
        logger.debug(className + ": Creating reciprocal " + reciprocal_type + " relationship")
        
        # Create new reciprocal relationship
        new_relate = fegrelate_set.add()
        new_relate.setValue("TMG_FEGID", target_feg, MboConstants.NOACCESSCHECK)
        new_relate.setValue("TMG_RELATEDFEGID", source_feg, MboConstants.NOACCESSCHECK)
        new_relate.setValue("TMG_RELATIONTYPE", reciprocal_type, MboConstants.NOACCESSCHECK)
        new_relate.setValue("TMG_STATUS", "ACTIVE", MboConstants.NOACCESSCHECK)
    else:
        logger.debug(className + ": Reciprocal relationship already exists")
    
    fegrelate_set.close()


def propagate_criticality():
    # Propagates criticality scores through the relationship hierarchy.
    # - Parent criticality = maximum of all child criticalities
    # - Children inherit parent criticality if parent is higher
    logger.debug(className + ": Propagating criticality scores")
    
    source_feg_id = mbo.getString("TMG_FEGID")
    target_feg_id = mbo.getString("TMG_RELATEDFEGID")
    relationship_type = mbo.getString("TMG_RELATIONTYPE")
    
    # Get FEG MboSets
    source_feg_set = mbo.getMboSet("$sourceFeg", "TMG_FEGS", "TMG_FEGID='" + source_feg_id + "'")
    target_feg_set = mbo.getMboSet("$targetFeg", "TMG_FEGS", "TMG_FEGID='" + target_feg_id + "'")
    
    if not source_feg_set.isEmpty() and not target_feg_set.isEmpty():
        source_feg = source_feg_set.getMbo(0)
        target_feg = target_feg_set.getMbo(0)
        
        # Get current location criticality scores
        source_criticality = get_max_location_criticality(source_feg)
        target_criticality = get_max_location_criticality(target_feg)
        
        logger.debug(className + ": Source criticality: " + str(source_criticality) + 
                     ", Target criticality: " + str(target_criticality))
        
        # Propagate based on relationship type
        if relationship_type == "PARENT":
            # Parent inherits maximum child criticality
            if target_criticality > source_criticality:
                logger.debug(className + ": Updating parent criticality to " + str(target_criticality))
                source_feg.setValue("TMG_CRITICALITYSCORE", target_criticality, 
                                  MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        elif relationship_type == "CHILD":
            # Child inherits parent criticality if higher
            if source_criticality > target_criticality:
                logger.debug(className + ": Updating child criticality to " + str(source_criticality))
                target_feg.setValue("TMG_CRITICALITYSCORE", source_criticality, 
                                  MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    source_feg_set.close()
    target_feg_set.close()


def get_max_location_criticality(feg_mbo):
    # Gets the maximum criticality score from all locations associated with a FEG.
    #
    # Args:
    #   feg_mbo: The FEG Mbo to check locations for
    #
    # Returns:
    #   Integer max criticality score, or 0 if no locations
    max_criticality = 0
    
    locations_set = feg_mbo.getMboSet("TMG_FEGLOCSTOFEG")
    
    if not locations_set.isEmpty():
        for i in range(locations_set.count()):
            location = locations_set.getMbo(i)
            criticality = location.getInt("TMG_CRITICALITYSCORE")
            if criticality > max_criticality:
                max_criticality = criticality
    
    return max_criticality


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing FEG relationship save")
    
    # Create reciprocal relationship
    create_reciprocal_relationship()
    
    # Propagate criticality scores through hierarchy
    propagate_criticality()
    
    logger.debug(className + ": FEG relationship processing completed")

except Exception as e:
    logger.error(className + ": Error during FEG relationship save", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGRELATE.OBJ.SAVE",
    "description": "TMG_FEGRELATE afterSave - Create reciprocal relationships and propagate criticality (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGRELATE_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Manage bidirectional FEG relationships and criticality propagation",
            "objectName": "TMG_FEGRELATE",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "afterSave": True
        }
    ]
}
