################################################################################
# Script: tmg_specialindlocs.tmg_location.listfilter.py
# Purpose: Filter location list by type for Special Indicator Locations
# Original Java: TMG_FldLocation.java (48 lines)
# Module: 22 - Special Indicators
# Business Area: Special Indicator Location Selection
# TR/PPM: None specified
#
# PWC Analysis:
# - Complexity: Simple
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.TMG_SPECIALINDLOCS.TMG_LOCATION
#
# Business Logic:
# This script filters the location lookup list for Special Indicator Locations
# to show only locations of specific types: COMPONENT, SYSTEM, UNIT, and PLANT.
# The list is further filtered to show only locations for the current user's
# insert site. This ensures that only relevant physical location types are
# available for special indicator assignments.
#
# Key Methods:
# - retrieveList(): Returns filtered list of locations by type and site
#
# Expected Outcome:
# - Returns locations with types: COMPONENT, SYSTEM, UNIT, PLANT
# - Filtered to user's insert site
# - Uses TMG_SPINDLOC domain ID
# - Ensures only valid physical location types are selectable
#
# Conversion Notes:
# - Java used MAXTableDomain with setDomainId("TMG_SPINDLOC")
# - Java used MXServer.getMXServer().getMboSet() for location retrieval
# - Python uses same pattern: get user's insert site, filter by type and site
# - Java used setWhere() for type filter and setQbe() for site filter
# - Python combines filters into single where clause for efficiency
################################################################################

from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.tmg_specialindlocs.tmg_location.listfilter")


def retrieveList(mboValue, mbo):
    # Filter location list to show only specific physical location types
    # for the current user's insert site.
    #
    # Args:
    #   mboValue: The MboValue object for the TMG_LOCATION field
    #   mbo: The current TMG_SPECIALINDLOCS MBO
    #
    # Returns:
    #   MboSetRemote: Filtered list of location records
    
    locSet = None
    
    try:
        # Get user info and insert site
        userInfo = mbo.getUserInfo()
        siteID = userInfo.getInsertSite()
        
        logger.debug("Filtering locations for site: " + str(siteID))
        
        # Get LOCATIONS MboSet from server
        locSet = MXServer.getMXServer().getMboSet("LOCATIONS", userInfo)
        
        # Filter by location type (COMPONENT, SYSTEM, UNIT, PLANT)
        type_filter = "TYPE in ('COMPONENT','SYSTEM','UNIT','PLANT')"
        
        # Add site filter if siteID is available
        if siteID:
            where_clause = type_filter + " and siteid = '" + siteID + "'"
        else:
            where_clause = type_filter
        
        logger.debug("Location filter: " + where_clause)
        
        # Apply filter
        locSet.setWhere(where_clause)
        
        return locSet
        
    except Exception as e:
        logger.error("Error filtering location list: " + str(e))
        if locSet is not None:
            try:
                locSet.close()
            except:
                pass
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "tmg_specialindlocs.tmg_location.listfilter",
    "description": "Filter location list by type for Special Indicator Locations",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSPINDLOC_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_SPECIALINDLOCS",
            "attributeName": "TMG_LOCATION",
            "description": "Filter locations to COMPONENT, SYSTEM, UNIT, PLANT types for current site",
            "retrieveList": True
        }
    ]
}
