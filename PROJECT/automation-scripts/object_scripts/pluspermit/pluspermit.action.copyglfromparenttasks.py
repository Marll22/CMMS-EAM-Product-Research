################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: PLUSPERMIT.ACTION.COPYGLFROMPARENTTASKS
# Object: PLUSPERMIT
#
# Author: Converted from Java MBO TMG_PlusPermit
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusPermit.java
#                                         copyGLFromParentToAllTask() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Plus Permits / Financial Management
#
################################################################################
#
# DESCRIPTION:
#   Copy GL account from parent permit to all tasks.
#   Distributes GL account from parent permit to current permit and all child tasks.
#
# BUSINESS REQUIREMENTS (ALM 3658):
#   - Check if permit has a parent permit (PLUSPERMIT field)
#   - Copy parent PLUSGGLACCOUNT to current permit
#   - Distribute GL account to all tasks (PLUSPERMITTASK)
#   - Update each task with parent GL account
#
# CONVERTED FROM: tmg.app.plusg.TMG_PlusPermit.copyGLFromParentToAllTask()
#   Original: Java MBO method for GL account distribution
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util import MXException
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PLUSPERMIT")
className = "pluspermit.action.copyglfromparenttasks"


def copy_gl_from_parent_to_all_tasks():
    # Copy GL account from parent permit to current permit and all tasks.
    # Distributes parent GL account to permit and all child tasks.
    
    try:
        logger.debug(className + ": Copying GL account from parent permit to all tasks")
        
        # Check if this permit has a parent
        parent_permit_num = mbo.getString("PLUSPERMIT")
        if not parent_permit_num:
            # No parent permit specified
            logger.warn(className + ": No parent permit specified for GL copy")
            raise MXException("plusg", "noparentpermit")
        
        # Get the parent permit mboset
        parent_set = mbo.getMboSet("PARENT_PLUSPERMIT")
        if parent_set is None or parent_set.isEmpty():
            # Parent permit does not exist
            params = [parent_permit_num]
            raise MXException("plusg", "parentpermitnotfound", params)
        
        # Get the parent permit mbo
        parent_mbo = parent_set.getMbo(0)
        if parent_mbo is None:
            params = [parent_permit_num]
            raise MXException("plusg", "parentpermitnotfound", params)
        
        # Get GL account from parent
        parent_gl_account = parent_mbo.getString("PLUSGGLACCOUNT")
        if not parent_gl_account:
            # Parent has no GL account to copy
            logger.warn(className + ": Parent permit has no GL account")
            raise MXException("plusg", "parentnoglaccount")
        
        # Copy GL account to current permit first
        mbo.setValue("PLUSGGLACCOUNT", parent_gl_account, 
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        logger.debug(className + ": GL account copied to permit: " + str(parent_gl_account))
        
        # Now copy to all tasks
        task_set = mbo.getMboSet("PLUSPERMITTASK")
        if task_set is None or task_set.isEmpty():
            # No tasks to update
            logger.info(className + ": No tasks found to copy GL account")
            params = [parent_gl_account]
            mbo.getThisMboSet().getWarningList().addWarning(
                mbo.getWarning("plusg", "glcopiednotasks", params))
        else:
            # Update each task with parent GL account
            task_count = 0
            for i in range(task_set.count()):
                task_mbo = task_set.getMbo(i)
                if task_mbo:
                    task_mbo.setValue("PLUSGGLACCOUNT", parent_gl_account, 
                                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    task_count = task_count + 1
            
            logger.debug(className + ": GL account copied to " + str(task_count) + " tasks")
            
            # Show confirmation message to user
            params = [parent_gl_account, str(task_count)]
            mbo.getThisMboSet().getWarningList().addWarning(
                mbo.getWarning("plusg", "glcopiedtoalltasks", params))
        
    except MXException as mx_ex:
        logger.error(className + ": MXException - " + str(mx_ex))
        raise
    except Exception as ex:
        logger.error(className + ": Unexpected error - " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

copy_gl_from_parent_to_all_tasks()

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "PLUSPERMIT.ACTION.COPYGLFROMPARENTTASKS",
    "description": "Copy GL account from parent permit to all tasks (ALM 3658)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSPERMIT_ACTION_COPYGLFROMPARENTTASKS",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom action to copy GL from parent to permit and all tasks",
            "objectName": "PLUSPERMIT"
        }
    ]
}
