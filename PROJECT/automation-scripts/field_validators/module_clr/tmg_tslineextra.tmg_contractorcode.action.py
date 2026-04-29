################
# Script: Timesheet Line Extra Contractor Code Field Action Handler
# Object/Field: TMG_TSLINEEXTRA.TMG_CONTRACTORCODE
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslineextra.tmg_contractorcode.action.py
#
# Conversion: Converted from TMG_FldContractorCodeExt.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldContractorCodeExt.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Populate timesheet extra line fields from contractor labor other (OTR) records
#
# Business Logic:
# - Validates TMG_CONTRACTORCODE field is not null
# - Retrieves TMG_CONTLABOROTR record based on:
#   * ORGID - organization
#   * TMG_CONTRACTNUM - contract number from owner (TMG_CONTRACTREFNUM)
#   * TMG_REVISIONNUM - contract revision from owner (TMG_CONTRACTREFREV)
#   * TMG_MATERIALTYPE - material type
#   * TMG_CONTRACTORCODE - contractor code
# - Clears existing fields before populating
# - Populates fields with NOACCESSCHECK flag:
#   * TMG_CONTRACTORCODE - contractor code
#   * TMG_CODEDESC - description
#   * TMG_ORDERUNIT - order unit
#   * TMG_UNITCOST - unit cost
#   * TMG_FUELADDER - fuel adder flag (from TMG_FUELADDR)
#   * TMG_MAXQTY - maximum quantity
# - Sets TMG_LINETYPE based on TMG_MATERIALTYPE:
#   * If MATERIAL → sets to "MATERIAL"
#   * Otherwise → sets to "SERVICE"
# - Ensures data integrity for contractor labor extras
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), contractor extras management
# - Additional Comments: Multiple TRs: TR 18694, 5355583-1, ALM 4257, PPM35411
#
# Launch Points: 1
# - SCCONTRACTORCODE_EXT_ACTION (TMG_TSLINEEXTRA.TMG_CONTRACTORCODE, ACTION event)
#
# Dependencies: 
# - TMG_CONTLABOROTR table (contractor labor other records)
# - TMG_TSLINEEXTRA table (timesheet line extra records)
# - Owner MBO fields: TMG_CONTRACTREFNUM, TMG_CONTRACTREFREV
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 03/07/2018                              PPM35411 - Add extras on timesheet via interface
# 07/15/2015  SS                          ALM 4257 - CLR timesheet total incorrect
# 07/16/2012  SS                          5355583-1 - Adder for equipment and material only
# 06/03/2010  SS                          TR 18694 - Fuel adder not set properly
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslineextra.tmg_contractorcode.action")

