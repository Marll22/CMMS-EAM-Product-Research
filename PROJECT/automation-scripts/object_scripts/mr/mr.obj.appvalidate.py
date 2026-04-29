################################################################################
# Script:
# Object Launch Point - APPVALIDATE (Application Validation)
#
# Launch Point: MR.OBJ.APPVALIDATE
# Object: MR
#
# Author: Converted from Java MBO TMG_MR
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_MR.java appValidate/enforceMRLineGLAccountCompleteness
#                                         TR22218: GL account validation
#                                         CC5038110-1: Skip validation for WO close status changes
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Material Requisition / Financial
#
################################################################################
#
# DESCRIPTION:
#   Validates MR before save by checking that all MRLINE GL debit accounts are
#   fully qualified (no placeholder characters). Enforces financial data integrity.
#
# BUSINESS REQUIREMENTS (TR22218):
#   - Verify all MRLINE GLDEBITACCT fields are fully qualified
#   - Check for placeholder character (MAXVARS.GLQUESTION) in GL accounts
#   - Build user-friendly error message with line numbers
#   - Skip validation for WO close status changes (CC5038110-1)
#
# BUSINESS REQUIREMENTS (CC5038110-1):
#   - Skip GL validation when Work Order status changes:
#     * APPR → CLOSE
#     * INPRG → CLOSE
#     * SCHED → CLOSE
#     * COMP → CLOSE
#     * WKCOMP → CLOSE
#   - Only applies to PLUSWOTR, WOTRACK, and PLUSVWO applications
#
# CONVERTED FROM: tmg.app.mr.TMG_MR.enforceMRLineGLAccountCompleteness()
#   Original: Java MBO appValidate() and enforceMRLineGLAccountCompleteness() methods
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.MR")
className = "mr.obj.appvalidate"


def enforce_mrline_gl_account_completeness():
    # Validate that all MR Line GL debit accounts are fully qualified.
    #
    # Checks each MRLINE GLDEBITACCT for placeholder characters that indicate
    # incomplete GL account segments. Builds comprehensive error message with
    # all affected line numbers.
    #
    # Business Rules:
    # - GL debit accounts cannot contain placeholder character (from MAXVARS.GLQUESTION)
    # - Error message lists all line numbers with incomplete accounts
    # - Skip validation for WO close status changes per CC5038110-1
    #
    # Raises:
    #   MXApplicationException: If placeholder found in any GL account
    
    logger.debug(className + ": Validating MR Line GL account completeness")
    
    mrline_set = None
    mxae = None
    line_numbers = []
    
    try:
        # Get all MR lines
        mrline_set = mbo.getMboSet("MRLINE")
        
        # Get placeholder character from MAXVARS
        maxvars_service = MXServer.getMXServer().lookup("MAXVARS")
        place_holder = None
        
        if maxvars_service is not None:
            place_holder = maxvars_service.getString("GLQUESTION", None)
        
        # Validate placeholder is configured
        if place_holder is None or place_holder.strip() == "":
            raise MXApplicationException("financial", "TMG_PlaceHolderNotSpecified")
        
        # Iterate through all MR lines
        mrline = mrline_set.moveFirst()
        while mrline is not None:
            gldebitacct = mrline.getString("GLDEBITACCT")
            
            # Check if GL account contains placeholder
            if gldebitacct is not None and place_holder in gldebitacct:
                line_numbers.append(mrline.getString("MRLINENUM"))
            
            mrline = mrline_set.moveNext()
        
        # Build error message if issues found
        if len(line_numbers) > 0:
            # Build comma/and separated list of line numbers
            if len(line_numbers) == 1:
                line_list = str(line_numbers[0])
            elif len(line_numbers) == 2:
                line_list = str(line_numbers[0]) + " and " + str(line_numbers[1])
            else:
                # Multiple lines: "1, 2, 3, and 4"
                line_list = ""
                for i in range(len(line_numbers)):
                    line_list += str(line_numbers[i])
                    
                    if i < len(line_numbers) - 2:
                        line_list += ", "
                    elif i == len(line_numbers) - 2:
                        line_list += ", and "
            
            # Create exception with line numbers parameter
            params = [line_list]
            mxae = MXApplicationException("financial", "TMG_MR_PlaceHolderNotAllowed", params)
        
        # Check if we should skip validation per CC5038110-1
        if mxae is not None:
            app = mbo.getThisMboSet().getApp()
            
            if app is not None and app != "":
                # Check if this is a work order application
                if app.upper() in ["PLUSWOTR", "WOTRACK", "PLUSVWO"]:
                    # Get current status
                    translator = mbo.getTranslator()
                    status_value = mbo.getMboValue("STATUS").getCurrentValue()
                    
                    if status_value is not None:
                        user_status = translator.toInternalString("WOSTATUS", str(status_value))
                        
                        # Skip validation if closing or cancelling work order
                        if user_status.upper() in ["CLOSE", "CAN"]:
                            logger.debug(className + ": Skipping GL validation for WO status: " + user_status)
                            mxae = None
        
        # Throw exception if validation failed
        if mxae is not None:
            logger.warn(className + ": GL account validation failed for lines: " + line_list)
            raise mxae
        
        logger.debug(className + ": GL account validation passed")
    
    finally:
        # Always close MboSet
        if mrline_set is not None:
            mrline_set.close()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    enforce_mrline_gl_account_completeness()
    
except MXApplicationException as mxe:
    # Re-raise Maximo application exceptions
    logger.error(className + ": Validation failed", mxe)
    raise

except Exception as e:
    # Log and re-raise unexpected errors
    logger.error(className + ": Error validating MR", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.OBJ.APPVALIDATE",
    "description": "MR application validation - GL account completeness check (TR22218, CC5038110-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_OBJ_APPVALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate MR Line GL accounts are fully qualified",
            "objectName": "MR",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
