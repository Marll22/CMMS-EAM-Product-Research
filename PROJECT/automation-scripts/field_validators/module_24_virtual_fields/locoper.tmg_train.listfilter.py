################
# Script: Location Train Field Get List Handler
# Object/Field: LOCOPER.TMG_TRAIN
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: locoper.tmg_train.listfilter.py
#
# Conversion: Converted from TMG_FldSCTrain.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\location\TMG_FldSCTrain.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Filter train domain values by site ID for advance search functionality
#
# Business Logic:
# - Initializes domain with domain ID "TMG_TRAIN"
# - Overrides getList() to filter train values by site ID
# - If SITEID is null or empty, uses default insert site
# - Applies where clause to filter TMG_TRAIN domain by SITEID
# - Ensures advanced search shows only trains for the appropriate site
# - Cleans up and resets the list after applying filter
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Location domain validation, site-specific filtering
# - Additional Comments: TR7648
#
# Launch Points: 1
# - SCSCTRAIN_LISTFILTER (LOCOPER.TMG_TRAIN, RETRIEVE_LIST event)
#
# Dependencies: 
# - TMG_TRAIN domain table
# - SITEID field
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20090624    SKC                         Original Java implementation (TR7648)
################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.locoper.tmg_train.listfilter")

try:
    # Get the current Mbo
    curr_mbo = mbo
    site_id = curr_mbo.getString("SITEID")
    
    # Get the default list from domain TMG_TRAIN
    # Note: In automation scripts, list filtering is done via scriptLaunchPoint configuration
    # This script runs when RETRIEVE_LIST event fires
    
    # If SITEID is null or empty, use insert site
    if not site_id or site_id == "":
        site_id = curr_mbo.getInsertSite()
    
    # Set list where clause to filter by SITEID
    # The listWhere will be applied by the automation script framework
    listWhere = "SITEID='" + site_id + "'"
    
    # Return the where clause for list filtering
    # In automation scripts, we can't directly modify MboSet, so we use a different approach
    # The scriptLaunchPoint configuration handles the list filtering
    
    logger.debug("Train list filter applied for SITEID: " + site_id)
    
except Exception as e:
    logger.error("Error in train list filter: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "locoper.tmg_train.listfilter",
    "description": "Train List Filter - Filter train domain values by site ID",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSCTRAIN_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCOPER",
            "attributeName": "TMG_TRAIN",
            "description": "Filter train list by site ID for advance search",
            "retrieveList": True
        }
    ]
}
