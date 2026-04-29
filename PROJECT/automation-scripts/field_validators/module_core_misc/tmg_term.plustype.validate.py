################
# Script: TMG_TERM Plus Type VALIDATE and ACTION Validator
# Object/Field: TMG_TERM.PLUSTYPE
# Events: VALIDATE, ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_term.plustype.validate.py
#
# Conversion: Converted from TMG_PlusFldTermQuality.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldTermQuality.java
# PWC Analysis: Not documented (CustomMbo workaround)
#
# Purpose: Prevents plustype changes and controls field editability
#
# Business Logic:
# - VALIDATE event:
#   * Prevents changing PLUSTYPE from QUALITY if companies exist
#   * Prevents changing PLUSTYPE from TECHNICAL if item terms exist
#   * Throws MXApplicationException "CantChangeQualType" if violated
#
# - ACTION event:
#   * If PLUSTYPE is QUALITY or TECHNICAL:
#     - Sets CANEDIT and DEFAULTPO to readonly
#     - Forces both values to False
#   * Otherwise:
#     - Allows CANEDIT and DEFAULTPO to be editable
#
# PWC Recommendation:
# - Not documented (workaround for TR002610 ClassCastException)
# - Extends MboValueAdapter instead of PlusFldTermQuality
# - Required for TMG_TERM view (CustomMbo) to avoid type casting errors
#
# Launch Points: 2
# - SCTERMPLUSTYPE_VALIDATE (TMG_TERM.PLUSTYPE, VALIDATE event)
# - SCTERMPLUSTYPE_ACTION (TMG_TERM.PLUSTYPE, ACTION event)
#
# Special Notes:
# - Original Java extends MboValueAdapter, not standard field validator class
# - Workaround for CustomMbo type casting issue in Maximo base code
# - Business case: TR002610 fix - ClassCastException with PlusTermRemote
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion
# 2009-03-03  SB                          Original Java implementation (TR002610)
################

from psdi.util import MXLoggerFactory, MXApplicationException
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.tmg_term.plustype.validate")

# Get the current MboValue object
mbo_value = mbo

# Determine which event is being processed
event = launchpoint.getEventName() if 'launchpoint' in dir() else "VALIDATE"

try:
    term_mbo = mbo_value.getMbo()
    
    if event == "VALIDATE":
        # VALIDATE event logic
        if mbo_value.isModified():
            previous_value = mbo_value.getPreviousValue().asString()
            
            # Prevent changing from QUALITY if companies exist
            if previous_value == "QUALITY":
                company_set = term_mbo.getMboSet("companies")
                if not company_set.isEmpty():
                    raise MXApplicationException("plusterm", "CantChangeQualType")
            
            # Prevent changing from TECHNICAL if item terms exist
            if previous_value == "TECHNICAL":
                itemterm_set = term_mbo.getMboSet("plusitemterm")
                for i in range(itemterm_set.count()):
                    itemterm_mbo = itemterm_set.getMbo(i)
                    if not itemterm_set.isEmpty():
                        raise MXApplicationException("plusterm", "CantChangeQualType")
    
    elif event == "ACTION":
        # ACTION event logic
        plustype = term_mbo.getString("plustype")
        
        if plustype == "QUALITY" or plustype == "TECHNICAL":
            # Make fields readonly and set to false
            term_mbo.setFieldFlag("canedit", MboConstants.READONLY, True)
            term_mbo.setFieldFlag("defaultpo", MboConstants.READONLY, True)
            term_mbo.setValue("canedit", False, MboConstants.NOVALIDATION_AND_NOACTION)
            term_mbo.setValue("defaultpo", False, MboConstants.NOVALIDATION_AND_NOACTION)
        else:
            # Make fields editable
            term_mbo.setFieldFlag("canedit", MboConstants.READONLY, False)
            term_mbo.setFieldFlag("defaultpo", MboConstants.READONLY, False)
    
except Exception as e:
    logger.error("Error in TMG_TERM.PLUSTYPE " + event + ": " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_term.plustype.validate",
    "description": "TMG_TERM Plus Type VALIDATE and ACTION - Prevents plustype changes and controls editability",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCTERMPLUSTYPE_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Prevents changing QUALITY/TECHNICAL plustype if dependencies exist",
            "objectName": "TMG_TERM",
            "attributeName": "PLUSTYPE",
            "event": "VALIDATE"
        },
        {
            "launchPointName": "SCTERMPLUSTYPE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Sets field editability based on plustype value",
            "objectName": "TMG_TERM",
            "attributeName": "PLUSTYPE",
            "event": "ACTION"
        }
    ]
}
