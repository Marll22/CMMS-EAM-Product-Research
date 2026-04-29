# ============================================================================
# Script: feedbacklog.action.createfeedbacklogdetails.py
# Object: TMG_FEEDBKLOG
# Launch Point: Action (CREATEFEEDBACKLOGDETAILS)
# 
# Description:
# Process Feedback Details multiselect dialog - copies selected feedback
# details to feedback log details and determines grade
#
# Converted From:
# Java Class: tmg.app.workorder.TMG_FeedBackLog.java
# Method: createFeedBackLogDetails()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_FEEDBKLOG_ACT_CREATEFEEDBACKLOGDETAILS
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: TMG_FEEDBKLOG
#   Action: CREATEFEEDBACKLOGDETAILS
#
# Script Settings:
#   Script Name: TMG_FEEDBKLOG.ACT.CREATEFEEDBACKLOGDETAILS
#   Language: python
#   Log Level: DEBUG
#
# Script Variables:
#   Variable Name: tmg_feedbkdetailSet
#   Binding Type: INPARAM
#   Binding Value: tmg_feedbkdetailSet
#   Description: MboSet of selected TMG_FDBKDETAILS records
#   Type: MboSet
#   Access: READONLY
#
# Usage Examples:
#   Python: mbo.invokeAction("CREATEFEEDBACKLOGDETAILS", feedbkdetail_set)
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       PPM33182: Process feedback details multiselect
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEEDBKLOG")
className = "feedbacklog.action.createfeedbacklogdetails"


