################
# Script: Timesheet Line Lab Task ID Field Action Handler
# Object/Field: TMG_TSLINELAB.TMG_TASKID
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_taskid.action.py
#
# Conversion: Converted from TMG_FldTaskIdLab.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldTaskIdLab.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Populate GL account and WO description when task ID is null
#
# Business Logic:
# - Extends MboValueAdapter for TMG_TASKID field
# - ACTION: When TMG_TASKID is null, populates fields from work order
#   * If TMG_TASKID is null:
#     - Queries WORKORDER by TMG_REFWO (reference work order) and SITEID
#     - Retrieves GLACCOUNT from work order
#     - Retrieves DESCRIPTION from work order
#     - Sets TMG_GLDEBITACCT to work order's GL account
#     - Sets TMG_WODESC to work order's description
#   * Provides default GL account and description when no task specified
#   * Uses work order level information for accounting
#
# PWC Recommendation:
# - Complexity: Simple (131 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), GL account defaulting
#
# Launch Points: 1
# - SCTASKID_LAB_ACTION (TMG_TSLINELAB.TMG_TASKID, ACTION event)
#
# Dependencies: 
# - WORKORDER table (work orders for GL account lookup)
# - TMG_TSLINELAB table (timesheet line labor records)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_taskid.action")

try:
    # Get current line labor MBO
    taskid_mbv = getMboValue()
    
    # If task ID is null, populate GL account and description from work order
    if taskid_mbv.isNull():
        ts_line_mbo = mbo
        
        # Query work order
        where_clause = "wonum = :1 and SITEID = :2"
        sqlf = SqlFormat(ts_line_mbo, where_clause)
        sqlf.setObject(1, "WORKORDER", "wonum", ts_line_mbo.getString("tmg_refwo"))
        sqlf.setObject(2, "WORKORDER", "SITEID", ts_line_mbo.getString("siteid"))
        
        wo_set = ts_line_mbo.getMboSet("WORKORDER", "WORKORDER", sqlf.format())
        
        try:
            if not wo_set.isEmpty():
                wo_mbo = wo_set.getMbo(0)
                
                # Get GL account and WO description
                glacct = wo_mbo.getString("GLACCOUNT")
                wo_desc = wo_mbo.getString("DESCRIPTION")
                
                # Set fields
                getMboValue("TMG_GLDEBITACCT").setValue(glacct)
                getMboValue("TMG_WODESC").setValue(wo_desc)
                
                logger.info("Populated GL account and description from WO: " + 
                          ts_line_mbo.getString("tmg_refwo"))
            else:
                logger.warn("No work order found for: " + ts_line_mbo.getString("tmg_refwo"))
        finally:
            wo_set.close()
    else:
        logger.debug("TMG_TASKID has value, skipping WO lookup")
    
except Exception as e:
    logger.error("Error in task ID action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_taskid.action",
    "description": "Task ID Action - Populate GL account and description from work order when null",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCTASKID_LAB_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_TASKID",
            "description": "Default GL account and WO description from work order when task ID is null",
            "runAction": True
        }
    ]
}
