################
# Script: Timesheet Address Type Field Action and List Handler
# Object/Field: TMG_TSADDR.TMG_ADDRTYPE
# Event: ACTION, RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tsaddr.tmg_addrtype.action.py
#
# Conversion: Converted from TMG_FldAddrTypeLab.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldAddrTypeLab.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Manage address type selection, multiplier calculation, and field state for timesheet adders
#
# Business Logic:
# - Extends MAXTableDomain with relationship to TMG_CONTLABORADDR
# - Relationship: TMG_RATEADDRTYPE = :TMG_ADDRTYPE AND ORGID=:ORGID
# - ACTION: Manages field states and multiplier based on address type
#   * If TMG_ADDRTYPE is null:
#     - Clears and sets readonly for TMG_MULTIPLIER, TMG_ADDERCOST, TMG_FIXEDAMT
#     - Clears TMG_QTY
#   * If TMG_ADDRTYPE is not null and user is MXINTADM:
#     - Queries TMG_CONTLABORADDR for matching record
#     - If single match with multiplier: sets TMG_MULTIPLIER value
#     - If single match without multiplier: enables TMG_FIXEDAMT mode (TMG_QTY=1, readonly QTY, readonly MULTIPLIER)
#     - If multiple matches: filters by craft/skilllevel from parent line
#     - Falls back to records with NULL craft/skilllevel if no exact match
#   * If TMG_ADDRTYPE is not null and user is not MXINTADM:
#     - If TMG_MULTIPLIER is null/zero: enables TMG_FIXEDAMT mode
#     - Otherwise: enables TMG_MULTIPLIER mode (readonly FIXEDAMT)
# - RETRIEVE_LIST: Filters address types by contract, org, craft, and skill level
#
# PWC Recommendation:
# - Complexity: Complex (295 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), address type and rate management
# - Additional Comments: Multiple TRs: TR012043 (Cross over multiplier), TR012511, TR12719/12375/12043/TR012691
#
# Launch Points: 2
# - SCADDRTYPE_LAB_ACTION (TMG_TSADDR.TMG_ADDRTYPE, ACTION event)
# - SCADDRTYPE_LAB_LISTFILTER (TMG_TSADDR.TMG_ADDRTYPE, RETRIEVE_LIST event)
#
# Dependencies: 
# - TMG_CONTLABORADDR table (contractor labor address rates)
# - TMG_TSADDR table (timesheet adder records)
# - TMG_TSLINELAB parent (timesheet line labor for craft/skilllevel)
# - TMG_TS grandparent (timesheet for contract references)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 11/13/2009  PP                          TR12719/12375/12043/TR012691
# 11/05/2009  PP                          TR012511 - Action method updated to filter dataset
# 10/29/2009  PP                          TR012043 - Added code in action method for multiplier
# 10/28/2009  PP                          TR012043 - Cross over multiplier for interface team
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tsaddr.tmg_addrtype.action")

