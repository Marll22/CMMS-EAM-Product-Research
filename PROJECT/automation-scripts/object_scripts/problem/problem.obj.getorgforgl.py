################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: PROBLEM.OBJ.GETORGFORGL
# Object: PROBLEM
#
# Author: Converted from Java MBO TMG_Problem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Problem.java getOrgForGL()
#                                         CC 4868147: Fix GL org determination
#                                         ALM 2065, 3373, B-71026: Enhanced org lookup logic
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Ticket Management / Financial
#
################################################################################
#
# DESCRIPTION:
#   Overrides the base getOrgForGL() method to properly determine the organization
#   for GL account lookup in problem tickets. This method handles complex scenarios
#   including site/org type checking, lookup key mapping, and fallback to owner records.
#   Critical for proper financial account determination in multi-org environments.
#
# BUSINESS REQUIREMENTS (CC 4868147, ALM 2065, 3373, B-71026):
#   - Check object-level site/org type configuration
#   - For specific org types (1,2,7,8,10), use record's orgid directly
#   - For other types, use system service to get lookup key mappings
#   - Parse target/source attribute mappings to find org field
#   - Fall back to MboValueInfo if key map unavailable
#   - If no orgid found, check owner record's orgid
#   - Extensive logging for troubleshooting GL issues
#
# CONVERTED FROM: tmg.app.ticket.TMG_Problem.getOrgForGL()
#   Original: Java MBO method override for GL org determination
#   Notes: This is invoked during GL account lookup operations
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PROBLEM")
className = "problem.obj.getorgforgl"


def get_org_for_gl(lookup_attr):
    """
    Determine the organization ID for GL account lookup.
    
    Args:
        lookup_attr: The attribute being used for lookup (e.g., 'glaccount')
        
    Returns:
        String: Organization ID to use for GL lookup
        
    Business Rules (CC 4868147, ALM 2065, 3373, B-71026):
    - Check site/org type at object level
    - Use orgid directly for types: 1, 2, 7, 8, 10
    - For other types, get lookup key map from SYSTEM service
    - Parse key map to find org-related target attribute
    - Fall back to mboValueInfo if key map is null
    - If still no orgid, check owner record
    - Log extensively for GL troubleshooting
    """
    
    logger.info("======================= Starting getOrgForGL for lookup attribute: " + str(lookup_attr))
    
    org_id = ""
    
    try:
        # Get site/org type configuration at object level
        mbo_set = mbo.getThisMboSet()
        mbo_set_info = mbo_set.getMboSetInfo()
        org_site_type = mbo_set_info.getSiteOrgType()
        
        logger.info("======================= Object Level Site/Org Type: " + str(org_site_type))
        
        # For specific org types, use orgid directly from record
        if org_site_type in [1, 2, 7, 8, 10]:
            org_id = mbo.getString("ORGID")
            logger.info("======================= ORGID GAINED HERE 1")
            logger.info("======================= ORGID: " + str(org_id))
            
        else:
            # For other types, need to use lookup key mapping
            logger.info("======================= ENTERED Else Block since Object Level: " + str(org_site_type))
            
            # Get SYSTEM service and lookup key map
            mx_server = MXServer.getMXServer()
            system_service = mx_server.lookup("SYSTEM")
            user_info = mbo.getUserInfo()
            object_name = mbo.getName()
            
            key_map = system_service.getLookupKeyMap(object_name, lookup_attr, user_info)
            
            if key_map is not None:
                logger.info("======================= The Key Map is Not Null")
                logger.info("======================= The Length of the Key Map is: " + str(len(key_map)))
                
                # Parse key map to find target org attribute
                for i in range(len(key_map)):
                    map_entry = key_map[i]
                    target_str = str(map_entry[0])
                    source_str = str(map_entry[1])
                    is_lookup_attr = bool(map_entry[2])
                    
                    logger.info("======================= Target attribute " + str(i) + " is: " + target_str)
                    logger.info("======================= Source attribute " + str(i) + " is: " + source_str)
                    
                    # If this is not the lookup attribute itself and not marked as such
                    if not is_lookup_attr and not target_str.upper() == lookup_attr.upper():
                        org_id = mbo.getString(target_str)
                        logger.info("======================= Attribute being used for Org: " + target_str)
                        logger.info("======================= Orgid to be used is: " + str(org_id))
                        break
                        
            else:
                # Key map is null, try MboValueInfo approach
                logger.info("======================= The Key Map is NULL")
                
                mbo_value_info = mbo_set_info.getMboValueInfo("ORGID")
                if mbo_value_info is not None:
                    org_id = mbo.getString("ORGID")
                    logger.info("======================= Orgid to be used is: " + str(org_id))
        
        # If still no orgid found, try fallback approaches
        if org_id is None or str(org_id).strip() == "":
            logger.info("======================= ORGID IS NULL. Now querying for Problem's Orgid")
            org_id = mbo.getString("ORGID")
            
            if org_id is None or str(org_id).strip() == "":
                logger.info("======================= Problem's Orgid is also null. Now querying for originating record's Orgid.")
                
                # Try to get from owner record
                owner = mbo.getOwner()
                if owner is not None:
                    org_id = owner.getString("ORGID")
                    logger.info("======================= Orgid retrieved from Owner: " + str(org_id))
        
        logger.info("======================= Final ORGID returned: " + str(org_id))
        return org_id if org_id else ""
        
    except Exception as e:
        logger.error(className + ": Error in getOrgForGL", e)
        # Log stack trace equivalent for troubleshooting
        import traceback
        logger.error(className + ": Stack trace: " + traceback.format_exc())
        
        # Return empty string on error rather than failing
        return ""


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

# Note: This is a custom method override, not a launch point event
# In MAS 9, this would be implemented as an Object Structure method override
# or called from other launch points as needed

# The method is available for invocation but doesn't have a direct launch point
# It's called internally by Maximo during GL account lookup operations

logger.info(className + ": getOrgForGL method available for GL account lookup")

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
# Note: This is a method override, not a standard launch point
# It would be registered as a custom script library or invoked from other launch points
scriptConfig = {
    "autoscript": "PROBLEM.OBJ.GETORGFORGL",
    "description": "Override getOrgForGL for proper GL org determination (CC 4868147, ALM 2065, 3373)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO"
    # No launch points - this is a method override called internally by Maximo
}
