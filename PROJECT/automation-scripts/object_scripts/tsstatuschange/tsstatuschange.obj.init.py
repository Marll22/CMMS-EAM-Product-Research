# ============================================================================
# Script: tsstatuschange.obj.init.py
# Object: TMG_TSSTATUSCHANGE
# Launch Point: Object (CUSTOM)
# 
# Description:
# Custom method to retrieve valid timesheet status list based on user permissions
#
# Converted From:
# Java Class: tmg.app.clr.virtual.TMG_TSStatusChange.java
# Method: getList(String tmg_status)
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       PPM 33736: TS status filtering by application auth
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TSSTATUSCHANGE")
className = "tsstatuschange.obj.init"


def get_valid_ts_status_list():
    # Get list of valid timesheet status values based on user permissions
    #
    # Business Rules (PPM 33736):
    # - Filter status list to only PNDAPPR, PNDSUBMIT, REVIEW, VERIFIED
    # - Apply application authorization filtering based on user groups
    # - Use user profile to determine authorized groups
    # - Return filtered MboSetRemote for valid statuses
    
    logger.debug(className + ": Getting valid TS status list")
    
    # Get user profile and information
    user_info = mbo.getThisMboSet().getUserInfo()
    profile = mbo.getMboServer().getProfile(user_info)
    
    # Get owner MboSet and application name
    owner = mbo.getOwner()
    owner_mbo_set = owner.getThisMboSet()
    app_name = owner_mbo_set.getApp()
    
    # Get tmg_status MboSet from owner
    ts_status_set = owner.getList("tmg_status")
    
    # Build where clause to filter status list by:
    # 1. Valid status values (PNDAPPR, PNDSUBMIT, REVIEW, VERIFIED)
    # 2. Application authorization in user's groups
    groups_string = profile.getGroupsString()
    
    where_clause = "value in ('PNDAPPR','PNDSUBMIT','REVIEW','VERIFIED') and exists ( select 'x' from maximo.applicationauth where app = '" + app_name + "' and optionname = synonymdomain.value and groupname in " + groups_string + ")"
    
    # Set where clause and reset MboSet
    ts_status_set.setWhere(where_clause)
    ts_status_set.reset()
    
    logger.debug(className + ": Retrieved filtered TS status list for app: " + app_name)
    return ts_status_set


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    status_list = get_valid_ts_status_list()
    logger.debug(className + ": TS status list retrieval completed successfully")

except Exception as e:
    logger.error(className + ": Error getting TS status list: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TSSTATUSCHANGE.OBJ.INIT",
    "description": "Get valid timesheet status list filtered by user permissions (PPM 33736)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TSSTATUSCHANGE_OBJ_INIT",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Get filtered TS status list by application authorization and user groups",
            "objectName": "TMG_TSSTATUSCHANGE",
            "init": False,
            "add": False,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
