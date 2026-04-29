################################################################################
# Script:
# Object Launch Point - BEFORE SAVE
#
# Launch Point: SPECIALINDLOCS.OBJ.SAVE
# Object: TMG_SPECIALINDLOCS
#
# Author: Converted from Java MBO TMG_SpecialIndLocs
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_SpecialIndLocs.java save() method
#                                         TR012297, TR018515, ALM 1415
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Special Indicators/Locations
#
################################################################################
#
# DESCRIPTION:
#   Sets evaluation flags (TMG_PLUSMRULE, TMG_TRR) based on TMG_EVALUATIONSTAT
#   and updates parent location changedate to trigger integration events.
#
# BUSINESS REQUIREMENTS (TR012297, TR018515, ALM 1415):
#   - Set TMG_PLUSMRULE and TMG_TRR flags to True if:
#     * TMG_EVALUATIONSTAT = 'YES' or 'NOEVAL' or null/empty
#   - Set TMG_PLUSMRULE and TMG_TRR flags to False otherwise
#   - Update parent location's changedate when called from SPIND app
#   - Trigger integration events for location changes from other apps
#
# CONVERTED FROM: tmg.plus.app.spind.TMG_SpecialIndLocs.save(), custSave()
#   Original: Java MBO save() and custom method
#   TR: TR012297, TR018515, ALM 1415
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_SPECIALINDLOCS")
className = "specialindlocs.obj.save"


def set_evaluation_flags():
    # Sets TMG_PLUSMRULE and TMG_TRR flags based on TMG_EVALUATIONSTAT value.
    #
    # Logic:
    # - If TMG_EVALUATIONSTAT is YES, NOEVAL, null, or empty: Set both flags to True
    # - Otherwise: Set both flags to False
    logger.debug(className + ": Setting evaluation flags")
    
    # Skip if record is being deleted
    if mbo.toBeDeleted():
        logger.debug(className + ": Record being deleted, skipping flag updates")
        return
    
    tmg_evaluation_stat = mbo.getString("TMG_EVALUATIONSTAT")
    
    # Check if evaluation status qualifies for flag setting
    if (tmg_evaluation_stat is None or 
        tmg_evaluation_stat.strip() == "" or
        tmg_evaluation_stat.upper() == "YES" or
        tmg_evaluation_stat.upper() == "NOEVAL"):
        
        logger.debug(className + ": TMG_EVALUATIONSTAT is YES/NOEVAL/null, setting flags to True")
        mbo.setValue("TMG_PLUSMRULE", True, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        mbo.setValue("TMG_TRR", True, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    else:
        logger.debug(className + ": TMG_EVALUATIONSTAT is " + tmg_evaluation_stat + ", setting flags to False")
        mbo.setValue("TMG_PLUSMRULE", False, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        mbo.setValue("TMG_TRR", False, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)


def update_location_changedate():
    # Updates parent location's changedate to trigger integration events.
    #
    # Behavior depends on calling application:
    # - SPIND app: Update changedate via TMG_SILOCSTOLOCS relationship
    # - Other apps: Update changedate via LOCATIONS table lookup
    logger.debug(className + ": Updating location changedate")
    
    owner_app = mbo.getOwner().getThisMboSet().getApp()
    
    if owner_app is not None and owner_app.upper() == "SPIND":
        # Called from SPIND application - use direct relationship
        logger.debug(className + ": Called from SPIND app, updating via TMG_SILOCSTOLOCS")
        
        plus_loc_mbo_set = mbo.getMboSet("TMG_SILOCSTOLOCS")
        if not plus_loc_mbo_set.isEmpty():
            plus_loc_mbo = plus_loc_mbo_set.getMbo(0)
            current_date = MXServer.getMXServer().getDate()
            plus_loc_mbo.setValue("changedate", current_date, 
                                 MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            logger.debug(className + ": Updated location changedate via SPIND relationship")
    else:
        # Called from other application - lookup location
        logger.debug(className + ": Called from other app, updating via LOCATIONS lookup")
        
        sp_ind_loc = mbo.getMboValue("TMG_LOCATION").getMbo()
        if sp_ind_loc is None:
            logger.debug(className + ": No location found, skipping changedate update")
            return
        
        loc = sp_ind_loc.getString("TMG_LOCATION")
        
        # Build SQL format for location lookup
        loc_where = "LOCATION = :1"
        loc_sql_format = SqlFormat(sp_ind_loc, loc_where)
        loc_sql_format.setObject(1, "LOCATIONS", "LOCATION", loc)
        
        # Get location MboSet
        loc_mbo_set = sp_ind_loc.getMboSet("LOCATIONS", "LOCATIONS", loc_sql_format.format())
        
        if not loc_mbo_set.isEmpty():
            loc_mbo = loc_mbo_set.getMbo(0)
            loc_mbo.save()
            logger.debug(className + ": Saved location to trigger changedate update")
        
        loc_mbo_set.close()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing special indicator location save")
    
    # Set evaluation status flags
    set_evaluation_flags()
    
    # Update parent location changedate for integration events
    update_location_changedate()
    
    logger.debug(className + ": Special indicator location save completed")

except Exception as e:
    logger.error(className + ": Error during special indicator location save", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SPECIALINDLOCS.OBJ.SAVE",
    "description": "TMG_SPECIALINDLOCS beforeSave - Set evaluation flags and update location changedate (TR012297/TR018515/ALM 1415)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SPECIALINDLOCS_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set TMG_PLUSMRULE/TMG_TRR flags based on evaluation status and trigger location integration",
            "objectName": "TMG_SPECIALINDLOCS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
