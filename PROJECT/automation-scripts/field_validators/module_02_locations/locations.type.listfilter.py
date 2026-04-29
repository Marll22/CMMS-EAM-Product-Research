################
# Script: Location Type Field Get List Handler
# Object/Field: LOCATIONS.TYPE
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: locations.type.listfilter.py
#
# Conversion: Converted from TMG_FldLocType.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\location\TMG_FldLocType.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Filter location type values by organization ID for advance search
#
# Business Logic:
# - Extends FldLocType to add custom getList() filtering
# - Overrides getList() to apply organization-specific filter
# - If orgid is 'ORG1', filters list to show only 'ORG1' organization types
# - If orgid is NOT 'ORG1', filters list to show only types where orgid is null (global types)
# - Ensures advanced search displays appropriate location types for organization context
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Location management, organization-specific filtering
# - Additional Comments: TR3302
#
# Launch Points: 1
# - SCLOCTYPE_LISTFILTER (LOCATIONS.TYPE, RETRIEVE_LIST event)
#
# Dependencies: 
# - LOCTYPE table (location types)
# - Organization ID field
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20090622    SKC                         Original Java implementation (TR3302)
################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.locations.type.listfilter")

try:
    # Get the current location Mbo
    curr_mbo = mbo
    org_id = curr_mbo.getString("orgid")
    
    # Build where clause based on organization ID
    if org_id and org_id.upper() == "ORG1":
        # For ORG1 organization, show only ORG1 types
        list_where = "orgid = 'ORG1'"
        logger.debug("Location type list filtered for ORG1 organization")
    else:
        # For all other organizations, show only types where orgid is null (global types)
        list_where = "orgid is null"
        logger.debug("Location type list filtered for global types (orgid is null)")
    
    # The listWhere clause will be applied by the automation script framework
    # This script sets the filter criteria for the RETRIEVE_LIST event
    
except Exception as e:
    logger.error("Error in location type list filter: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "locations.type.listfilter",
    "description": "Location Type List Filter - Filter location types by organization ID",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLOCTYPE_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCATIONS",
            "attributeName": "TYPE",
            "description": "Filter location type list by organization (ORG1 vs global types)",
            "retrieveList": True
        }
    ]
}
