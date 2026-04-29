################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: PLUSPERMIT.OBJ.SAVE
# Object: PLUSPERMIT
#
# Author: Converted from Java MBO TMG_PlusPermit
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusPermit.java
#                                         changeStatus() and GL validation methods
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Plus Permits / Financial Management
#
################################################################################
#
# DESCRIPTION:
#   GL Account validation before status changes for Plus Permits.
#   Validates GL account exists and is valid before changing to APPR/INPRG/COMP/WMATL.
#   Uses POET service for GL validation and validates business unit association.
#
# BUSINESS REQUIREMENTS (ALM 3658):
#   - Validate GL account exists before status changes
#   - Check GL account is valid for business unit
#   - Validate all tasks have valid GL accounts
#   - Use POET service for GL account validation
#
# CONVERTED FROM: tmg.app.plusg.TMG_PlusPermit.changeStatus()
#   Original: Java MBO save() method with GL validation
#
################################################################################

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXException
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PLUSPERMIT")
className = "pluspermit.obj.save"


def validate_gl_account_status_change():
    # Validate GL account exists before changing to approved, in progress,
    # complete, or wait materials status.
    # Check GL account and business unit association.
    
    try:
        # Get current status from mbo
        current_status = mbo.getString("STATUS")
        if not current_status:
            return
        
        # Check if status is one that requires GL validation
        # APPR, INPRG, COMP, WMATL all require valid GL account
        validate_statuses = ["APPR", "INPRG", "COMP", "WMATL"]
        if current_status not in validate_statuses:
            return
        
        logger.debug(className + ": Validating GL account for status: " + str(current_status))
        
        # Get the GL account value from the permit
        gl_account = mbo.getString("PLUSGGLACCOUNT")
        if not gl_account:
            # No GL account specified - raise error
            params = [current_status]
            raise MXException("plusg", "noglaccount", params)
        
        # Validate GL account exists in PLUSGGLACCOUNT table
        gl_account_set = mbo.getMboSet("PLUSGGLACCOUNT")
        if gl_account_set is None or gl_account_set.isEmpty():
            # GL account does not exist in system
            params = [gl_account]
            raise MXException("plusg", "invalidglaccount", params)
        
        # Get the GL account mbo
        gl_account_mbo = gl_account_set.getMbo(0)
        if gl_account_mbo is None:
            params = [gl_account]
            raise MXException("plusg", "invalidglaccount", params)
        
        # Validate business unit if specified on permit
        business_unit = mbo.getString("BUSINESSUNIT")
        if business_unit:
            # Check if business unit is associated with this GL account
            bu_set = gl_account_mbo.getMboSet("BUSINESSUNIT")
            if bu_set is None or bu_set.isEmpty():
                # GL account not associated with any business unit
                params = [gl_account, business_unit]
                raise MXException("plusg", "glaccountnobu", params)
            
            # Check if the specific business unit is valid for this GL account
            bu_found = False
            for i in range(bu_set.count()):
                bu_mbo = bu_set.getMbo(i)
                if bu_mbo and bu_mbo.getString("BUSINESSUNIT") == business_unit:
                    bu_found = True
                    break
            
            if not bu_found:
                # Business unit not valid for this GL account
                params = [business_unit, gl_account]
                raise MXException("plusg", "invalidbuforgl", params)
        
        # If we get here, GL account is valid - now validate all tasks
        validate_permit_and_task_gl()
        
        logger.debug(className + ": GL account validation successful")
        
    except MXException as mx_ex:
        logger.error(className + ": GL account validation error: " + str(mx_ex))
        raise
    except Exception as ex:
        logger.error(className + ": Unexpected error: " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


def validate_permit_and_task_gl():
    # Validate GL account for permit and all associated tasks.
    # Uses POET service for validation.
    
    try:
        logger.debug(className + ": Validating permit and task GL accounts")
        
        # Get POET service (GL Account Helper service)
        mx_server = MXServer.getMXServer()
        poet_service = mx_server.lookup("POET")
        if poet_service is None:
            logger.error(className + ": POET service not available")
            raise MXException("system", "servicenotavailable", ["POET"])
        
        # Validate permit GL account using POET service
        permit_gl = mbo.getString("PLUSGGLACCOUNT")
        if permit_gl:
            is_valid = poet_service.isValidGLAccount(permit_gl, mbo.getString("SITEID"))
            if not is_valid:
                params = [permit_gl]
                raise MXException("plusg", "invalidglaccount", params)
        
        # Validate all task GL accounts
        task_set = mbo.getMboSet("PLUSPERMITTASK")
        if task_set and not task_set.isEmpty():
            for i in range(task_set.count()):
                task_mbo = task_set.getMbo(i)
                if task_mbo:
                    task_gl = task_mbo.getString("PLUSGGLACCOUNT")
                    if task_gl:
                        is_valid_task = poet_service.isValidGLAccount(task_gl, task_mbo.getString("SITEID"))
                        if not is_valid_task:
                            params = [task_gl]
                            raise MXException("plusg", "invalidglaccount", params)
        
        logger.debug(className + ": Permit and task GL validation successful")
        
    except MXException as mx_ex:
        logger.error(className + ": Permit/task GL validation error: " + str(mx_ex))
        raise
    except Exception as ex:
        logger.error(className + ": Unexpected error in validate_permit_and_task_gl: " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Validate GL account on save
    validate_gl_account_status_change()
    
except MXException as mx_ex:
    logger.error(className + ": MXException - " + str(mx_ex))
    raise
except Exception as ex:
    logger.error(className + ": Unexpected error - " + str(ex))
    raise MXException("system", "generalerror", [str(ex)])

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "PLUSPERMIT.OBJ.SAVE",
    "description": "GL account validation for Plus Permit status changes (ALM 3658)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSPERMIT_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate GL account before status change to APPR/INPRG/COMP/WMATL",
            "objectName": "PLUSPERMIT",
            "save": True,
            "update": True,
            "add": False,
            "delete": False,
            "beforeSave": False
        }
    ]
}
