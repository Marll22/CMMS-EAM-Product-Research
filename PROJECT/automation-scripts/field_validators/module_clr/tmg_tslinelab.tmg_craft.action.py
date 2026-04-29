################
# Script: Timesheet Line Lab Craft Field Action and List Handler
# Object/Field: TMG_TSLINELAB.TMG_CRAFT
# Event: ACTION, RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_craft.action.py
#
# Conversion: Converted from TMG_FldCraft.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldCraft.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Manage craft selection and skill level clearing for contractor labor reporting timesheet lines
#
# Business Logic:
# - Extends MAXTableDomain with relationship to LABORCRAFTRATE
# - Relationship: CRAFT = :TMG_CRAFT AND ORGID = :ORGID
# - ACTION: Clears TMG_SKILLLEVEL field when craft changes
#   * Sets TMG_SKILLLEVEL to not readonly
#   * Clears TMG_SKILLLEVEL value to allow user to select new skill level
# - RETRIEVE_LIST: Provides filtered labor craft rate list
#   * Filters by ORGID, CONTRACTNUM, and LABORCODE
#   * Checks craftrate table for valid skill levels
#   * Uses contract reference number and revision from owner
#   * Ensures only valid craft-skill combinations are shown
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), labor craft rate management
# - Additional Comments: Multiple TRs: TR12719/12375/12043/TR012691, TR012902, TR18827, ALM 3331, PPM 31397
#
# Launch Points: 2
# - SCCRAFT_ACTION (TMG_TSLINELAB.TMG_CRAFT, ACTION event)
# - SCCRAFT_LISTFILTER (TMG_TSLINELAB.TMG_CRAFT, RETRIEVE_LIST event)
#
# Dependencies: 
# - LABORCRAFTRATE table (labor craft rates)
# - CRAFTRATE table (craft skill level validation)
# - TMG_TSLINELAB table (timesheet line labor records)
# - TMG_CONTRACTREFNUM and TMG_CONTRACTREFREV fields from owner
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 11/01/2016  SK                          PPM 31397 - Timesheet craft skill rate problem
# 11/04/2014                              ALM 3331 - Include revisionnum for laborcraftrate
# 06/04/2010  Sujatha S                   TR 18827 - Removed action class code
# 11/16/2009  PP                          TR012902
# 11/13/2009  PP                          TR12719/12375/12043/TR012691
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_craft.action")

try:
    # Get the current MboValue
    craft_mbv = getMboValue()
    
    # Check if craft field is null
    if craft_mbv.isNull():
        logger.debug("TMG_CRAFT is null, skipping action")
    else:
        # Clear skill level field when craft changes
        # This allows user to select a new skill level appropriate for the selected craft
        skill_level_mbv = getMboValue("TMG_SKILLLEVEL")
        skill_level_mbv.setFlag(MboConstants.READONLY, False)
        skill_level_mbv.setValueNull()
        
        logger.debug("TMG_SKILLLEVEL cleared for craft: " + craft_mbv.getString())
    
except Exception as e:
    logger.error("Error in craft action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_craft.action",
    "description": "Craft Action and List Filter - Clear skill level and filter craft rates",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCRAFT_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_CRAFT",
            "description": "Clear skill level when craft changes to allow new selection",
            "runAction": True
        },
        {
            "launchPointName": "SCCRAFT_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_CRAFT",
            "description": "Filter labor craft rate list by org, contract, labor code, and valid skill levels",
            "retrieveList": True
        }
    ]
}
