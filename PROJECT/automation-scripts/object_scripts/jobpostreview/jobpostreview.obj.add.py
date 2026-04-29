################################################################################
# Script: jobpostreview.obj.add.py
# Object: JOBPOSTREVIEW
# Launch Point: JOBPOSTREVIEW.OBJ.ADD
#
# Author: Converted from Java TMG_JobPostReview.add()
# Date: 2025-12-05
#
# DESCRIPTION:
#   Initialize post-review record with values from parent job plan
#
# CONVERTED FROM: TMG_JobPostReview.add()
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.application.jobplan")
className = "jobpostreview.obj.add"

post_review_set = mbo.getThisMboSet()
jp_owner = post_review_set.jpOwner if hasattr(post_review_set, 'jpOwner') else None

if jp_owner is None:
    raise MXApplicationException("jobplan", "needjptomodify")

if not jp_owner.isNull("pluscrevnum"):
    mbo.setValue("pluscjprevnum", jp_owner.getString("pluscrevnum"), 
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)

if not jp_owner.isNull("jpnum"):
    mbo.setValue("jpnum", jp_owner.getString("jpnum"), 
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)

if not jp_owner.isNull("orgid"):
    mbo.setValue("orgid", jp_owner.getString("orgid"), MboConstants.NOACCESSCHECK)

if not jp_owner.isNull("siteid"):
    mbo.setValue("siteid", jp_owner.getString("siteid"), MboConstants.NOACCESSCHECK)

jp_owner.componentAdded()

try:
    initialize_post_review()
    
except Exception as e:
    # Log error and re-raise to ensure Maximo marks script execution as failed
    logger.error(className + ": Script execution failed", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "JOBPOSTREVIEW.OBJ.ADD",
    "description": "Initialize job plan post-review on add",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "JOBPOSTREVIEW_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize post-review when added to job plan",
            "objectName": "TMG_JOBPOSTREVIEW",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
