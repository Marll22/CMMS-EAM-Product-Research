################################################################################
# Script: jpfunctest.obj.duplicate.py
# Object Launch Point - DUPLICATE
#
# Launch Point: JPFUNCTEST.OBJ.DUPLICATE
# Object: TMG_JPFUNCTEST
#
# Author: Converted from Java MBO TMG_JPFuncTest
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-04  Automation                  Converted from TMG_JPFuncTest.java skipCopyField()
#                                         ALM 2086: Job plan functional test duplication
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
#   Controls which fields are copied when duplicating a job plan functional test.
#   Prevents jpnum and pluscjprevnum from being copied to ensure new functional
#   test gets proper values from the new parent job plan.
#
# BUSINESS REQUIREMENTS (ALM 2086):
#   - Skip job plan number during duplication (assigned from new parent)
#   - Skip revision number during duplication (assigned from new parent)
#   - Allow all other fields to be copied
#
# CONVERTED FROM: tmg.app.jobplan.TMG_JPFuncTest.skipCopyField()
#   Original: Java MBO skipCopyField() method
#   ALM: 2086
#
################################################################################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.jobplan")
className = "jpfunctest.obj.duplicate"

def should_skip_field():
    # Determine if the current field should be skipped during duplication.
    # Returns True for jpnum and pluscjprevnum (these come from new parent).
    # 
    # Returns:
    #     bool: True if field should be skipped, False if it should be copied
    try:
        # Get the MboValueInfo for the current field being evaluated
        # This is passed via the implicit variable
        field_name = mvi.getName().lower()
        
        # Skip jpnum and pluscjprevnum - these will be set from new parent job plan
        skip_fields = ["jpnum", "pluscjprevnum"]
        should_skip = field_name in skip_fields
        
        if should_skip:
            logger.debug(className + ": Skipping field during duplicate: " + field_name)
        
        return should_skip
        
    except Exception as e:
        logger.error(className + ": Error checking skip field", e)
        # Default to not skipping if error occurs
        return False


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Set the script return value to control field copy behavior
    scriptReturn = should_skip_field()
    
except Exception as e:
    # Log error and default to not skipping
    logger.error(className + ": Script execution failed", e)
    scriptReturn = False


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "JPFUNCTEST.OBJ.DUPLICATE",
    "description": "Skip jpnum and pluscjprevnum during functional test duplication - ALM 2086",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "JPFUNCTEST_OBJ_DUPLICATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Skip key fields when duplicating functional test",
            "objectName": "TMG_JPFUNCTEST",
            "duplicate": True
        }
    ]
}
