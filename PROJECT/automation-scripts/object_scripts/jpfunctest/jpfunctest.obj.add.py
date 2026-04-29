################################################################################
# Script: jpfunctest.obj.add.py
# Object Launch Point - ADD
#
# Launch Point: JPFUNCTEST.OBJ.ADD
# Object: TMG_JPFUNCTEST
#
# Author: Converted from Java MBO TMG_JPFuncTest
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-04  Automation                  Converted from TMG_JPFuncTest.java add() method
#                                         ALM 2086: Job plan functional test setup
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
#   Initialize TMG_JPFuncTest record when added to a job plan. Sets default values
#   from parent job plan including jpnum, pluscjprevnum, orgid, and siteid.
#   Notifies parent job plan that a component was added.
#
# BUSINESS REQUIREMENTS (ALM 2086):
#   - Copy job plan number and revision number to functional test
#   - Copy organization and site from parent job plan
#   - Maintain parent-child relationship with job plan
#
# CONVERTED FROM: tmg.app.jobplan.TMG_JPFuncTest.add()
#   Original: Java MBO add() method
#   ALM: 2086
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.jobplan")
className = "jpfunctest.obj.add"

def initialize_functional_test():
    # Initialize functional test record with values from parent job plan.
    # Sets jpnum, pluscjprevnum, orgid, and siteid from the parent JobPlan.
    try:
        # Get the parent job plan from the MboSet
        func_test_set = mbo.getThisMboSet()
        jp_owner = None
        
        # Access jpOwner from the set (similar to Java's getJpOwner())
        if hasattr(func_test_set, 'jpOwner'):
            jp_owner = func_test_set.jpOwner
        
        if jp_owner is None:
            # Throw error if no parent job plan exists
            raise MXApplicationException("jobplan", "needjptomodify")
        
        # Set job plan revision number
        if not jp_owner.isNull("pluscrevnum"):
            mbo.setValue("pluscjprevnum", jp_owner.getString("pluscrevnum"), 
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set job plan number
        if not jp_owner.isNull("jpnum"):
            mbo.setValue("tmg_jpnum", jp_owner.getString("jpnum"), 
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
        
        logger.debug(className + ": Initialized functional test for JP: " + 
                    jp_owner.getString("jpnum"))
        
    except MXApplicationException as e:
        logger.error(className + ": Job plan not found for functional test")
        raise
    except Exception as e:
        logger.error(className + ": Error initializing functional test", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_functional_test()
    
except Exception as e:
    # Log error and re-raise to ensure Maximo marks script execution as failed
    logger.error(className + ": Script execution failed", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "JPFUNCTEST.OBJ.ADD",
    "description": "Initialize job plan functional test on add - ALM 2086",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "JPFUNCTEST_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize functional test when added to job plan",
            "objectName": "TMG_JPFUNCTEST",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
