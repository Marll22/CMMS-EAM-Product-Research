# ============================================================================
# Maximo Automation Script: persongroup.obj.init.py
# Object Launch Point - PERSONGROUP (Person Groups)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: persongroup.obj.init.py
# - Launch Point: PERSONGROUP (Object)
# - Event: initializeValue / init
# - scriptConfig:
#     initializeValue: true
#
# Description:
# ------------
# Control edit permissions for person group records based on group type and 
# user security groups:
# - WM-BUADMIN users can only edit alphanumeric person group types
# - SCM_ADMIN users can only edit numeric person group types
# - SECURITYADMIN users can edit tmg_type field
# - Others cannot edit tmg_type
#
# Business Requirements:
# ----------------------
# - Check user security groups (C2_SCG_WM-BUADMIN, C2_SNC_WM-BUADMIN, C2_SCM_ADMIN, C2_SECURITYADMIN)
# - If person group tmg_type is not null:
#   - WM-BUADMIN: can only edit if type contains letters
#   - SCM_ADMIN: can only edit if type is all numeric
# - SECURITYADMIN can always edit tmg_type field
# - All others: tmg_type is readonly
#
# Dependencies:
# -------------
# - PERSONGROUP.TMG_TYPE field
# - Security groups: C2_SCG_WM-BUADMIN, C2_SNC_WM-BUADMIN, C2_SCM_ADMIN, C2_SECURITYADMIN
# - Helper functions: user_in_group(), has_alpha()
#
# Source TRM Rule:
# ----------------
# - TRM File: persongroup_rules.xml
# - TRM Event: OnInit
# - Rule ID: 04243447063014911709
# - Modified By: MAXADMIN
# - Modified Date: 2014-11-13 08:03:03
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.persongroup.obj.init")

def user_in_group(group_name, user_groups):
    """
    Check if user is in a specific security group.
    
    Args:
        group_name: Name of the security group
        user_groups: Array of user's security groups
    
    Returns:
        Boolean indicating if user is in the group
    """
    if user_groups is not None:
        for i in range(len(user_groups)):
            if user_groups[i] == group_name:
                return True
    return False

def has_alpha(text):
    """
    Check if text contains alphabetic characters.
    
    Args:
        text: String to check
    
    Returns:
        Boolean indicating if text contains letters
    """
    if text is None or text == "":
        return False
    
    for char in text:
        if char.isalpha():
            return True
    return False

try:
    # Clear any previous session variable
    # Note: In Jython, we can store in a dictionary or session context
    # This is equivalent to: MAXIMO.sv_persongroupcreate = undefined
    
    # Initialize - set record as editable by default
    mbo.setFlag(MboConstants.READONLY, False)
    
    # Get user's security groups
    user_groups = mbo.getUserInfo().getUserGroups()
    
    # Check if tmg_type is populated
    if not mbo.isNull("TMG_TYPE"):
        tmg_type = mbo.getString("TMG_TYPE")
        
        # Check if user is in WM-BUADMIN groups
        if (user_in_group("C2_SCG_WM-BUADMIN", user_groups) or 
            user_in_group("C2_SNC_WM-BUADMIN", user_groups)):
            # WM-BUADMIN can only edit alphanumeric types
            if not has_alpha(tmg_type):
                # Type is all numeric - set readonly
                mbo.setFlag(MboConstants.READONLY, True)
                logger.debug("Set PERSONGROUP readonly - WM-BUADMIN user, numeric type: " + tmg_type)
        
        # Check if user is in SCM_ADMIN group
        if user_in_group("C2_SCM_ADMIN", user_groups):
            # SCM_ADMIN can only edit numeric types
            if has_alpha(tmg_type):
                # Type contains letters - set readonly
                mbo.setFlag(MboConstants.READONLY, True)
                logger.debug("Set PERSONGROUP readonly - SCM_ADMIN user, alpha type: " + tmg_type)
    
    # Handle tmg_type field readonly
    if user_in_group("C2_SECURITYADMIN", user_groups):
        # SECURITYADMIN can always edit tmg_type
        mbo.setFieldFlag("TMG_TYPE", MboConstants.READONLY, False)
    else:
        # All others cannot edit tmg_type
        mbo.setFieldFlag("TMG_TYPE", MboConstants.READONLY, True)

except Exception as e:
    logger.error("Error in persongroup.obj.init: " + str(e))
    raise

# ============================================================================
# Script Configuration for Launch Point Creation:
# ============================================================================
# {
#   "autoscript": "persongroup.obj.init",
#   "description": "Control person group edit permissions by type and user groups",
#   "version": "1.0",
#   "active": true,

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PERSONGROUP.OBJ.INIT",
    "description": "Initialize PERSONGROUP record (converted from persongroup_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PERSONGROUP_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize PERSONGROUP record",
            "objectName": "PERSONGROUP",
            "initializeValue": True
        }
    ]
}
