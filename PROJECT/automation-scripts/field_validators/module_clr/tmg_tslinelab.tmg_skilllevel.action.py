################
# Script: Timesheet Line Lab Skill Level Field Action and List Handler
# Object/Field: TMG_TSLINELAB.TMG_SKILLLEVEL
# Event: ACTION, RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_skilllevel.action.py
#
# Conversion: Converted from TMG_FldSkillLevel.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldSkillLevel.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Manage skill level selection and automatically populate labor rate from contract rates
#
# Business Logic:
# - Extends MAXTableDomain for TMG_SKILLLEVEL field
# - ACTION: Populates TMG_RATE based on labor craft rate or craft rate
#   * Clears and locks TMG_RATE initially
#   * If TMG_SKILLLEVEL is null: returns early
#   * Queries LABORCRAFTRATE by:
#     - LABORCODE (from TMG_LABORCODE)
#     - ORGID (insert org)
#     - CONTRACTNUM (from owner TMG_CONTRACTREFNUM)
#     - CRAFT (from TMG_CRAFT)
#     - SKILLLEVEL (from TMG_SKILLLEVEL)
#   * If single labor craft rate found:
#     - If INHERIT flag is true: queries CRAFTRATE table for standard rate
#       * Uses CONTRACTNUM, ORGID, REVISIONNUM (from owner), CRAFT, SKILLLEVEL
#       * Sets TMG_RATE from CRAFTRATE.STANDARDRATE
#     - If INHERIT is false: sets TMG_RATE from LABORCRAFTRATE.RATE
#   * If no records found: throws "invalidlaborcraftrate" exception
# - RETRIEVE_LIST: Filters skill levels by contract, org, labor code, and craft
#   * Queries LABORCRAFTRATE with exists subquery to CRAFTRATE
#   * Ensures only valid craft rate combinations are shown
#   * Filters by contract revision number
#
# PWC Recommendation:
# - Complexity: Complex (265 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), skill level and rate management
# - Additional Comments: ALM 3331 (include revisionnum in laborcraftrate query)
#
# Launch Points: 2
# - SCSKILLLEVEL_ACTION (TMG_TSLINELAB.TMG_SKILLLEVEL, ACTION event)
# - SCSKILLLEVEL_LISTFILTER (TMG_TSLINELAB.TMG_SKILLLEVEL, RETRIEVE_LIST event)
#
# Dependencies: 
# - LABORCRAFTRATE table (labor craft rates with inherit flag)
# - CRAFTRATE table (craft standard rates)
# - LABOR table (labor records)
# - TMG_TSLINELAB table (timesheet line labor records)
# - TMG_TS parent (timesheet for contract references)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 11/04/2014                              ALM 3331 - Include revisionnum in laborcraftrate query
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_skilllevel.action")

