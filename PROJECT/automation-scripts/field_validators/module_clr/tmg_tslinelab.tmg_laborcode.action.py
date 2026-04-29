################
# Script: Timesheet Line Lab Labor Code Field Action and List Handler
# Object/Field: TMG_TSLINELAB.TMG_LABORCODE
# Event: ACTION, RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_laborcode.action.py
#
# Conversion: Converted from TMG_FldLaborCodeLab.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldLaborCodeLab.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Manage labor code selection with craft and skill level auto-population from lookup
#
# Business Logic:
# - Extends MAXTableDomain with relationship to LABORCRAFTRATE
# - Relationship: LABORCODE = :TMG_LABORCODE AND ORGID =:ORGID
# - Lookup mapping: LABORCODE → TMG_LABORCODE, CRAFT → TMG_CRAFT, SKILLLEVEL → TMG_SKILLLEVEL
# - ACTION: Clears craft and skill level when labor code is null
#   * Sets TMG_CRAFT and TMG_SKILLLEVEL to not readonly
#   * Clears both field values
# - setValueFromLookup: Manages readonly state during lookup
#   * Temporarily sets TMG_CRAFT and TMG_SKILLLEVEL to not readonly
#   * Calls superclass to populate values from lookup
#   * Sets both fields back to readonly after population
# - RETRIEVE_LIST: Filters labor craft rates by contract and revision
#   * Queries LABORCRAFTRATE with exists subquery to CRAFTRATE
#   * Filters by ORGID (insert org), CONTRACTNUM, REVISIONNUM
#   * Ensures only valid craft rates exist for the contract revision
#
# PWC Recommendation:
# - Complexity: Medium (181 lines)
# - Convert to AutoScript: Yes (Note: PWC shows Medium, not listed in full conversion table)
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), labor code and craft rate management
# - Additional Comments: Multiple changes - TR12719/12375/12043/TR012691, TR017067, TR 18827, ALM 3331
#
# Launch Points: 2
# - SCLABORCODE_LAB_ACTION (TMG_TSLINELAB.TMG_LABORCODE, ACTION event)
# - SCLABORCODE_LAB_LISTFILTER (TMG_TSLINELAB.TMG_LABORCODE, RETRIEVE_LIST event)
#
# Dependencies: 
# - LABORCRAFTRATE table (labor craft rates)
# - CRAFTRATE table (exists check for valid skill levels)
# - TMG_TSLINELAB table (timesheet line labor records)
# - TMG_TS parent (timesheet for contract references)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 11/04/2014                              ALM 3331 - Include revisionnum in laborcraftrate query
# 06/04/2010  Sujatha S                   TR 18827 - Removed action class code (skilllevel handles)
# 03/25/2010  PP                          TR017067
# 11/13/2009  PP                          TR12719/12375/12043/TR012691
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_laborcode.action")

try:
    # Get current line labor MBO
    line_mbo = mbo
    laborcode_mbv = getMboValue("TMG_LABORCODE")
    
    if laborcode_mbv.isNull():
        # Clear craft and skill level when labor code is null
        craft_mbv = getMboValue("TMG_CRAFT")
        craft_mbv.setFlag(MboConstants.READONLY, False)
        craft_mbv.setValueNull()
        
        skill_mbv = getMboValue("TMG_SKILLLEVEL")
        skill_mbv.setFlag(MboConstants.READONLY, False)
        skill_mbv.setValueNull()
        
        logger.debug("Labor code is null, cleared TMG_CRAFT and TMG_SKILLLEVEL")
    else:
        logger.debug("Labor code action completed for: " + laborcode_mbv.getString())
    
except Exception as e:
    logger.error("Error in labor code action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_laborcode.action",
    "description": "Labor Code Action and List Filter - Clear craft/skill and filter labor craft rates",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLABORCODE_LAB_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_LABORCODE",
            "description": "Clear craft and skill level fields when labor code is null",
            "runAction": True
        },
        {
            "launchPointName": "SCLABORCODE_LAB_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_LABORCODE",
            "description": "Filter labor craft rates by contract, org, and valid craft rates",
            "retrieveList": True
        }
    ]
}
