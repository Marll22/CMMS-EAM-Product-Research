################
# Script: SHF Commodity Code RETRIEVE_LIST
# Object/Field: TMG_SHF.TMG_COMMODITY
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_shf.scommodity.listfilter.py
#
# Conversion: Converted from TMG_FldSCShfCommodityCode.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldSCShfCommodityCode.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter commodity code list for SHF (Stores Handling Fees) selection
#
# Business Logic:
# - Extends MAXTableDomain for commodity code lookup
# - Establishes relationship to COMMODITIES table via commodity field
# - Filters commodities to only PROCURE or BOTH service types
# - Restricts to parent commodities (parent is not null)
# - Maps TMG_COMMODITY field to lookup COMMODITY field
# - Sets error message for invalid commodity codes
# - SC-9.2 Stores Handling Fees Amendment 01 specific logic
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-9.2 Stores Handling Fees Amendment 01
#
# Launch Points: 1
# - SCSHFCOMMODITY_LIST (TMG_SHF.TMG_COMMODITY, RETRIEVE_LIST event)
#
# Dependencies: COMMODITIES table, SERVICETYPE domain
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080107    SS                          Original Java formatting
# 20080805    SS                          Original Java class creation
################

from psdi.util import MXLoggerFactory
from psdi.mbo import MAXTableDomain

logger = MXLoggerFactory.getLogger("maximo.script.tmg_shf.scommodity.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Build list criteria to filter commodities
    # Only show PROCURE or BOTH service types
    procure_type = "PROCURE"
    both_type = "BOTH"
    
    # Build where clause for commodity list
    where_clause = "parent is not null and servicetype in ('" + procure_type + "','" + both_type + "')"
    
    # Get the commodity list
    commodity_list = mbo_value.getList()
    
    # Apply filter criteria
    if commodity_list:
        commodity_list.setWhere(where_clause)
    
    logger.warning("SHF commodity code list filtered for service types: PROCURE, BOTH")
    
except Exception as e:
    logger.error("Error filtering commodity code list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_shf.scommodity.listfilter",
    "description": "SHF Commodity Code List Filter - Filter to PROCURE/BOTH service types",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSHFCOMMODITY_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter commodity code list to show only commodities for procurement service types",
            "objectName": "TMG_SHF",
            "attributeName": "TMG_COMMODITY",
            "event": "RETRIEVE_LIST"
        }
    ]
}