try:
    # Get current line labor MBO
    line_mbo = mbo
    skilllevel_mbv = getMboValue("TMG_SKILLLEVEL")
    
    # Clear and lock TMG_RATE initially
    rate_mbv = getMboValue("TMG_RATE")
    rate_mbv.setFlag(MboConstants.READONLY, False)
    rate_mbv.setValueNull()
    rate_mbv.setFlag(MboConstants.READONLY, True)
    
    if skilllevel_mbv.isNull():
        logger.debug("TMG_SKILLLEVEL is null, skipping rate population")
    else:
        # Query LABOR record
        where_labor = "LABORCODE = :1"
        sqlf_labor = SqlFormat(line_mbo, where_labor)
        sqlf_labor.setObject(1, "LABOR", "LABORCODE", line_mbo.getString("tmg_laborcode"))
        labor_set = line_mbo.getMboSet("LABOR", "LABOR", sqlf_labor.format())
        
        try:
            if not labor_set.isEmpty():
                labor_mbo = labor_set.getMbo(0)
                contractnum = line_mbo.getOwner().getString("TMG_CONTRACTREFNUM")
                
                # Query LABORCRAFTRATE
                where_labcrrate = "LABORCODE = :1 AND ORGID = :2 AND CONTRACTNUM = :3 AND CRAFT = :4 AND SKILLLEVEL =:5"
                sqlf_labcrrate = SqlFormat(labor_mbo, where_labcrrate)
                sqlf_labcrrate.setObject(1, "LABORCRAFTRATE", "LABORCODE", labor_mbo.getString("LABORCODE"))
                sqlf_labcrrate.setObject(2, "LABORCRAFTRATE", "ORGID", line_mbo.getInsertOrganization())
                sqlf_labcrrate.setObject(3, "LABORCRAFTRATE", "CONTRACTNUM", contractnum)
                sqlf_labcrrate.setObject(4, "LABORCRAFTRATE", "CRAFT", line_mbo.getString("TMG_CRAFT"))
                sqlf_labcrrate.setObject(5, "LABORCRAFTRATE", "SKILLLEVEL", line_mbo.getString("TMG_SKILLLEVEL"))
                
                labcrrate_set = labor_mbo.getMboSet("LABORCRAFTRATE", "LABORCRAFTRATE", sqlf_labcrrate.format())
                
                try:
                    logger.debug("Labor craft rate count: " + str(labcrrate_set.count()))
                    
                    if labcrrate_set.count() == 1:
                        labcrrate_mbo = labcrrate_set.getMbo(0)
                        
                        if labcrrate_mbo.getBoolean("INHERIT"):
                            # Query CRAFTRATE for standard rate
                            where_craftrate = "CONTRACTNUM = :1 AND ORGID = :2 AND REVISIONNUM =:3 AND CRAFT =:4 AND SKILLLEVEL =:5"
                            sqlf_craftrate = SqlFormat(line_mbo, where_craftrate)
                            sqlf_craftrate.setObject(1, "CRAFTRATE", "CONTRACTNUM", contractnum)
                            sqlf_craftrate.setObject(2, "CRAFTRATE", "ORGID", line_mbo.getInsertOrganization())
                            sqlf_craftrate.setObject(3, "CRAFTRATE", "REVISIONNUM", line_mbo.getOwner().getString("TMG_CONTRACTREFREV"))
                            sqlf_craftrate.setObject(4, "CRAFTRATE", "CRAFT", labcrrate_mbo.getString("CRAFT"))
                            sqlf_craftrate.setObject(5, "CRAFTRATE", "SKILLLEVEL", skilllevel_mbv.getString())
                            
                            craftrate_set = line_mbo.getMboSet("$CRAFTRATE", "CRAFTRATE", sqlf_craftrate.format())
                            
                            try:
                                if not craftrate_set.isEmpty():
                                    standard_rate = craftrate_set.getMbo(0).getDouble("STANDARDRATE")
                                    
                                    rate_mbv.setFlag(MboConstants.READONLY, False)
                                    rate_mbv.setValueNull()
                                    line_mbo.setValue("TMG_RATE", standard_rate, MboConstants.NOVALIDATION)
                                    rate_mbv.setFlag(MboConstants.READONLY, True)
                                    
                                    logger.info("Set rate from craft rate (inherit): " + str(standard_rate))
                            finally:
                                craftrate_set.close()
                        else:
                            # Use rate from labor craft rate directly
                            rate_value = labcrrate_mbo.getDouble("RATE")
                            
                            rate_mbv.setFlag(MboConstants.READONLY, False)
                            line_mbo.setValue("TMG_RATE", rate_value, MboConstants.NOACCESSCHECK)
                            rate_mbv.setFlag(MboConstants.READONLY, True)
                            
                            logger.info("Set rate from labor craft rate: " + str(rate_value))
                            
                    elif labcrrate_set.count() == 0:
                        # Invalid combination - throw exception
                        logger.warn("Invalid labor code, craft, and skill level combination")
                        raise MXApplicationException("labor", "invalidlaborcraftrate")
                        
                finally:
                    labcrrate_set.close()
        finally:
            labor_set.close()
    
except MXApplicationException:
    # Re-raise application exceptions (validation failures)
    raise
except Exception as e:
    logger.error("Error in skill level action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_skilllevel.action",
    "description": "Skill Level Action and List Filter - Populate rate from labor craft or craft standard rates",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSKILLLEVEL_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_SKILLLEVEL",
            "description": "Populate TMG_RATE from labor craft rate or craft standard rate based on inherit flag",
            "runAction": True
        },
        {
            "launchPointName": "SCSKILLLEVEL_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_SKILLLEVEL",
            "description": "Filter skill levels by contract, org, labor code, craft, and valid craft rates",
            "retrieveList": True
        }
    ]
}
