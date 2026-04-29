# ============================================================================
# Script: ts.action.duplicate.py
# Object: TMG_TS
# Launch Point: Action (DUPLICATE)
# 
# Description:
# Duplicate timesheet with labor and extra lines, skipping specific fields
#
# Converted From:
# Java Class: tmg.app.clr.TMG_Ts.java
# Method: duplicate(), skipCopyField(), loadSkipFieldCopyHashSet()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TS_ACT_DUPLICATE
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: TMG_TS
#   Action: DUPLICATE
#
# Script Settings:
#   Script Name: TMG_TS.ACT.DUPLICATE
#   Language: python
#   Log Level: DEBUG
#
# Script Variables:
#   None (returns MboRemote)
#
# Usage Examples:
#   Python: new_ts = mbo.invokeAction("DUPLICATE")
#   Java:   MboRemote newTs = (MboRemote)mbo.invokeAction("DUPLICATE");
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       CC5266303-1: Duplicate timesheet functionality
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TS")
className = "ts.action.duplicate"

# Fields to skip when duplicating timesheet
SKIP_FIELDS = [
    "TMG_TSNUM",
    "TMG_CREATEDBY",
    "TMG_CREATEDDATE",
    "TMG_INVOICENUM",
    "TMG_PENDINGCOST",
    "TMG_POREMCOST",
    "TMG_POTOTALCOST",
    "TMG_STATUS",
    "TMG_STATUSDATE",
    "TMG_TOTALCOST",
    "TMG_WFAPPROVER",
    "TMG_WFASN_ORIG",
    "TMG_WFASSIGNEE",
    "TMG_WFORIGINATOR",
    "TMG_WFPROJECT",
    "TMG_BATCHFLAG",
    "TMG_LABORCODE",
    "TMG_POLINENUMEXTRA",
    "TMG_POLINENUMLAB",
    "TMG_TASKID",
    "TMG_WONUM",
    "TMG_TSERRDATE",
    "TMG_TSERR",
    "TMG_TSERR_LONGDESCRIPTION",
    "TMG_CHANGEDATE",
    "TMG_CHANGEBY",
    "TMG_HISTORYFLAG"
]


def duplicate_timesheet():
    # Duplicate timesheet with labor and extra lines.
    #
    # Business Rules (CC5266303-1):
    # - Copy timesheet record (excluding skip fields)
    # - Copy all labor lines (TMG_TSLINELAB)
    # - Copy all extra lines (TMG_TSLINE)
    # - Recalculate total cost for new timesheet
    # - Skip fields related to:
    #   * Identity (TSNUM, created by/date)
    #   * Workflow (approver, assignee, etc.)
    #   * Status (status, status date)
    #   * Calculated values (costs, line numbers)
    #   * Invoice/batch processing
    #   * Errors
    #
    # Returns:
    #   MboRemote: New duplicated timesheet record
    
    logger.debug(className + ": Duplicating timesheet")
    
    # Copy the timesheet record (Maximo handles skip fields via skipCopyField)
    new_ts_remote = mbo.copy()
    
    if new_ts_remote is None:
        raise Exception("Failed to copy timesheet")
    
    # Copy labor lines to new timesheet
    tsline_lab_set = None
    new_tsline_lab_set = None
    try:
        tsline_lab_set = mbo.getMboSet("TMG_TS_TSLINELAB")
        
        if tsline_lab_set is not None and not tsline_lab_set.isEmpty():
            new_tsline_lab_set = new_ts_remote.getMboSet("TMG_TS_TSLINELAB")
            
            if new_tsline_lab_set is not None:
                tsline_lab_set.copy(new_tsline_lab_set)
                logger.debug(className + ": Copied " + str(tsline_lab_set.count()) + " labor lines")
    
    finally:
        if tsline_lab_set is not None:
            tsline_lab_set.close()
        if new_tsline_lab_set is not None:
            new_tsline_lab_set.close()
    
    # Copy extra lines to new timesheet
    tsline_extra_set = None
    new_tsline_extra_set = None
    try:
        tsline_extra_set = mbo.getMboSet("TMG_TS_TSLINE")
        
        if tsline_extra_set is not None and not tsline_extra_set.isEmpty():
            new_tsline_extra_set = new_ts_remote.getMboSet("TMG_TS_TSLINE")
            
            if new_tsline_extra_set is not None:
                tsline_extra_set.copy(new_tsline_extra_set)
                logger.debug(className + ": Copied " + str(tsline_extra_set.count()) + " extra lines")
    
    finally:
        if tsline_extra_set is not None:
            tsline_extra_set.close()
        if new_tsline_extra_set is not None:
            new_tsline_extra_set.close()
    
    # Recalculate total cost for new timesheet
    try:
        new_ts_remote.invokeAction("CALCULATETOTALCOST")
        logger.debug(className + ": Recalculated total cost for duplicated timesheet")
    except Exception as e:
        logger.warn(className + ": Could not recalculate total cost", e)
    
    logger.debug(className + ": Timesheet duplicated successfully")
    
    return new_ts_remote


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    result = duplicate_timesheet()
    
    # Return result for action invocation
    scriptResult = result

except Exception as e:
    logger.error(className + ": Error duplicating timesheet", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TS.ACT.DUPLICATE",
    "description": "Duplicate timesheet with labor and extra lines (CC5266303-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TS_ACT_DUPLICATE",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Create copy of timesheet with all lines",
            "objectName": "TMG_TS",
            "action": "DUPLICATE"
        }
    ]
}