def clear_fields(extra_mbo):
    # Clear contractor code related fields
    #
    # Args:
    #     extra_mbo: Current timesheet line extra Mbo
    
    extra_mbo.setValueNull("TMG_CONTRACTORCODE", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    extra_mbo.setValueNull("TMG_CODEDESC", MboConstants.NOVALIDATION_AND_NOACTION)
    extra_mbo.setValueNull("TMG_ORDERUNIT", MboConstants.NOVALIDATION_AND_NOACTION)
    extra_mbo.setValueNull("TMG_UNITCOST", MboConstants.NOVALIDATION_AND_NOACTION)
    extra_mbo.setValueNull("TMG_FUELADDER", MboConstants.NOVALIDATION_AND_NOACTION)
    extra_mbo.setValueNull("TMG_MAXQTY", MboConstants.NOVALIDATION_AND_NOACTION)

try:
    # Get the current extra line Mbo
    extra_mbo = mbo
    
    # Check if contractor code is null
    if extra_mbo.isNull("TMG_CONTRACTORCODE"):
        logger.debug("TMG_CONTRACTORCODE is null, skipping action")
    else:
        # Get owner (parent timesheet) MBO
        owner_mbo = extra_mbo.getOwner()
        
        if owner_mbo is None:
            logger.warn("No owner MBO found for timesheet extra line")
        else:
            # Build query for contractor labor OTR record
            where_clause = "ORGID = :1 AND TMG_CONTRACTNUM = :2 AND TMG_REVISIONNUM = :3 AND TMG_MATERIALTYPE=:4 AND TMG_CONTRACTORCODE=:5"
            sqlf = SqlFormat(extra_mbo, where_clause)
            sqlf.setObject(1, "TMG_CONTLABOROTR", "ORGID", extra_mbo.getString("ORGID"))
            sqlf.setObject(2, "TMG_CONTLABOROTR", "TMG_CONTRACTNUM", owner_mbo.getString("TMG_CONTRACTREFNUM"))
            sqlf.setObject(3, "TMG_CONTLABOROTR", "TMG_REVISIONNUM", owner_mbo.getString("TMG_CONTRACTREFREV"))
            sqlf.setObject(4, "TMG_CONTLABOROTR", "TMG_MATERIALTYPE", extra_mbo.getString("TMG_MATERIALTYPE"))
            sqlf.setObject(5, "TMG_CONTLABOROTR", "TMG_CONTRACTORCODE", extra_mbo.getString("TMG_CONTRACTORCODE"))
            
            # Get contractor labor OTR record
            con_labor_set = extra_mbo.getMboSet("$contlaborotr", "TMG_CONTLABOROTR", sqlf.format())
            
            try:
                if not con_labor_set.isEmpty():
                    # Clear existing fields
                    clear_fields(extra_mbo)
                    
                    # Get first record
                    con_labor_mbo = con_labor_set.getMbo(0)
                    
                    # Populate fields from contractor labor OTR record
                    extra_mbo.setValue("TMG_CONTRACTORCODE", 
                                     con_labor_mbo.getString("TMG_CONTRACTORCODE"), 
                                     MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    extra_mbo.setValue("TMG_CODEDESC", 
                                     con_labor_mbo.getString("TMG_DESCRIPTION"), 
                                     MboConstants.NOACCESSCHECK)
                    
                    extra_mbo.setValue("TMG_ORDERUNIT", 
                                     con_labor_mbo.getString("TMG_ORDERUNIT"), 
                                     MboConstants.NOACCESSCHECK)
                    
                    extra_mbo.setValue("TMG_UNITCOST", 
                                     con_labor_mbo.getDouble("TMG_UNITCOST"), 
                                     MboConstants.NOACCESSCHECK)
                    
                    extra_mbo.setValue("TMG_FUELADDER", 
                                     con_labor_mbo.getBoolean("TMG_FUELADDR"), 
                                     MboConstants.NOACCESSCHECK)
                    
                    extra_mbo.setValue("TMG_MAXQTY", 
                                     con_labor_mbo.getInt("TMG_MAXQTY"), 
                                     MboConstants.NOACCESSCHECK)
                    
                    # Set line type based on material type
                    extra_type = extra_mbo.getString("TMG_MATERIALTYPE")
                    
                    if extra_type and extra_type.upper() == "MATERIAL":
                        extra_mbo.setValue("TMG_LINETYPE", "MATERIAL", MboConstants.NOACCESSCHECK)
                    else:
                        extra_mbo.setValue("TMG_LINETYPE", "SERVICE", MboConstants.NOACCESSCHECK)
                    
                    logger.info("Timesheet extra line populated for contractor code: " + 
                              extra_mbo.getString("TMG_CONTRACTORCODE"))
                else:
                    logger.warn("No contractor labor OTR record found for contractor code: " + 
                              extra_mbo.getString("TMG_CONTRACTORCODE"))
            finally:
                con_labor_set.close()
    
except Exception as e:
    logger.error("Error in contractor code extra action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslineextra.tmg_contractorcode.action",
    "description": "Contractor Code Extra Action - Populate extra line fields from OTR records",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTRACTORCODE_EXT_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINEEXTRA",
            "attributeName": "TMG_CONTRACTORCODE",
            "description": "Populate timesheet extra line from contractor labor OTR records",
            "runAction": True
        }
    ]
}
