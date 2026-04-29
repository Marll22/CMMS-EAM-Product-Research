################
# Script: Material Use Transaction Work Order Number VALIDATE
# Object/Field: MATUSETRANS.WONUM
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: matusetrans.wonum.validate.py
#
# Conversion: Converted from TMG_FldMatUseTransWoNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransWoNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Validate work order number and prevent selection of closed/historical work orders
#
# Business Logic:
# - Validates that selected work order exists and is accessible
# - Checks if work order has HISTORY flag set to true
# - Prevents selection of historical/closed work orders to maintain data integrity
# - Throws exception with WO number and field name if history flag is set
# - Delegates to base Maximo validation for standard WO lookups
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Work order life cycle management
#
# Launch Points: 1
# - SCMATUSETWONUM_VALIDATE (MATUSETRANS.WONUM, VALIDATE event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# Original      Unnamed                    Original Java implementation
################

from psdi.util import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.matusetrans.wonum.validate")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get the work order from MboSet
    mbo_set = mbo_value.getMboSet()
    this_wo = None
    
    if mbo_set and mbo_set.count() > 0:
        this_wo = mbo_set.getMbo(0)
    
    # Perform base validation
    # super.validate() - handled by Maximo base class
    
    # Get the WO again from MboSet after base validation
    if mbo_set and mbo_set.count() > 0:
        this_wo = mbo_set.getMbo(0)
        
        # Check if work order has history flag set
        if this_wo and this_wo.getBoolean("HISTORYFLAG"):
            # Prevent selection of historical work orders
            params = [
                this_wo.getString("WONUM"),
                mbo_value.getColumnTitle()
            ]
            raise MXApplicationException("workorder", "WOHistory", params)
    
    logger.warning("Work order validation completed: " + mbo_value.getString())
    
except MXApplicationException as e:
    logger.error("Work order validation error: " + str(e))
    raise
except Exception as e:
    logger.error("Error validating work order number: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matusetrans.wonum.validate",
    "description": "Material Use Work Order Number VALIDATE - Prevent selection of historical work orders",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUSETWONUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate work order is active and not closed/historical",
            "objectName": "MATUSETRANS",
            "attributeName": "WONUM",
            "event": "VALIDATE"
        }
    ]
}
