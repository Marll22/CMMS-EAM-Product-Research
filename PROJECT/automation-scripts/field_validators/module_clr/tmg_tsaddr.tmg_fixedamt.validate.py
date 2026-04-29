################
# Script: Timesheet Address Fixed Amount Field Validation
# Object/Field: TMG_TSADDR.TMG_FIXEDAMT
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tsaddr.tmg_fixedamt.validate.py
#
# Conversion: Converted from TMG_FldFixedAmt.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldFixedAmt.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Complex, Status: Good
#
# Purpose: Validate fixed amount is within allowed range from contractor labor address rates
#
# Business Logic:
# - Validates TMG_FIXEDAMT field against rate ranges in TMG_CONTLABORADDR
# - Queries contractor labor address record by:
#   * TMG_CONTRACTNUM (from grandparent TMG_TS.TMG_CONTRACTREFNUM)
#   * TMG_REVISIONNUM (from grandparent TMG_TS.TMG_CONTRACTREFREV)
#   * ORGID (from grandparent TMG_TS.ORGID)
#   * TMG_RATEADDRTYPE (from current TMG_ADDRTYPE)
# - If single record found:
#   * Validates TMG_FIXEDAMT is between TMG_LOWFIXEDAMT and TMG_HIGHFIXEDAMT
# - If multiple records found:
#   * Filters by craft and skill level from parent TMG_TSLINELAB
#   * Validates against filtered record's range
# - Throws "RateNotInRange" exception if validation fails
# - Ensures fixed amounts comply with contract rate agreements
#
# PWC Recommendation:
# - Complexity: Complex (166 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), fixed amount rate validation
# - Additional Comments: TR12719/12375/12043/TR012691
#
# Launch Points: 1
# - SCFIXEDAMT_VALIDATE (TMG_TSADDR.TMG_FIXEDAMT, VALIDATE event)
#
# Dependencies: 
# - TMG_CONTLABORADDR table (contractor labor address rates with ranges)
# - TMG_TSADDR table (timesheet adder records)
# - TMG_TSLINELAB parent (timesheet line labor for craft/skilllevel)
# - TMG_TS grandparent (timesheet for contract references)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 11/13/2009  PP                          TR12719/12375/12043/TR012691
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tsaddr.tmg_fixedamt.validate")

try:
    # Get current adder MBO
    addr_mbo = mbo
    fixedamt_mbv = getMboValue("TMG_FIXEDAMT")
    
    # Only validate if fixed amount has a value
    if not fixedamt_mbv.isNull():
        fixed_amt = fixedamt_mbv.getDouble()
        
        # Get parent and grandparent MBOs
        line_mbo = addr_mbo.getOwner()  # TMG_TSLINELAB
        ts_mbo = line_mbo.getOwner()    # TMG_TS
        
        # Build query for contractor labor address record
        where_clause = "TMG_CONTRACTNUM=:1 and TMG_REVISIONNUM=:2 and ORGID=:3 and TMG_RATEADDRTYPE=:4"
        sqlf = SqlFormat(addr_mbo, where_clause)
        sqlf.setObject(1, "TMG_CONTLABORADDR", "TMG_CONTRACTNUM", ts_mbo.getString("TMG_CONTRACTREFNUM"))
        sqlf.setObject(2, "TMG_CONTLABORADDR", "TMG_REVISIONNUM", ts_mbo.getString("TMG_CONTRACTREFREV"))
        sqlf.setObject(3, "TMG_CONTLABORADDR", "ORGID", ts_mbo.getString("ORGID"))
        sqlf.setObject(4, "TMG_CONTLABORADDR", "TMG_RATEADDRTYPE", addr_mbo.getString("TMG_ADDRTYPE"))
        
        contlab_set = addr_mbo.getMboSet("TMG_CONTLABORADDR", "TMG_CONTLABORADDR", sqlf.format())
        
        try:
            if contlab_set.count() == 1:
                # Single record found - validate directly
                contlab_mbo = contlab_set.getMbo(0)
                low_amt = contlab_mbo.getDouble("TMG_LOWFIXEDAMT")
                high_amt = contlab_mbo.getDouble("TMG_HIGHFIXEDAMT")
                
                if fixed_amt > high_amt or fixed_amt < low_amt:
                    logger.warn("Fixed amount " + str(fixed_amt) + " not in range [" + 
                              str(low_amt) + ", " + str(high_amt) + "]")
                    raise MXApplicationException("tmg_clr", "RateNotInRange")
                    
                logger.debug("Fixed amount validated: " + str(fixed_amt) + " in range [" + 
                           str(low_amt) + ", " + str(high_amt) + "]")
                
            elif not contlab_set.isEmpty():
                # Multiple records - filter by craft and skill level
                craft = line_mbo.getString("TMG_CRAFT")
                skilllevel = line_mbo.getString("TMG_SKILLLEVEL")
                
                contlab_set.setWhere("TMG_CRAFT ='" + craft + "' AND TMG_SKILLLEVEL ='" + skilllevel + "'")
                contlab_set.reset()
                
                if not contlab_set.isEmpty():
                    contlab_mbo = contlab_set.getMbo(0)
                    low_amt = contlab_mbo.getDouble("TMG_LOWFIXEDAMT")
                    high_amt = contlab_mbo.getDouble("TMG_HIGHFIXEDAMT")
                    
                    if fixed_amt > high_amt or fixed_amt < low_amt:
                        logger.warn("Fixed amount " + str(fixed_amt) + " not in range [" + 
                                  str(low_amt) + ", " + str(high_amt) + "] for craft: " + 
                                  craft + ", skill: " + skilllevel)
                        raise MXApplicationException("tmg_clr", "RateNotInRange")
                        
                    logger.debug("Fixed amount validated for craft/skill: " + str(fixed_amt) + 
                               " in range [" + str(low_amt) + ", " + str(high_amt) + "]")
            else:
                logger.debug("No contractor labor address records found for validation")
                
        finally:
            contlab_set.close()
    else:
        logger.debug("TMG_FIXEDAMT is null, skipping validation")
    
except MXApplicationException:
    # Re-raise application exceptions (validation failures)
    raise
except Exception as e:
    logger.error("Error validating fixed amount: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tsaddr.tmg_fixedamt.validate",
    "description": "Fixed Amount Validation - Ensure value is within contract rate range",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCFIXEDAMT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSADDR",
            "attributeName": "TMG_FIXEDAMT",
            "description": "Validate fixed amount is within low/high range from contractor labor address rates",
            "runValidate": True
        }
    ]
}
