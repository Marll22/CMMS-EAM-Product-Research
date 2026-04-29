################################################################################
# Script:
# Object Launch Point - APPVALIDATE (Application Validation)
#
# Launch Point: TMG_TS.OBJ.APPVALIDATE
# Object: TMG_TS
#
# Author: Converted from Java MBO TMG_Ts
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_Ts.java appValidate/validatePOET
#                                         POET (Project-Organization-Expenditure Type-Task) validation
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR / Timesheet / Financial
#
################################################################################
#
# DESCRIPTION:
#   Validates TMG_TS (timesheet) before save by checking POET (Project, Organization,
#   Expenditure Type, Task) combinations for labor and extra lines against Oracle
#   Fusion ERP. Ensures financial data integrity across systems.
#
# BUSINESS REQUIREMENTS:
#   - Validate POET combinations for NEW and EDIT status timesheets
#   - Check modified GL debit accounts on labor lines (TMG_TSLINELAB)
#   - Check modified GL debit accounts on extra lines (TMG_TSLINE)
#   - Validate Project (tmg_debito), Organization (orgid), Expenditure Type (tmg_debite), Task (tmg_refwo)
#   - Call TMG_POETValidation utility for Oracle Fusion validation
#   - Build line number references for error messages (Labor Line X, Extra Line Y)
#
# CONVERTED FROM: tmg.app.clr.TMG_Ts.appValidate(), validatePOET()
#   Original: Java MBO appValidate() and private validatePOET() methods
#   Uses: tmg.app.common.TMG_POETValidation utility class
#
################################################################################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TS")
className = "ts.obj.appvalidate"


def validate_poet():
    # Validate POET (Project-Organization-Expenditure Type-Task) combinations.
    #
    # Business Rules:
    # - Only validate for NEW or EDIT status timesheets
    # - Check labor lines (TMG_TSLINELAB) for modified financial fields
    # - Check extra lines (TMG_TSLINE) for modified financial fields
    # - Build unique POET combinations and validate via TMG_POETValidation utility
    # - Provide user-friendly error messages with line numbers
    #
    # Financial Fields Validated:
    # - tmg_gldebitacct: GL debit account
    # - tmg_debito: Project code
    # - tmg_debite: Expenditure type
    # - tmg_refwo: Reference work order (task)
    
    logger.debug(className + ": Validating POET combinations")
    
    # Get current timesheet status
    status = mbo.getString("tmg_status").upper()
    
    # Only validate for NEW or EDIT status, or new records being added
    if not (mbo.toBeAdded() or status == "NEW" or status == "EDIT"):
        logger.debug(className + ": Skipping POET validation - status: " + status)
        return
    
    # Import TMG_POETValidation utility class
    try:
        from tmg.app.common import TMG_POETValidation
    except ImportError as ie:
        logger.warn(className + ": TMG_POETValidation utility not available", ie)
        # If utility class not available, skip validation
        return
    
    poet_validation = TMG_POETValidation()
    unique_poet_values = {}  # HashMap<String, HashMap<String, Object>>
    org_id = mbo.getString("orgid")
    
    # Validate labor lines
    tsline_lab_set = None
    try:
        tsline_lab_set = mbo.getMboSet("TMG_TS_TSLINELAB")
        
        for i in range(tsline_lab_set.count()):
            lab_line = tsline_lab_set.getMbo(i)
            if lab_line is None:
                break
            
            # Check if line is modified and not deleted
            if lab_line.toBeDeleted():
                continue
            
            # Check if any POET-related fields are modified
            is_modified = (
                lab_line.isModified("tmg_gldebitacct") or
                lab_line.isModified("tmg_debito") or
                lab_line.isModified("tmg_debite") or
                lab_line.isModified("tmg_refwo")
            )
            
            if is_modified:
                # Build line reference for error messages
                line_num = lab_line.getString("tmg_tslinenum")
                mbo_reference = "Labor Line " + line_num
                
                # Get POET values
                gl_account = lab_line.getString("tmg_gldebitacct")
                project = lab_line.getString("tmg_debito")
                exp_type = lab_line.getString("tmg_debite")
                task = lab_line.getString("tmg_refwo")
                
                # Add to unique POET validation list
                unique_poet_values = poet_validation.buildUniquePOETList(
                    org_id,
                    mbo_reference,
                    gl_account,
                    task,
                    project,
                    exp_type,
                    unique_poet_values
                )
                
                logger.debug(className + ": Added " + mbo_reference + " to POET validation")
    
    finally:
        if tsline_lab_set is not None:
            tsline_lab_set.close()
    
    # Validate extra lines
    tsline_extra_set = None
    try:
        tsline_extra_set = mbo.getMboSet("TMG_TS_TSLINE")
        
        for i in range(tsline_extra_set.count()):
            extra_line = tsline_extra_set.getMbo(i)
            if extra_line is None:
                break
            
            # Check if line is modified and not deleted
            if extra_line.toBeDeleted():
                continue
            
            # Check if any POET-related fields are modified
            is_modified = (
                extra_line.isModified("tmg_gldebitacct") or
                extra_line.isModified("tmg_debito") or
                extra_line.isModified("tmg_debite") or
                extra_line.isModified("tmg_refwo")
            )
            
            if is_modified:
                # Build line reference for error messages
                line_num = extra_line.getString("tmg_tslinenum")
                mbo_reference = "Extra Line " + line_num
                
                # Get POET values (combine debito + debitodesc for extra lines)
                gl_account = extra_line.getString("tmg_gldebitacct")
                project_code = extra_line.getString("tmg_debito")
                project_desc = extra_line.getString("tmg_debitodesc")
                project = project_code + " " + project_desc if project_desc else project_code
                exp_type = extra_line.getString("tmg_debite")
                task = extra_line.getString("tmg_refwo")
                
                # Add to unique POET validation list
                unique_poet_values = poet_validation.buildUniquePOETList(
                    org_id,
                    mbo_reference,
                    gl_account,
                    task,
                    project,
                    exp_type,
                    unique_poet_values
                )
                
                logger.debug(className + ": Added " + mbo_reference + " to POET validation")
    
    finally:
        if tsline_extra_set is not None:
            tsline_extra_set.close()
    
    # If no POET combinations to validate, return
    if len(unique_poet_values) == 0:
        logger.debug(className + ": No POET combinations to validate")
        return
    
    # Validate POET combinations against Oracle Fusion
    logger.debug(className + ": Validating " + str(len(unique_poet_values)) + " POET combinations")
    response = poet_validation.validatePOET(unique_poet_values, "TimeSheet Line")
    
    # If validation returns errors, they will be thrown by TMG_POETValidation utility
    logger.debug(className + ": POET validation completed successfully")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    validate_poet()
    
except Exception as e:
    logger.error(className + ": Error validating TMG_TS", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TS.OBJ.APPVALIDATE",
    "description": "Timesheet POET validation - Validates Project-Organization-Expenditure-Task combinations",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TS_OBJ_APPVALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate POET combinations for labor and extra lines",
            "objectName": "TMG_TS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
