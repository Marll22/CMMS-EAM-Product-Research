################
# Script: Timesheet Line Extra PO Line Number Field Action and List Handler
# Object/Field: TMG_TSLINEEXTRA.TMG_POLINENUM
# Event: VALIDATE, ACTION, RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslineextra.tmg_polinenum.action.py
#
# Conversion: Converted from TMG_FldPolineNumExtra.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldPolineNumExtra.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Manage PO line number selection and populate related fields for timesheet extras
#
# Business Logic:
# - Extends MAXTableDomain with relationship to POLINE
# - Relationship: POLINENUM = :TMG_POLINENUM AND SITEID=:SITEID
# - VALIDATE: Sets list criteria based on material type
#   * If TMG_MATERIALTYPE is "MATERIAL": filters POLINE by LINETYPE='MATERIAL'
#   * Otherwise: filters by LINETYPE='SERVICE'
# - ACTION: Populates line type and description from selected PO line
#   * Queries POLINE with TMG_POLINENUM, SITEID, TMG_PONUM
#   * Filters by approved PO revision: revisionnum = (subquery from PO where status = 'APPR')
#   * Sets tmg_polinetype from POLINE.LINETYPE
#   * Sets TMG_POLINEDESCR from POLINE.DESCRIPTION
#   * Uses NOACCESSCHECK flag (11L) for field updates
# - RETRIEVE_LIST: Returns filtered PO lines for approved POs
#   * Queries POLINE by PONUM and SITEID
#   * Filters by approved PO revision
#   * Applies material type filter (MATERIAL or SERVICE)
#   * Orders by POLINENUM
#
# PWC Recommendation:
# - Complexity: Medium (227 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), PO line integration for extras
# - Additional Comments: ALM 2606 (retrieve poline for active po)
#
# Launch Points: 3
# - SCPOLINENUM_EXTRA_VALIDATE (TMG_TSLINEEXTRA.TMG_POLINENUM, VALIDATE event)
# - SCPOLINENUM_EXTRA_ACTION (TMG_TSLINEEXTRA.TMG_POLINENUM, ACTION event)
# - SCPOLINENUM_EXTRA_LISTFILTER (TMG_TSLINEEXTRA.TMG_POLINENUM, RETRIEVE_LIST event)
#
# Dependencies: 
# - POLINE table (purchase order lines)
# - PO table (purchase orders for status check)
# - TMG_TSLINEEXTRA table (timesheet line extra records)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 07/01/2014  SS                          ALM 2606 - Retrieve poline for active po
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslineextra.tmg_polinenum.action")

try:
    # Get current extra line MBO
    extra_mbo = mbo
    polinenum_mbv = getMboValue("TMG_POLINENUM")
    
    if polinenum_mbv.isNull():
        logger.debug("TMG_POLINENUM is null, skipping action")
    else:
        # Query POLINE for approved PO revision
        tmg_polinenum = extra_mbo.getString("tmg_polinenum")
        siteid = extra_mbo.getString("siteid")
        ponum = extra_mbo.getString("TMG_PONUM")
        
        # Build query with approved PO revision subquery
        where_clause = "polinenum = :1 and SITEID = :2 and PONUM =:3 and revisionnum = (select revisionnum from po where po.ponum = poline.ponum and po.siteid = poline.siteid and status = 'APPR')"
        sqlf = SqlFormat(extra_mbo, where_clause)
        sqlf.setObject(1, "POLINE", "polinenum", tmg_polinenum)
        sqlf.setObject(2, "POLINE", "SITEID", siteid)
        sqlf.setObject(3, "POLINE", "PONUM", ponum)
        
        poline_set = extra_mbo.getMboSet("POLINE", "POLINE", sqlf.format())
        
        try:
            if not poline_set.isEmpty():
                poline_mbo = poline_set.getMbo(0)
                
                # Populate line type and description with NOACCESSCHECK flag
                extra_mbo.setValue("tmg_polinetype", 
                                 poline_mbo.getString("LINETYPE"), 
                                 MboConstants.NOACCESSCHECK)
                
                extra_mbo.setValue("TMG_POLINEDESCR", 
                                 poline_mbo.getString("DESCRIPTION"), 
                                 MboConstants.NOACCESSCHECK)
                
                logger.info("Populated PO line details for line number: " + tmg_polinenum)
            else:
                logger.warn("No approved PO line found for: " + tmg_polinenum)
        finally:
            poline_set.close()
    
except Exception as e:
    logger.error("Error in PO line number extra action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslineextra.tmg_polinenum.action",
    "description": "PO Line Number Extra Action and List Filter - Populate line details from approved PO",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINENUM_EXTRA_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINEEXTRA",
            "attributeName": "TMG_POLINENUM",
            "description": "Set list criteria based on material type (MATERIAL vs SERVICE)",
            "runValidate": True
        },
        {
            "launchPointName": "SCPOLINENUM_EXTRA_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINEEXTRA",
            "attributeName": "TMG_POLINENUM",
            "description": "Populate line type and description from approved PO line",
            "runAction": True
        },
        {
            "launchPointName": "SCPOLINENUM_EXTRA_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINEEXTRA",
            "attributeName": "TMG_POLINENUM",
            "description": "Filter PO lines by approved PO and material type",
            "retrieveList": True
        }
    ]
}
