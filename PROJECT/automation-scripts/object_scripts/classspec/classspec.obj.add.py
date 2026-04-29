################################################################################
# Script:
# Object Launch Point - ADD
#
# Launch Point: CLASSSPEC.OBJ.ADD
# Object: CLASSSPEC
#
# Author: Converted from Java MBO TMG_ClassSpec
#
# Revision:
# Date        User                        Comment
# 2025-12-01  Automation                  Converted from TMG_ClassSpec.java add() method
#                                         TR008763: Set USEINLOCDESC to null on add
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
#   Called when a new CLASSSPEC MBO is added. Sets USEINLOCDESC field to null
#   to ensure proper initialization flow.
#
# BUSINESS REQUIREMENTS (TR008763):
#   - Set USEINLOCDESC to null when adding new ClassSpec records
#   - Allows subsequent init() logic to properly set the default value
#
# CONVERTED FROM: tmg.app.assetcatalog.TMG_ClassSpec.add()
#   Original: Java MBO add() method
#   TR: TR008763
#
################################################################################


def add_classspec():
    # Add new CLASSSPEC record.
    # 
    # Sets USEINLOCDESC field to null to ensure proper initialization.
    # This is called after the base add() logic completes.
    # 
    # TR008763: Set USEINLOCDESC to null on add
    
    # Set USEINLOCDESC to null
    # This allows the init() method to set the proper default value
    mbo.setValueNull("USEINLOCDESC")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    add_classspec()
    
except Exception as e:
    # Log error and re-raise
    service.error("Error adding CLASSSPEC: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "CLASSSPEC.OBJ.ADD",
    "description": "Add CLASSSPEC record - Set USEINLOCDESC field to null (TR008763)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CLASSSPEC_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add new CLASSSPEC record with proper field initialization",
            "objectName": "CLASSSPEC",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
