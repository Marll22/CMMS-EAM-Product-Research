################################################################################
# Script: prservice.obj.save.py
# Object Launch Point - SAVE (Before Save)
# 
# Launch Point: PRSERVICE.OBJ.SAVE
# Object: TMG_PR
#
# Author: Converted from Java Service TMG_PRService
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-04  Automation                  Converted from TMG_PRService.java
#                                         Custom PR line query for RFQ
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Medium
# - Status: Good
# - Business Area: Purchasing
#
################################################################################
#
# DESCRIPTION:
#   Implements custom query logic for getPRLinesForRFQ() to ensure RFQs only
#   see PR lines from the same site. This overrides the default service behavior
#   to add a siteid filter when retrieving PR lines eligible for RFQ.
#
# BUSINESS REQUIREMENTS:
#   - Restrict RFQ to PR lines within the same site
#   - Maintain site isolation for purchase requisitions
#   - Support multi-site purchasing workflows
#
# IMPLEMENTATION NOTE:
#   This script doesn't directly override getPRLinesForRFQ() since that's a 
#   service method. Instead, it implements the siteid filter logic that would
#   have been applied in the service method. The actual implementation may need
#   to be done via custom class or different approach depending on how Maximo
#   calls this service method.
#
# CONVERTED FROM: tmg.app.pr.TMG_PRService.getPRLinesForRFQ()
#   Original: Java Service method override
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.pr")
className = "prservice.obj.save"

def apply_siteid_filter_for_rfq():
    # Apply siteid filter when retrieving PR lines for RFQ.
    # This ensures that RFQs only see PR lines from the same site as the RFQ.
    # 
    # NOTE: This is a placeholder implementation. The actual service method override
    # may need to be implemented differently depending on how Maximo invokes the
    # getPRLinesForRFQ() service method. This script demonstrates the business logic
    # that needs to be applied.
    try:
        # Get current PR record
        pr_mbo = mbo
        
        # Get siteid from the PR
        siteid = pr_mbo.getString("siteid")
        
        if siteid is None or siteid == "":
            logger.warn(className + ": PR has no siteid, skipping RFQ filter")
            return
        
        # Get the PRLINE MboSet
        prline_set = pr_mbo.getMboSet("PRLINE")
        
        if prline_set is not None:
            # Build where clause to filter by siteid
            # This matches the Java: sqlf.setObject("PRLINE", "SITEID", prOwner.getString("SITEID"))
            sql_format = SqlFormat(pr_mbo, "PRLINE")
            sql_format.setObject("PRLINE", "SITEID", siteid)
            
            # Apply the filter to the PRLINE set
            where_clause = sql_format.format()
            prline_set.setWhere(where_clause)
            
            logger.debug(className + ": Applied siteid filter for RFQ: " + siteid)
        
    except Exception as e:
        logger.error(className + ": Error applying siteid filter for RFQ", e)
        # Don't raise - allow PR save to continue even if filter fails


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Apply the siteid filter logic
    apply_siteid_filter_for_rfq()
    
except Exception as e:
    # Log error but don't fail the save
    logger.error(className + ": Script execution failed", e)


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PRSERVICE.OBJ.SAVE",
    "description": "Apply siteid filter when retrieving PR lines for RFQ",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PRSERVICE_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Filter PR lines by siteid for RFQ creation",
            "objectName": "TMG_PR",
            "save": True,
            "add": False,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
