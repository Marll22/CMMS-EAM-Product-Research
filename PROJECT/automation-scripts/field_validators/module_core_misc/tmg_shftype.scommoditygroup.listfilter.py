################
# Script: SHF Type Commodity Group RETRIEVE_LIST
# Object/Field: TMG_SHFTYPE.TMG_COMMODITYGROUP
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_shftype.scommoditygroup.listfilter.py
#
# Conversion: Converted from TMG_FldSCShfTypeCommodityGroup.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldSCShfTypeCommodityGroup.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter commodity group list for SHF Type (Stores Handling Fees Type) selection
#
# Business Logic:
# - Extends MAXTableDomain for commodity group lookup
# - Establishes relationship to COMMODITIES table via commodity field
# - Filters commodity groups to parent groups only (parent is null)
# - Restricts to PROCURE or BOTH service types
# - Maps TMG_COMMODITYGROUP field to lookup COMMODITY field
# - Sets error message for invalid commodity group codes
# - Checks if current object is a ServiceItemRemote (for context-specific filtering)
# - SC-9.2 Stores Handling Fees Amendment 01 specific logic
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-9.2 Stores Handling Fees Amendment 01
#
# Launch Points: 1
# - SCSHFTYPECOMMODITYGRP_LIST (TMG_SHFTYPE.TMG_COMMODITYGROUP, RETRIEVE_LIST event)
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
from psdi.app.serviceitem import ServiceItemRemote
from psdi.mbo import MAXTableDomain

logger = MXLoggerFactory.getLogger("maximo.script.tmg_shftype.scommoditygroup.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Check if current object is a ServiceItem (context-specific)
    is_service_item = isinstance(mbo_obj, ServiceItemRemote)
    
    # Build list criteria to filter commodity groups
    # Only show parent commodity groups (parent is null) with PROCURE or BOTH service types
    procure_type = "PROCURE"
    both_type = "BOTH"
    
    where_clause = "parent is null and servicetype in ('" + procure_type + "','" + both_type + "')"
    
    # Get the commodity group list
    commodity_grp_list = mbo_value.getList()
    
    # Apply filter criteria
    if commodity_grp_list:
        commodity_grp_list.setWhere(where_clause)
    
    logger.warning("SHF commodity group list filtered for parent groups with PROCURE/BOTH service types")
    
except Exception as e:
    logger.error("Error filtering commodity group list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_shftype.scommoditygroup.listfilter",
    "description": "SHF Type Commodity Group List Filter - Filter to parent groups with PROCURE/BOTH types",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSHFTYPECOMMODITYGRP_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter commodity group list to show only parent groups for procurement service types",
            "objectName": "TMG_SHFTYPE",
            "attributeName": "TMG_COMMODITYGROUP",
            "event": "RETRIEVE_LIST"
        }
    ]
}
