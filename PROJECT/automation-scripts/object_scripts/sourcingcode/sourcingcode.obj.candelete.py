################################################################################
# Script:
# Object Launch Point - CANDELETE
#
# Launch Point: SOURCINGCODE.OBJ.CANDELETE
# Object: TMG_SOURCINGCODE
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_SourcingCode.java canDelete()
#                                         Validate no inventory references exist before delete
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory / Item Management
#
################################################################################
#
# DESCRIPTION:
#   Validates that a sourcing code can be deleted by checking for existing
#   inventory references. Prevents deletion of sourcing codes that are actively
#   used in inventory records, maintaining referential integrity.
#
# BUSINESS REQUIREMENTS:
#   - Prevent deletion of sourcing codes with existing inventory references
#   - Display count of inventory records using the sourcing code
#   - Maintain referential integrity between sourcing codes and inventory
#   - Provide clear error message to user with affected record count
#
# CONVERTED FROM: tmg.plus.app.item.TMG_SourcingCode.canDelete()
#   Original: Java MBO canDelete() method
#   Relationship: Uses TMG_GETINVREF relationship to find inventory references
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_SOURCINGCODE")
className = "sourcingcode.obj.candelete"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Get the set of inventory records referencing this sourcing code
    invSet = mbo.getMboSet("TMG_GETINVREF")
    
    # Check if any inventory records exist
    if not invSet.isEmpty():
        # Count the number of inventory references
        count = invSet.count()
        logger.warn(className + ": Cannot delete sourcing code - " + str(count) + 
                   " inventory references exist")
        
        # Throw exception with count of affected records
        # Message key: "item", "cndsc" (Cannot Delete Sourcing Code)
        params = [str(count)]
        raise MXApplicationException("item", "cndsc", params)
    
    logger.debug(className + ": Sourcing code can be deleted - no inventory references")
    
except MXApplicationException as e:
    # Re-raise application exceptions (validation failures)
    raise
    
except Exception as e:
    # Log and re-raise any other errors
    logger.error(className + ": Error validating sourcing code delete", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SOURCINGCODE.OBJ.CANDELETE",
    "description": "Validate no inventory references exist before deleting sourcing code",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "SOURCINGCODE_OBJ_CANDELETE",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Prevent deletion of sourcing codes with inventory references",
        "objectName": "TMG_SOURCINGCODE",
        "save": False,
        "add": False,
        "update": False,
        "delete": True,
        "beforeDelete": True
    }]
}