def create_feedback_log_details():
    # Process Feedback Details multiselect dialog.
    #
    # Copies selected TMG_FDBKDETAILS rows to TMG_FDBKLOGDETAILS and sets
    # feedback categories and grade based on detail category.
    #
    # Business Rules (PPM33182):
    # - Grade is unacceptable if CAT1 or CAT2 or 3+ CAT3's
    # - Grade is acceptable-with-comments if only 1 or 2 CAT3's
    # - Takes two threes to be AWC (Acceptable with Comments)
    # - Don't add duplicates
    #
    # Grading Logic:
    #   CAT1 (Critical): Immediate unacceptable
    #   CAT2 (Major): Immediate unacceptable
    #   CAT3 (Minor): 1-2 occurrences = AWC, 3+ = Unacceptable
    
    logger.debug(className + ": Creating feedback log details from selection")
    
    # Get selected feedback detail set
    tmg_feedbkdetail_set = scriptVariables.get("tmg_feedbkdetailSet")
    
    if tmg_feedbkdetail_set is None:
        logger.error(className + ": tmg_feedbkdetailSet parameter is required")
        raise Exception("tmg_feedbkdetailSet parameter is required")
    
    # Check if any records selected
    result_size = len(tmg_feedbkdetail_set.getSelection())
    
    if result_size == 0:
        logger.debug(className + ": No records selected, returning")
        return
    
    # Reset to selected records only
    tmg_feedbkdetail_set.resetWithSelection()
    
    threes = 0  # Count of CAT3 occurrences
    existing_details = []  # List to track existing details (avoid duplicates)
    
    tmg_feedbklogdetail_set = None
    
    try:
        # Get existing feedback log details
        tmg_feedbklogdetail_set = mbo.getMboSet("TMG_FDBKLOGDETAILS")
        
        # Count existing CAT3 details and build list of existing detail IDs
        for i in range(tmg_feedbklogdetail_set.count()):
            feedbklogdetail = tmg_feedbklogdetail_set.getMbo(i)
            
            if feedbklogdetail is None:
                continue
            
            # Count CAT3 details already saved (unless marked for delete)
            if (feedbklogdetail.getString("tmg_feedbkcat") == "CAT3" and 
                not feedbklogdetail.toBeDeleted()):
                threes = threes + 1
            
            # Add to existing details list to avoid duplicates
            existing_details.append(feedbklogdetail.getString("tmg_fdbkdetid"))
        
        # Process selected detail records - create logdetail records
        for i in range(tmg_feedbkdetail_set.count()):
            feedbkdetail = tmg_feedbkdetail_set.getMbo(i)
            
            if feedbkdetail is None:
                continue
            
            # PPM33182: Don't add duplicates
            fdbk_det_id = feedbkdetail.getString("tmg_fdbkdetid")
            
            if fdbk_det_id in existing_details:
                logger.debug(className + ": Skipping duplicate detail ID: " + fdbk_det_id)
                continue
            
            # Create new feedback log detail
            tmg_feedbklogdetail = tmg_feedbklogdetail_set.add()
            
            # Copy fields from feedback detail
            tmg_feedbklogdetail.setValue("siteid", mbo.getString("siteid"), 
                                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            tmg_feedbklogdetail.setValue("tmg_wonum", mbo.getString("tmg_wonum"), 
                                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            tmg_feedbklogdetail.setValue("tmg_feedbklogid", mbo.getString("tmg_feedbklogid"), 
                                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            tmg_feedbklogdetail.setValue("tmg_feedbktype", "PostExec", 
                                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            tmg_feedbklogdetail.setValue("tmg_fdbkdetid", fdbk_det_id, 
                                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            tmg_feedbklogdetail.setValue("tmg_feedbkcat", feedbkdetail.getString("tmg_feedbkcat"), 
                                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Set categories and grade in parent tmg_feedbklog
            feedbk_cat = feedbkdetail.getString("tmg_feedbkcat")
            
            if feedbk_cat == "CAT1":
                # CAT1 (Critical) = Immediate Unacceptable
                mbo.setValue("tmg_wrkpkcat1", True, 
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                mbo.setValue("tmg_wrkpkgrade", "Unacceptable", 
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                logger.debug(className + ": CAT1 detail added - grade set to Unacceptable")
            
            elif feedbk_cat == "CAT2":
                # CAT2 (Major) = Immediate Unacceptable
                mbo.setValue("tmg_wrkpkcat2", True, 
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                mbo.setValue("tmg_wrkpkgrade", "Unacceptable", 
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                logger.debug(className + ": CAT2 detail added - grade set to Unacceptable")
            
            elif feedbk_cat == "CAT3":
                # CAT3 (Minor) = Count and determine grade
                mbo.setValue("tmg_wrkpkcat3", True, 
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                
                # Count new CAT3 details
                threes = threes + 1
                
                # PPM33182: Takes two threes to be AWC
                if mbo.getString("tmg_wrkpkgrade") == "Acceptable" and threes > 1:
                    mbo.setValue("tmg_wrkpkgrade", "Acceptable with Comments", 
                               MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    logger.debug(className + ": CAT3 count: " + str(threes) + " - grade set to Acceptable with Comments")
        
        # If 3 or more CAT3s, set to Unacceptable
        if threes > 2:
            mbo.setValue("tmg_wrkpkgrade", "Unacceptable", 
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            logger.debug(className + ": CAT3 count: " + str(threes) + " (3+) - grade set to Unacceptable")
        
        logger.debug(className + ": Feedback log details created successfully")
    
    finally:
        # Close feedback log detail set
        if tmg_feedbklogdetail_set is not None:
            tmg_feedbklogdetail_set.close()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    create_feedback_log_details()

except Exception as e:
    logger.error(className + ": Error creating feedback log details", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_FEEDBKLOG.ACT.CREATEFEEDBACKLOGDETAILS",
    "description": "Process feedback details multiselect dialog - PPM33182",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_FEEDBKLOG_ACT_CREATEFEEDBACKLOGDETAILS",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Copy selected feedback details and determine grade",
            "objectName": "TMG_FEEDBKLOG",
            "action": "CREATEFEEDBACKLOGDETAILS"
        }
    ],
    "scriptVariables": [
        {
            "varname": "tmg_feedbkdetailSet",
            "vartype": "IN",
            "description": "MboSet of selected TMG_FDBKDETAILS records",
            "bindingType": "INPARAM",
            "bindingValue": "tmg_feedbkdetailSet",
            "noAccessCheck": False,
            "noValidation": False
        }
    ]
}
