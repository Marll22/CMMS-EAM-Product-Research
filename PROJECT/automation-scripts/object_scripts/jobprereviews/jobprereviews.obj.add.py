################################################################################
# Script: jobprereviews.obj.add.py
# Object Launch Point - ADD
#
# Launch Point: JOBPREREVIEWS.OBJ.ADD
# Object: TMG_JOBPREREVIEWS
#
# Author: Converted from Java MBO TMG_JobPreReviews
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-04  Automation                  Converted from TMG_JobPreReviews.java add()
#                                         ALM 2086: Job plan pre-review setup
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Good
# - Business Area: Job Plan/Asset Management
#
################################################################################
#
# DESCRIPTION:
#   Initialize TMG_JobPreReviews record when added to a job plan. Sets default
#   values from parent job plan including jpnum, pluscjprevnum, orgid, and siteid.
#   Notifies parent job plan that a component was added.
#
# BUSINESS REQUIREMENTS (ALM 2086):
#   - Copy job plan number and revision number to pre-review
#   - Copy organization and site from parent job plan
#   - Maintain parent-child relationship with job plan
#
# CONVERTED FROM: tmg.app.jobplan.TMG_JobPreReviews.add()
#   Original: Java MBO add() method
#   ALM: 2086
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.jobplan")
className = "jobprereviews.obj.add"

def initialize_pre_review():
    # Initialize pre-review record with values from parent job plan.
    # Sets jpnum, pluscjprevnum, orgid, and siteid from the parent JobPlan.
    try:
        # Get the parent job plan from the MboSet
        pre_review_set = mbo.getThisMboSet()
        jp_owner = None
        
        # Access jpOwner from the set (similar to Java's getJpOwner())
        if hasattr(pre_review_set, 'jpOwner'):
            jp_owner = pre_review_set.jpOwner
        
        if jp_owner is None:
            # Throw error if no parent job plan exists
            raise MXApplicationException("jobplan", "needjptomodify")
        
        # Set job plan revision number
        if not jp_owner.isNull("pluscrevnum"):
            mbo.setValue("pluscjprevnum", jp_owner.getString("pluscrevnum"), 
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set job plan number
        if not jp_owner.isNull("jpnum"):
            mbo.setValue("jpnum", jp_owner.getString("jpnum"), 
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set organization
        if not jp_owner.isNull("orgid"):
            mbo.setValue("orgid", jp_owner.getString("orgid"), 
                        MboConstants.NOACCESSCHECK)
        
        # Set site
        if not jp_owner.isNull("siteid"):
            mbo.setValue("siteid", jp_owner.getString("siteid"), 
                        MboConstants.NOACCESSCHECK)
        
        # Notify parent job plan that a component was added
        jp_owner.componentAdded()
        
        logger.debug(className + ": Initialized pre-review for JP: " + 
                    jp_owner.getString("jpnum"))
        
    except MXApplicationException as e:
        logger.error(className + ": Job plan not found for pre-review")
        raise
    except Exception as e:
        logger.error(className + ": Error initializing pre-review", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_pre_review()
    
except Exception as e:
    # Log error and re-raise to ensure Maximo marks script execution as failed
    logger.error(className + ": Script execution failed", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "JOBPREREVIEWS.OBJ.ADD",
    "description": "Initialize job plan pre-review on add - ALM 2086",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "JOBPREREVIEWS_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize pre-review when added to job plan",
            "objectName": "TMG_JOBPREREVIEWS",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
