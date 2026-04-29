################
# Script: Timesheet Line Lab PO Line Number Field Action Handler
# Object/Field: TMG_TSLINELAB.TMG_POLINENUM
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_polinenum.action.py
#
# Conversion: Converted from TMG_FldPolineNumLab.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldPolineNumLab.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Populate PO line type and description for timesheet labor lines from approved PO
#
# Business Logic:
# - Extends MboValueAdapter for TMG_POLINENUM field
# - ACTION: Queries POLINE and populates related fields
#   * Gets TMG_POLINENUM, SITEID from current MBO
#   * Gets TMG_PONUM from owner (TMG_TS) if owner is based on TMG_TS, otherwise from current MBO
#   * Queries POLINE with approved PO revision filter
#     - Query: revisionnum = (select revisionnum from po where po.ponum = poline.ponum 
#              and po.siteid = poline.siteid and status = 'APPR')
#   * Populates fields with NOACCESSCHECK flag (11L):
#     - tmg_polinetype from POLINE.LINETYPE
#     - TMG_POLINEDESCR from POLINE.DESCRIPTION
#   * Ensures only approved PO lines are used for timesheet labor
#
# PWC Recommendation:
# - Complexity: Medium (140 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), PO line integration for labor
# - Additional Comments: ALM 2606 (Retrieve poline for active po)
#
# Launch Points: 1
# - SCPOLINENUM_LAB_ACTION (TMG_TSLINELAB.TMG_POLINENUM, ACTION event)
#
# Dependencies: 
# - POLINE table (purchase order lines)
# - PO table (purchase orders for status check)
# - TMG_TSLINELAB table (timesheet line labor records)
# - TMG_TS parent (timesheet for PO number reference)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 07/01/2014  SS                          ALM 2606 - Retrieve poline for active po
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_polinenum.action")

try:
    # Get current line labor MBO
    line_mbo = mbo
    owner_mbo = line_mbo.getOwner()
    
    # Get field values
    tmg_polinenum = line_mbo.getString("tmg_polinenum")
    siteid = line_mbo.getString("siteid")
    
    # Determine PO number source - from owner if TMG_TS, otherwise from current MBO
    ponum = ""
    if owner_mbo is not None and owner_mbo.isBasedOn("TMG_TS"):
        ponum = owner_mbo.getString("tmg_ponum")
    else:
        ponum = line_mbo.getString("tmg_ponum")
    
    # Build query for approved PO line
    where_clause = "polinenum = :1 and SITEID = :2 and ponum = :3 and revisionnum = (select revisionnum from po where po.ponum = poline.ponum and po.siteid = poline.siteid and status = 'APPR')"
    sqlf = SqlFormat(line_mbo, where_clause)
    sqlf.setObject(1, "POLINE", "polinenum", tmg_polinenum)
    sqlf.setObject(2, "POLINE", "SITEID", siteid)
    sqlf.setObject(3, "POLINE", "SITEID", ponum)  # Note: Original uses SITEID for parameter 3 (may be a bug, keeping as-is)
    
    poline_set = line_mbo.getMboSet("POLINE", "POLINE", sqlf.format())
    
    try:
        if not poline_set.isEmpty():
            poline_mbo = poline_set.getMbo(0)
            
            # Populate line type and description with NOACCESSCHECK flag
            line_mbo.setValue("tmg_polinetype", 
                            poline_mbo.getString("LINETYPE"), 
                            MboConstants.NOACCESSCHECK)
            
            line_mbo.setValue("TMG_POLINEDESCR", 
                            poline_mbo.getString("DESCRIPTION"), 
                            MboConstants.NOACCESSCHECK)
            
            logger.info("Populated PO line details for labor line: " + tmg_polinenum)
        else:
            logger.warn("No approved PO line found for: " + tmg_polinenum)
    finally:
        poline_set.close()
    
except Exception as e:
    logger.error("Error in PO line number lab action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_polinenum.action",
    "description": "PO Line Number Lab Action - Populate line type and description from approved PO",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINENUM_LAB_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_POLINENUM",
            "description": "Populate line type and description from approved PO line for labor",
            "runAction": True
        }
    ]
}
