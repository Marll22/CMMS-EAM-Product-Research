################################################################################
# Script:
# Object Launch Point - SAVE beforeSave (Delete Validation)
#
# Launch Point: TMG_SYSTEMS.OBJ.CANDELETE
# Object: TMG_SYSTEMS
#
# Author: Converted from Java MBO TMG_Systems
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_Systems.java canDelete()
#                                         IN-D09, ALM-1042: Validate system deletion
#                                         with child/reference checks
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Asset/System Management
#
################################################################################
#
# DESCRIPTION:
#   Validates that a system/subsystem/assembly record can be deleted by checking
#   for dependent child systems, item references, and inventory references. Prevents
#   deletion when references exist to maintain system hierarchy and data integrity.
#
# BUSINESS REQUIREMENTS (IN-D09, ALM-1042: System Hierarchy Management):
#   - Prevent deletion of systems with child subsystems
#   - Prevent deletion of systems referenced in ITEM.TMG_SYSTEM
#   - Prevent deletion of subsystems referenced in ITEM.TMG_SUBSYS
#   - Prevent deletion of assemblies referenced in INVENTORY.TMG_ASSEMBLY
#   - Include TMG_SITETYPE as key in validation queries (ALM-1042)
#   - Provide specific error messages for each constraint violation
#
# CONVERTED FROM: tmg.plus.app.system.TMG_Systems.canDelete()
#   Original: Java MBO canDelete() method
#   RICE ID: IN-D09 - System Management Module
#   ALM: 1042 - Add sitetype validation
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.application.TMG_SYSTEMS")
className = "systems.obj.candelete"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    tmg_system = mbo.getString("TMG_SYSTEM")
    tmg_sitetype = mbo.getString("TMG_SITETYPE")
    
    logger.debug(className + ": Validating deletion of system " + tmg_system + 
                " for sitetype " + tmg_sitetype)
    
    # Check 1: Look for child systems/subsystems
    # Query: TMG_PARENT = current system AND TMG_SITETYPE = current sitetype
    sqf_children = SqlFormat(mbo, "TMG_PARENT=:1 and TMG_SITETYPE = :2")
    sqf_children.setObject(1, "TMG_SYSTEMS", "TMG_PARENT", tmg_system)
    sqf_children.setObject(2, "TMG_SYSTEMS", "TMG_SITETYPE", tmg_sitetype)
    children = mbo.getMboSet("$SUBSYSCHILD", "TMG_SYSTEMS", sqf_children.format())
    
    # Check 2: Look for ITEM records referencing this system (TMG_SYSTEM field)
    sqf_item = SqlFormat(mbo, "TMG_SYSTEM=:1")
    sqf_item.setObject(1, "ITEM", "TMG_SYSTEM", tmg_system)
    item_refs = mbo.getMboSet("$SUBSYSITEM", "ITEM", sqf_item.format())
    
    # Check 3: Look for ITEM records referencing this as subsystem (TMG_SUBSYS field)
    sqf_item1 = SqlFormat(mbo, "TMG_SUBSYS=:1")
    sqf_item1.setObject(1, "ITEM", "TMG_SUBSYS", tmg_system)
    item1_refs = mbo.getMboSet("$SUBSYSITEM1", "ITEM", sqf_item1.format())
    
    # Check 4: Look for INVENTORY records referencing this as assembly
    # Query includes sitetype validation via SITE.TMG_SITETYPEMATL
    sqf_inventory = SqlFormat(mbo, "TMG_ASSEMBLY=:1 and SITEID in " +
                             "(select SITEID from SITE where TMG_SITETYPEMATL = :2)")
    sqf_inventory.setObject(1, "INVENTORY", "TMG_ASSEMBLY", tmg_system)
    sqf_inventory.setObject(2, "INVENTORY", "SITEID", tmg_sitetype)
    inventory_refs = mbo.getMboSet("$ASSEMBLY", "INVENTORY", sqf_inventory.format())
    
    # Determine if any references exist
    has_children = not children.isEmpty()
    has_item_refs = not item_refs.isEmpty()
    has_item1_refs = not item1_refs.isEmpty()
    has_inventory_refs = not inventory_refs.isEmpty()
    
    # Allow deletion only if no references exist
    if not (has_children or has_item_refs or has_item1_refs or has_inventory_refs):
        logger.debug(className + ": System deletion validated - no dependent records found")
    else:
        # Log all constraint violations
        if has_children:
            child_count = children.count()
            logger.warn(className + ": Cannot delete system " + tmg_system + 
                       " - has " + str(child_count) + " child subsystem(s)")
            raise MXApplicationException("syst", "cnsys")
        
        if has_item_refs or has_item1_refs:
            total_items = (item_refs.count() if has_item_refs else 0) + \
                         (item1_refs.count() if has_item1_refs else 0)
            logger.warn(className + ": Cannot delete system " + tmg_system + 
                       " - referenced by " + str(total_items) + " ITEM record(s)")
            raise MXApplicationException("syst", "cndlsysrefinitem")
        
        if has_inventory_refs:
            inv_count = inventory_refs.count()
            logger.warn(className + ": Cannot delete system " + tmg_system + 
                       " - referenced by " + str(inv_count) + " INVENTORY record(s)")
            raise MXApplicationException("syst", "cndlsysrefininv")
    
except MXApplicationException as e:
    logger.error(className + ": Validation error preventing system deletion", e)
    raise
except Exception as e:
    logger.error(className + ": Unexpected error validating system deletion", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_SYSTEMS.OBJ.CANDELETE",
    "description": "Validate system deletion - check for child systems and item/inventory references (IN-D09, ALM-1042)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_SYSTEMS_OBJ_CANDELETE",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Validate system deletion - prevent if children or references exist",
        "objectName": "TMG_SYSTEMS",
        "save": True,
        "beforeSave": True,
        "add": False,
        "update": False,
        "delete": True
    }]
}
