################
# Script: PR Line Ship-To LIST Filter
# Object/Field: PRLINE.TMG_SHIPTO
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: prline.shipto.listfilter.py
#
# Conversion: Converted from TMG_FldPRLineShipTo.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\pr\TMG_FldPRLineShipTo.java
#
# Purpose: Filters address code lookup for ship-to location
#
# Business Logic:
# - Extends FldAddressCode (standard Maximo address validation)
# - Filters addresses to only those for the PR line's site's organization
# - Uses subquery: orgid = (select orgid from site where siteid = :siteid)
#
# PWC Recommendation: Not documented (CC4590163-1 specific)
#
# Launch Points: 1
# - SCPRLINESHIPTO_LIST (PRLINE.TMG_SHIPTO, RETRIEVE_LIST)
#
# Business Case: CC4590163-1 - Address code lookup on TMG_SHIPTO
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2010-10-21  APM                         Original Java implementation (CC4590163-1)
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.prline.shipto.listfilter")

# Get the current MboValue object
mbo_value = mbo

try:
    # Get PRLINE mbo
    prline_mbo = mbo_value.getMbo()
    
    # Get address list
    list_set = mbo_value.getList()
    
    # Filter to addresses in the same organization as the site
    # List criteria: orgid = (select orgid from site where siteid = :siteid)
    list_set.setWhere("orgid = (select orgid from site where siteid = (select siteid from prline where prlinenum = :prlinenum))")
    
except Exception as e:
    logger.error("Error in PRLINE.TMG_SHIPTO list filter: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "prline.shipto.listfilter",
    "description": "PR Line Ship-To LIST Filter - Filters address codes by site organization",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRLINESHIPTO_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters address code lookup to match site's organization",
            "objectName": "PRLINE",
            "attributeName": "TMG_SHIPTO",
            "event": "RETRIEVE_LIST"
        }
    ]
}
