################################################################################
# Script: pm.parent.listfilter.py
# Purpose: Filter PM Parent list based on PLUSISFREQ flag
# Original Java: TMG_FldPMParent.java (128 lines)
# Module: 20 - PM (Preventive Maintenance)
# Business Area: Preventive Maintenance Parent PM Selection
# TR/PPM: None specified
#
# PWC Analysis:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.PM.PARENT
#
# Business Logic:
# This script filters the list of available parent PM records based on the 
# PLUSISFREQ (Plus Frequency) flag on the current PM record. When PLUSISFREQ 
# is false, the list is filtered to exclude frequency-based PM records 
# (PLUSISFREQ = 0), showing only non-frequency parent PMs. When PLUSISFREQ 
# is true, all parent PM records are shown without restriction.
#
# Key Methods:
# - getList(): Retrieves and filters parent PM list based on PLUSISFREQ flag
#
# Expected Outcome:
# - When PLUSISFREQ=true: Returns unfiltered list of all parent PMs
# - When PLUSISFREQ=false: Returns filtered list excluding frequency-based PMs
#   (adds "PLUSISFREQ = 0 and" to where clause)
# - Ensures proper PM parent selection based on frequency requirements
#
# Conversion Notes:
# - Java used resetQbe() + setWhere() pattern for list filtering
# - Python uses same pattern: get existing where, prepend filter, reset & set
# - PLUSISFREQ boolean flag checked on current MBO
# - Uses MboConstants for list relationship flags
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.pm.parent.listfilter")


def retrieveList(mboValue, mbo):
    # Filter the list of parent PM records based on PLUSISFREQ flag.
    # When PLUSISFREQ is false, excludes frequency-based PM records by adding
    # "PLUSISFREQ = 0 and" to the where clause. When true, returns all records.
    #
    # Args:
    #   mboValue: The MboValue object for the PARENT field
    #   mbo: The current PM MBO
    #
    # Returns:
    #   MboSetRemote: Filtered list of parent PM records
    
    mboset = None
    
    try:
        # Get the default list from the relationship
        mboset = mboValue.getList()
        
        if mboset is None:
            logger.debug("No parent PM list available")
            return None
        
        # Check PLUSISFREQ flag on current PM
        plusisfreq = mbo.getBoolean("PLUSISFREQ")
        
        if plusisfreq:
            # Return unfiltered list when PLUSISFREQ is true
            logger.debug("PLUSISFREQ is true, returning all parent PMs")
            return mboset
        else:
            # Filter out frequency-based PMs when PLUSISFREQ is false
            existing_where = mboset.getCompleteWhere()
            logger.debug("Original where clause: " + str(existing_where))
            
            # Prepend PLUSISFREQ filter
            filter_clause = "PLUSISFREQ = 0 and "
            new_where = filter_clause + (existing_where if existing_where else "")
            
            logger.debug("Filtered where clause: " + new_where)
            
            # Reset QBE and apply new where clause
            mboset.resetQbe()
            mboset.setWhere(new_where)
            
            return mboset
            
    except Exception as e:
        logger.error("Error filtering parent PM list: " + str(e))
        if mboset is not None:
            try:
                mboset.close()
            except:
                pass
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "pm.parent.listfilter",
    "description": "Filter PM Parent list based on PLUSISFREQ flag",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPMPARENT_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PM",
            "attributeName": "PARENT",
            "description": "Filter parent PM list excluding frequency-based PMs when PLUSISFREQ is false",
            "retrieveList": True
        }
    ]
}
