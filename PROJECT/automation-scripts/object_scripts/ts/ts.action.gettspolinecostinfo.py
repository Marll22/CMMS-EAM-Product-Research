# ============================================================================
# Script: ts.action.gettspol inecostinfo.py
# Object: TMG_TS
# Launch Point: Action (GETTSPOL INECOSTINFO)
# 
# Description:
# Get cost information for each PO line used by the timesheet including
# approved charges, pending charges, and PO line details
#
# Converted From:
# Java Class: tmg.app.clr.TMG_Ts.java
# Method: getTSPOLineCostInfo()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: CLR/Timesheet/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_TS_ACT_GETTSPOL INECOSTINFO
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: TMG_TS
#   Action: GETTSPOL INECOSTINFO
#
# Script Settings:
#   Script Name: TMG_TS.ACT.GETTSPOL INECOSTINFO
#   Language: python
#   Log Level: DEBUG
#
# Script Variables:
#   None (returns ArrayList of HashMaps)
#
# Usage Examples:
#   Python: cost_info = mbo.invokeAction("GETTSPOL INECOSTINFO")
#   Java:   ArrayList costInfo = (ArrayList)mbo.invokeAction("GETTSPOL INECOSTINFO");
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       EMR 163903-48536: PO line cost information dialog
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from java.util import ArrayList, HashMap

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TS")
className = "ts.action.gettspol inecostinfo"


def get_ts_poline_cost_info():
    # Get cost information for each PO line used by the timesheet.
    #
    # Business Rules:
    # - Return cost details for each PO line referenced by timesheet
    # - Include: PO line number, type, description, line cost
    # - Calculate approved TS charges (APPR, CLOSE, INVOICED status)
    # - Calculate pending TS charges (NEW, SUBMIT status)
    # - Order results by PO line number ascending
    #
    # Returns:
    #   ArrayList of HashMap with keys:
    #     - polinenum: PO line number (Integer)
    #     - polinetype: PO line type (String)
    #     - polinedesc: PO line description (String)
    #     - polinecost: PO line cost (Double)
    #     - tscharges: Approved timesheet charges (Double)
    #     - pendingtscharges: Pending timesheet charges (Double)
    
    logger.debug(className + ": Getting PO line cost information")
    
    poline_cost_info_list = ArrayList()
    
    # Get PO lines for this timesheet
    poline_mbo_set = None
    try:
        poline_mbo_set = mbo.getMboSet("TMG_TS_POLINE")
        poline_mbo_set.setOrderBy("polinenum asc")
        
        for i in range(poline_mbo_set.count()):
            poline_mbo = poline_mbo_set.getMbo(i)
            if poline_mbo is None:
                break
            
            polinenum = poline_mbo.getInt("polinenum")
            
            # Get approved TS charges for this PO line
            tmg_tsline_set = None
            ts_charges = 0.0
            try:
                ts_where = ("tmg_ponum = :ponum and tmg_polinenum = :polinenum and siteid = :siteid " +
                           "and exists ( select 'x' from tmg_Ts where orgid = tmg_Tsline.orgid and " +
                           "siteid = tmg_tsline.siteid and tmg_tsnum = tmg_tsline.tmg_tsnum and " +
                           "tmg_status in (select value from synonymdomain where domainid='TMG_TSSTATUS' " +
                           "and maxvalue in('APPR','CLOSE','INVOICED')))")
                
                tmg_tsline_set = poline_mbo.getMboSet("$tsChargeslines", "tmg_tsline", ts_where)
                
                if tmg_tsline_set is not None:
                    ts_charges = tmg_tsline_set.sum("tmg_linecost")
            
            finally:
                if tmg_tsline_set is not None:
                    tmg_tsline_set.close()
            
            # Get pending TS charges for this PO line
            tmg_tsline_pending_set = None
            pending_ts_charges = 0.0
            try:
                pending_where = ("tmg_ponum = :ponum and tmg_polinenum = :polinenum and siteid = :siteid " +
                                "and exists ( select 'x' from tmg_Ts where orgid = tmg_Tsline.orgid and " +
                                "siteid = tmg_tsline.siteid and tmg_tsnum = tmg_tsline.tmg_tsnum and " +
                                "tmg_status in (select value from synonymdomain where domainid='TMG_TSSTATUS' " +
                                "and maxvalue in('NEW','SUBMIT')))")
                
                tmg_tsline_pending_set = poline_mbo.getMboSet("$pendingtsChargeslines", "tmg_tsline", pending_where)
                
                if tmg_tsline_pending_set is not None:
                    pending_ts_charges = tmg_tsline_pending_set.sum("tmg_linecost")
            
            finally:
                if tmg_tsline_pending_set is not None:
                    tmg_tsline_pending_set.close()
            
            # Build cost info HashMap for this PO line
            poline_cost = HashMap()
            poline_cost.put("polinenum", int(polinenum))
            poline_cost.put("polinetype", poline_mbo.getString("linetype"))
            poline_cost.put("polinedesc", poline_mbo.getString("description"))
            poline_cost.put("polinecost", float(poline_mbo.getDouble("linecost")))
            poline_cost.put("tscharges", float(ts_charges))
            poline_cost.put("pendingtscharges", float(pending_ts_charges))
            
            poline_cost_info_list.add(poline_cost)
            
            logger.debug(className + ": PO line " + str(polinenum) + 
                        " - Approved: " + str(ts_charges) + 
                        ", Pending: " + str(pending_ts_charges))
    
    finally:
        if poline_mbo_set is not None:
            poline_mbo_set.close()
    
    logger.debug(className + ": Retrieved cost info for " + str(poline_cost_info_list.size()) + " PO lines")
    
    return poline_cost_info_list


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    result = get_ts_poline_cost_info()
    
    # Return result for action invocation
    scriptResult = result

except Exception as e:
    logger.error(className + ": Error getting PO line cost info", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TS.ACT.GETTSPOL INECOSTINFO",
    "description": "Get PO line cost information with approved and pending timesheet charges",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TS_ACT_GETTSPOL INECOSTINFO",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Return cost details for each PO line used by timesheet",
            "objectName": "TMG_TS",
            "action": "GETTSPOL INECOSTINFO"
        }
    ]
}
