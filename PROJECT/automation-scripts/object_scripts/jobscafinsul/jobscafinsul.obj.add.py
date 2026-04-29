################################################################################
# Script:
# Object Launch Point - SAVE afterSave
#
# Launch Point: TMG_JOBSCAFINSUL.OBJ.ADD
# Object: TMG_JOBSCAFINSUL
#
# Author: Converted from Java MBO TMG_JobScafInsul
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_JobScafInsul.java add()
#                                         ALM-2086: Auto-populate job scaffolding and
#                                         insulation fields from parent job plan
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Job Plan Management
#
################################################################################
#
# DESCRIPTION:
#   Automatically populates job scaffolding and insulation record fields from the
#   parent job plan when a new record is added. Sets revision number, job plan
#   number, org, and site from the parent, and notifies the job plan that a
#   component was added.
#
# BUSINESS REQUIREMENTS (ALM-2086: Job Plan Scaffolding/Insulation Module):
#   - Auto-populate pluscjprevnum from parent job plan revision number
#   - Auto-populate jpnum from parent job plan number
#   - Copy orgid from parent job plan if not null
#   - Copy siteid from parent job plan if not null
#   - Notify parent job plan that a component was added
#   - Validate parent job plan exists before adding scaffolding/insulation record
#
# CONVERTED FROM: tmg.app.jobplan.TMG_JobScafInsul.add()
#   Original: Java MBO add() method
#   ALM: 2086 - Job Plan Scaffolding and Insulation Module
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.application.TMG_JOBSCAFINSUL")
className = "jobscafinsul.obj.add"

# Helper function to get parent job plan owner
# 
# Args:
#     mbo: The TMG_JOBSCAFINSUL Mbo being processed
#     
# Returns:
#     MboRemote: The parent JobPlan Mbo
#     
# Raises:
#     MXApplicationException: When parent job plan is not found
def get_jp_owner(mbo):
    # Get the MboSet containing this record
    mbo_set = mbo.getThisMboSet()
    
    # Access the jpOwner property from the MboSet
    # This is set by TMG_JobScafInsulSet when the set is created
    jp_owner = getattr(mbo_set, 'jpOwner', None)
    
    if jp_owner is None:
        logger.error(className + ": No parent job plan found for TMG_JOBSCAFINSUL record")
        raise MXApplicationException("jobplan", "needjptomodify")
    
    return jp_owner

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Get the parent job plan
    jp_owner = get_jp_owner(mbo)
    
    if jp_owner is not None:
        # Set job plan revision number
        # NOACCESSCHECK | NOVALIDATION_AND_NOACTION
        pluscrevnum = jp_owner.getString("pluscrevnum")
        mbo.setValue("pluscjprevnum", pluscrevnum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        logger.debug(className + ": Set pluscjprevnum to " + str(pluscrevnum))
        
        # Set job plan number
        jpnum = jp_owner.getString("jpnum")
        mbo.setValue("jpnum", jpnum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        logger.debug(className + ": Set jpnum to " + jpnum)
        
        # Copy orgid if not null
        if not jp_owner.isNull("orgid"):
            orgid = jp_owner.getString("orgid")
            mbo.setValue("orgid", orgid, MboConstants.NOACCESSCHECK)
            logger.debug(className + ": Set orgid to " + orgid)
        
        # Copy siteid if not null
        if not jp_owner.isNull("siteid"):
            siteid = jp_owner.getString("siteid")
            mbo.setValue("siteid", siteid, MboConstants.NOACCESSCHECK)
            logger.debug(className + ": Set siteid to " + siteid)
        
        # Notify parent that a component was added
        jp_owner.componentAdded()
        logger.debug(className + ": Notified parent job plan that scaffolding/insulation component was added")
    
    logger.debug(className + ": Successfully populated job scaffolding/insulation fields from parent job plan " + jpnum)
    
except MXApplicationException as e:
    logger.error(className + ": Application error populating job scaffolding/insulation fields", e)
    raise
except Exception as e:
    logger.error(className + ": Unexpected error populating job scaffolding/insulation fields", e)
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_JOBSCAFINSUL.OBJ.ADD",
    "description": "Auto-populate job scaffolding/insulation fields from parent job plan (ALM-2086: Job Plan Scaffolding/Insulation Module)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_JOBSCAFINSUL_OBJ_ADD",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Populate job scaffolding/insulation fields from parent job plan on add",
        "objectName": "TMG_JOBSCAFINSUL",
        "save": True,
        "afterSave": True,
        "add": True,
        "update": False,
        "delete": False
    }]
}