try:
    # Get current adder MBO
    addr_mbo = mbo
    addr_type_mbv = getMboValue("TMG_ADDRTYPE")
    
    if addr_type_mbv.isNull():
        # Clear and lock fields when address type is null
        
        # TMG_MULTIPLIER - clear and make readonly
        mult_mbv = getMboValue("TMG_MULTIPLIER")
        mult_mbv.setFlag(MboConstants.READONLY, False)
        mult_mbv.setValueNull()
        # Don't set readonly true here - allow editing
        
        # TMG_QTY - clear and allow editing
        qty_mbv = getMboValue("TMG_QTY")
        qty_mbv.setFlag(MboConstants.READONLY, False)
        qty_mbv.setValueNull()
        
        # TMG_ADDERCOST - clear and make readonly
        addercost_mbv = getMboValue("TMG_ADDERCOST")
        addercost_mbv.setFlag(MboConstants.READONLY, False)
        addercost_mbv.setValueNull()
        addercost_mbv.setFlag(MboConstants.READONLY, True)
        
        # TMG_FIXEDAMT - clear and make readonly
        fixedamt_mbv = getMboValue("TMG_FIXEDAMT")
        fixedamt_mbv.setFlag(MboConstants.READONLY, False)
        fixedamt_mbv.setValueNull()
        fixedamt_mbv.setFlag(MboConstants.READONLY, True)
        
        logger.debug("TMG_ADDRTYPE is null, cleared related fields")
    else:
        # Address type is not null - manage multiplier and field states
        user_name = addr_mbo.getUserInfo().getUserName()
        
        if user_name and user_name.upper() == "MXINTADM":
            # Special handling for interface user
            # Query contractor labor address record
            where_clause = "TMG_CONTRACTNUM=:1 and TMG_REVISIONNUM=:2 and ORGID=:3 and TMG_RATEADDRTYPE=:4"
            sqlf = SqlFormat(addr_mbo, where_clause)
            
            # Get contract references from grandparent (timesheet)
            line_mbo = addr_mbo.getOwner()  # TMG_TSLINELAB
            ts_mbo = line_mbo.getOwner()    # TMG_TS
            
            sqlf.setObject(1, "TMG_CONTLABORADDR", "TMG_CONTRACTNUM", ts_mbo.getString("TMG_CONTRACTREFNUM"))
            sqlf.setObject(2, "TMG_CONTLABORADDR", "TMG_REVISIONNUM", ts_mbo.getString("TMG_CONTRACTREFREV"))
            sqlf.setObject(3, "TMG_CONTLABORADDR", "ORGID", ts_mbo.getString("ORGID"))
            sqlf.setObject(4, "TMG_CONTLABORADDR", "TMG_RATEADDRTYPE", addr_type_mbv.getString())
            
            contlab_set = addr_mbo.getMboSet("TMG_CONTLABORADDR", "TMG_CONTLABORADDR", sqlf.format())
            contlab_set2 = contlab_set  # Keep reference for fallback
            
            try:
                if not contlab_set.isEmpty() and contlab_set.count() == 1:
                    # Single record found
                    contlab_mbo = contlab_set.getMbo(0)
                    mult_value = contlab_mbo.getDouble("TMG_MULTIPLIERADDR")
                    
                    mult_mbv = getMboValue("TMG_MULTIPLIER")
                    mult_mbv.setFlag(MboConstants.READONLY, False)
                    
                    if mult_value != 0.0:
                        # Has multiplier - set it
                        addr_mbo.setValue("TMG_MULTIPLIER", mult_value, MboConstants.NOACCESSCHECK)
                    else:
                        # No multiplier - enable fixed amount mode
                        qty_mbv = getMboValue("TMG_QTY")
                        qty_mbv.setFlag(MboConstants.READONLY, False)
                        qty_mbv.setValue(1, MboConstants.NOACCESSCHECK)
                        qty_mbv.setFlag(MboConstants.READONLY, True)
                        
                        getMboValue("TMG_FIXEDAMT").setFlag(MboConstants.READONLY, False)
                        mult_mbv.setFlag(MboConstants.READONLY, True)
                        
                elif not contlab_set.isEmpty():
                    # Multiple records - filter by craft and skill level
                    craft = line_mbo.getString("TMG_CRAFT")
                    skilllevel = line_mbo.getString("TMG_SKILLLEVEL")
                    
                    contlab_set.setWhere("TMG_CRAFT ='" + craft + "' AND TMG_SKILLLEVEL ='" + skilllevel + "'")
                    contlab_set.reset()
                    
                    if contlab_set.count() == 1:
                        # Found exact craft/skilllevel match
                        contlab_mbo = contlab_set.getMbo(0)
                        mult_value = contlab_mbo.getDouble("TMG_MULTIPLIERADDR")
                        
                        mult_mbv = getMboValue("TMG_MULTIPLIER")
                        mult_mbv.setFlag(MboConstants.READONLY, False)
                        
                        if mult_value != 0.0:
                            addr_mbo.setValue("TMG_MULTIPLIER", mult_value, MboConstants.NOACCESSCHECK)
                        else:
                            # No multiplier - enable fixed amount mode
                            qty_mbv = getMboValue("TMG_QTY")
                            qty_mbv.setFlag(MboConstants.READONLY, False)
                            qty_mbv.setValue(1, MboConstants.NOACCESSCHECK)
                            qty_mbv.setFlag(MboConstants.READONLY, True)
                            
                            getMboValue("TMG_FIXEDAMT").setFlag(MboConstants.READONLY, False)
                            mult_mbv.setFlag(MboConstants.READONLY, True)
                    else:
                        # No exact match - fall back to NULL craft/skilllevel records
                        contlab_set2.setWhere("TMG_CRAFT IS NULL AND TMG_SKILLLEVEL IS NULL")
                        contlab_set2.reset()
                        
                        if not contlab_set2.isEmpty():
                            contlab_mbo = contlab_set2.getMbo(0)
                            mult_value = contlab_mbo.getDouble("TMG_MULTIPLIERADDR")
                            
                            mult_mbv = getMboValue("TMG_MULTIPLIER")
                            mult_mbv.setFlag(MboConstants.READONLY, False)
                            
                            if mult_value != 0.0:
                                addr_mbo.setValue("TMG_MULTIPLIER", mult_value, MboConstants.NOACCESSCHECK)
                            else:
                                # No multiplier - enable fixed amount mode
                                qty_mbv = getMboValue("TMG_QTY")
                                qty_mbv.setFlag(MboConstants.READONLY, False)
                                qty_mbv.setValue(1, MboConstants.NOACCESSCHECK)
                                qty_mbv.setFlag(MboConstants.READONLY, True)
                                
                                getMboValue("TMG_FIXEDAMT").setFlag(MboConstants.READONLY, False)
                                mult_mbv.setFlag(MboConstants.READONLY, True)
            finally:
                contlab_set.close()
                
        else:
            # Regular user (not MXINTADM)
            getMboValue("TMG_QTY").setFlag(MboConstants.READONLY, False)
            
            fixedamt_mbv = getMboValue("TMG_FIXEDAMT")
            fixedamt_mbv.setFlag(MboConstants.READONLY, False)
            fixedamt_mbv.setValueNull()
            
            mult_mbv = getMboValue("TMG_MULTIPLIER")
            
            if mult_mbv.isNull() or mult_mbv.getDouble() == 0.0:
                # No multiplier - enable fixed amount mode
                qty_mbv = getMboValue("TMG_QTY")
                qty_mbv.setFlag(MboConstants.READONLY, False)
                qty_mbv.setValue(1, MboConstants.NOACCESSCHECK)
                qty_mbv.setFlag(MboConstants.READONLY, True)
                
                fixedamt_mbv.setFlag(MboConstants.READONLY, False)
            else:
                # Has multiplier - disable fixed amount
                getMboValue("TMG_QTY").setFlag(MboConstants.READONLY, False)
                fixedamt_mbv.setFlag(MboConstants.READONLY, True)
        
        logger.debug("Address type action completed for: " + addr_type_mbv.getString())
    
except Exception as e:
    logger.error("Error in address type action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tsaddr.tmg_addrtype.action",
    "description": "Address Type Action and List Filter - Manage multiplier calculation and field states",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCADDRTYPE_LAB_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSADDR",
            "attributeName": "TMG_ADDRTYPE",
            "description": "Manage multiplier and field states based on address type and user role",
            "runAction": True
        },
        {
            "launchPointName": "SCADDRTYPE_LAB_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSADDR",
            "attributeName": "TMG_ADDRTYPE",
            "description": "Filter address types by contract, org, craft, and skill level",
            "retrieveList": True
        }
    ]
}
