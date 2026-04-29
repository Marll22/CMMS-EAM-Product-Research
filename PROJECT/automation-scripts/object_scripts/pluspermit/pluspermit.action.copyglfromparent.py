################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: PLUSPERMIT.ACTION.COPYGLFROMPARENT
# Object: PLUSPERMIT
#
# Author: Converted from Java MBO TMG_PlusPermit
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusPermit.java
#                                         copyGLFromParent() method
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
#   Copy GL account from parent permit to current permit.
#   Used when child permits need to inherit GL account from parent permit.
#
# BUSINESS REQUIREMENTS (ALM 3658):
#   - Check if permit has a parent permit (PLUSPERMIT field)
#   - Copy parent PLUSGGLACCOUNT to current permit
#   - Show confirmation message to user
#
# CONVERTED FROM: tmg.app.plusg.TMG_PlusPermit.copyGLFromParent()
#   Original: Java MBO method for GL account copying
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util import MXException
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PLUSPERMIT")
className = "pluspermit.action.copyglfromparent"


def copy_gl_from_parent():
    # Copy GL account from parent permit to current permit.
    
    try:
        logger.debug(className + ": Copying GL account from parent permit")
        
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
        
        # Copy GL account to current permit
        # Use NOACCESSCHECK | NOVALIDATION_AND_NOACTION to bypass validation during copy
        mbo.setValue("PLUSGGLACCOUNT", parent_gl_account, 
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        logger.debug(className + ": GL account copied from parent: " + str(parent_gl_account))
        
        # Show confirmation message to user
        params = [parent_gl_account, parent_permit_num]
        mbo.getThisMboSet().getWarningList().addWarning(
            mbo.getWarning("plusg", "glcopiedfromparent", params))
        
    except MXException as mx_ex:
        logger.error(className + ": Error copying GL from parent: " + str(mx_ex))
        raise
    except Exception as ex:
        logger.error(className + ": Unexpected error: " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

copy_gl_from_parent()

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "PLUSPERMIT.ACTION.COPYGLFROMPARENT",
    "description": "Copy GL account from parent permit to current permit (ALM 3658)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSPERMIT_ACTION_COPYGLFROMPARENT",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom action to copy GL from parent permit",
            "objectName": "PLUSPERMIT"
        }
    ]
}
