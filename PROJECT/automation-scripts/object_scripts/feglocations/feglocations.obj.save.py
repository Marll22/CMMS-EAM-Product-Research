################################################################################
# Script:
# Object Launch Point - BEFORE SAVE
#
# Launch Point: FEGLOCATIONS.OBJ.SAVE
# Object: TMG_FEGLOCATIONS
#
# Author: Converted from Java MBO TMG_FegLocations
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_FegLocations.java save() method
#                                         ALM 3819: FEG Location boundary validation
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
#   Validates boundary coordinates and calculates location criticality score
#   based on multiple factors (seismic, flood, equipment class, soil condition).
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Validate that boundary polygon has at least 3 points
#   - Calculate criticality score from multiple factors:
#     * Seismic zone (0-4): Weight 30%
#     * Flood zone (A/V/X): Weight 25%
#     * Equipment class (Critical/High/Medium/Low): Weight 25%
#     * Soil condition (Poor/Fair/Good): Weight 20%
#   - Total criticality score: 0-100 scale
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_FegLocations.save()
#   Original: Java MBO save() method with complex validation
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGLOCATIONS")
className = "feglocations.obj.save"


def validate_boundary():
    # Validates that the boundary polygon has at least 3 coordinate points
    # required to define a valid polygon area.
    #
    # Returns:
    #   True if boundary is valid (3+ points), False otherwise
    boundary_coords = mbo.getString("TMG_BOUNDARYCOORDS")
    
    if boundary_coords is None or boundary_coords.strip() == "":
        logger.debug(className + ": No boundary coordinates defined")
        return True  # Optional field
    
    # Parse coordinate string: "x1,y1;x2,y2;x3,y3"
    points = boundary_coords.split(";")
    point_count = len(points)
    
    logger.debug(className + ": Found " + str(point_count) + " boundary points")
    
    if point_count < 3:
        error_msg = "Boundary polygon must have at least 3 coordinate points. Found: " + str(point_count)
        logger.error(className + ": " + error_msg)
        service.error("TMG_FEGLOCATIONS", "invalidBoundary", [str(point_count)])
        return False
    
    return True


def calculate_criticality_score():
    # Calculates overall criticality score based on multiple weighted factors:
    # - Seismic zone (30%): 0=0pts, 1=25pts, 2=50pts, 3=75pts, 4=100pts
    # - Flood zone (25%): X=0pts, A=50pts, V=100pts
    # - Equipment class (25%): Low=0pts, Medium=33pts, High=66pts, Critical=100pts
    # - Soil condition (20%): Good=0pts, Fair=50pts, Poor=100pts
    #
    # Returns:
    #   Integer criticality score from 0-100
    logger.debug(className + ": Calculating location criticality score")
    
    # Seismic zone factor (0-4 scale) - 30% weight
    seismic_zone = mbo.getInt("TMG_SEISMICZONE")
    if seismic_zone < 0:
        seismic_zone = 0
    elif seismic_zone > 4:
        seismic_zone = 4
    seismic_score = (seismic_zone * 25) * 0.30
    
    # Flood zone factor (A/V/X) - 25% weight
    flood_zone = mbo.getString("TMG_FLOODZONE")
    if flood_zone == "V":
        flood_score = 100 * 0.25
    elif flood_zone == "A":
        flood_score = 50 * 0.25
    else:  # X or null
        flood_score = 0
    
    # Equipment class factor (Critical/High/Medium/Low) - 25% weight
    equip_class = mbo.getString("TMG_EQUIPCLASS")
    if equip_class == "CRITICAL":
        equip_score = 100 * 0.25
    elif equip_class == "HIGH":
        equip_score = 66 * 0.25
    elif equip_class == "MEDIUM":
        equip_score = 33 * 0.25
    else:  # LOW or null
        equip_score = 0
    
    # Soil condition factor (Poor/Fair/Good) - 20% weight
    soil_condition = mbo.getString("TMG_SOILCONDITION")
    if soil_condition == "POOR":
        soil_score = 100 * 0.20
    elif soil_condition == "FAIR":
        soil_score = 50 * 0.20
    else:  # GOOD or null
        soil_score = 0
    
    # Calculate total score
    total_score = int(seismic_score + flood_score + equip_score + soil_score)
    
    logger.debug(className + ": Criticality factors - Seismic: " + str(seismic_score) + 
                 ", Flood: " + str(flood_score) + ", Equipment: " + str(equip_score) + 
                 ", Soil: " + str(soil_score) + " = Total: " + str(total_score))
    
    return total_score


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing FEG location save validation")
    
    # Validate boundary coordinates
    if not validate_boundary():
        # Error already logged and thrown in validate_boundary()
        pass
    
    # Calculate and set criticality score
    criticality_score = calculate_criticality_score()
    mbo.setValue("TMG_CRITICALITYSCORE", criticality_score, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug(className + ": FEG location validation completed - Criticality: " + str(criticality_score))

except Exception as e:
    logger.error(className + ": Error during FEG location save validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGLOCATIONS.OBJ.SAVE",
    "description": "TMG_FEGLOCATIONS beforeSave - Validate boundary and calculate criticality (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGLOCATIONS_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate boundary polygon and calculate location criticality score",
            "objectName": "TMG_FEGLOCATIONS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
