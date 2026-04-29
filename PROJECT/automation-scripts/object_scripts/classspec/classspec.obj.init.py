################################################################################
# Script:
# Object Launch Point - INIT
#
# Launch Point: CLASSSPEC.OBJ.INIT
# Object: CLASSSPEC
#
# Author: Converted from Java MBO TMG_ClassSpec
#
# Revision:
# Date        User                        Comment
# 2025-12-01  Automation                  Converted from TMG_ClassSpec.java init() method
#                                         TR008763: Set USEINLOCDESC default value
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Asset Catalog
#
################################################################################
#
# DESCRIPTION:
#   Initializes CLASSSPEC object when constructed and MboValues are initialized.
#   Sets default value for USEINLOCDESC field when adding a new record.
#
# BUSINESS REQUIREMENTS (TR008763):
#   - Set USEINLOCDESC to false (0) when adding new ClassSpec records
#   - Use NOACCESSCHECK and NOVALIDATION flags to bypass standard checks
#
# CONVERTED FROM: tmg.app.assetcatalog.TMG_ClassSpec.init()
#   Original: Java MBO init() method
#   TR: TR008763
#
################################################################################

from psdi.mbo import MboConstants


def initialize_classspec():
    # Initialize CLASSSPEC object.
    # 
    # Sets USEINLOCDESC field to false when adding a new record.
    # Uses flag combination: NOACCESSCHECK | NOVALIDATION (value: 11)
    # 
    # TR008763: Default USEINLOCDESC to false for new records
    
    # Check if this is a new record being added
    if mbo.toBeAdded():
        # Set USEINLOCDESC to false (0) with flags:
        # MboConstants.NOACCESSCHECK (2) | MboConstants.NOVALIDATION (8) = 11
        mbo.setValue("USEINLOCDESC", False, 
                     MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_classspec()
    
except Exception as e:
    # Log error and re-raise
    service.error("Error initializing CLASSSPEC: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "CLASSSPEC.OBJ.INIT",
    "description": "Initialize CLASSSPEC - Set USEINLOCDESC default value (TR008763)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CLASSSPEC_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize CLASSSPEC object with default values",
            "objectName": "CLASSSPEC",
            "initializeValue": True
        }
    ]
}
