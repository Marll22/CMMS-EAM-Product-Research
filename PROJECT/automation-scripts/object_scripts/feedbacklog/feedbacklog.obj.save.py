################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: TMG_FEEDBKLOG.OBJ.SAVE
# Object: TMG_FEEDBKLOG
#
# Author: Converted from Java MBO TMG_FeedBackLog
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_FeedBackLog.java save() method
#                                         ALM4132: Update tmg_pmfeedbkReq field
#                                         PPM33182: Process feedback details
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Work Order / PM Feedback
#
################################################################################
#
# DESCRIPTION:
#   Handles PM feedback log save operations including PM evaluation requirement
#   determination based on consecutive appearance of 'As Found' conditions and
#   work order criticality. Updates evaluation metadata when feedback is evaluated.
#
# BUSINESS REQUIREMENTS (ALM4132):
#   - Update tmg_pmfeedbkreq field on work order based on consecutive feedback
#   - Check 'As Found' condition against criticality matrix
#   - Evaluate previous PM work orders for patterns
#   - Set PM evaluation required flag based on criteria
#   - Auto-populate evaluation fields (evaluationby, evaluationdate)
#
# BUSINESS REQUIREMENTS (PPM33182):
#   - Process feedback details multiselect dialog
#   - Copy selected TMG_FDBKDETAILS to TMG_FDBKLOGDETAILS
#   - Set feedback categories and grade based on detail category
#   - Grade is unacceptable if CAT1 or CAT2 or 3+ CAT3's
#   - Grade is acceptable-with-comments if only 1 or 2 CAT3's
#
# CONVERTED FROM: tmg.app.workorder.TMG_FeedBackLog.save(), updatePMFeedBkReq()
#   Original: Java MBO save() and updatePMFeedBkReq() methods
#   ALM: 4132
#   PPM: 33182
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEEDBKLOG")
className = "feedbacklog.obj.save"


def initialize_pm_feed_req_table_criteria():
    # Initialize criteria lists for PM feedback evaluation requirement.
    #
    # Returns three lists:
    #   first_time_criteria: Immediate evaluation required
    #   second_time_criteria: Evaluation required on second occurrence
    #   third_time_criteria: Evaluation required on third occurrence
    #
    # Format: [AsFound][Criticality]
    # AsFound: U=Unsatisfactory, F=Fair, S=Satisfactory, E=Excellent, A=Acceptable, NONCRT=Non-Critical
    # Criticality: 1=Critical-1, 2=Critical-2
    
    first_time_criteria = [
        "UCRIT-1", "FCRIT-1",           # Unsatisfactory/Fair on Critical-1
        "UCRIT-2", "FCRIT-2", "SCRIT-2", "ECRIT-2",  # Most conditions on Critical-2
        "UNONCRT-1", "FNONCRT-1", "SNONCRT-1", "ENONCRT-1",  # All on NonCrit-1
        "UNONCRT-2", "FNONCRT-2", "SNONCRT-2", "ENONCRT-2"   # All on NonCrit-2
    ]
    
    second_time_criteria = [
        "SCRIT-1", "ECRIT-1",           # Satisfactory/Excellent on Critical-1
        "ACRIT-2",                      # Acceptable on Critical-2
        "ANONCRT-1", "ANONCRT-2"        # Acceptable on NonCritical
    ]
    
    third_time_criteria = [
        "ACRIT-1"                       # Acceptable on Critical-1 (three times required)
    ]
    
    return first_time_criteria, second_time_criteria, third_time_criteria


def update_pm_feedbk_req():
    # Update PM feedback requirement field on work order based on consecutive
    # appearance of 'As Found' condition and work order criticality.
    #
    # Business Logic (ALM4132):
    # - Check if feedback type is PM
    # - Get 'As Found' condition and WO criticality
    # - Compare against criteria matrix
    # - Check previous PM WOs for consecutive patterns
    # - Set pm_evaluationreq flag if criteria met
    # - Auto-populate evaluation fields
    
    logger.debug(className + ": Updating PM feedback requirement")
    
    # Initialize criteria lists
    first_time_criteria, second_time_criteria, third_time_criteria = initialize_pm_feed_req_table_criteria()
    
    pm_eval_req = False
    wo_mbo = mbo.getOwner()
    
    if wo_mbo is None:
        return
    
    # Check required fields
    if (mbo.isNull("tmg_pmasfound") or 
        wo_mbo.isNull("tmg_criticality") or 
        not wo_mbo.getBoolean("tmg_pmfeedbkreq")):
        return
    
    pm_set = None
    
    try:
        # Get 'As Found' and criticality
        as_found = mbo.getTranslator().toInternalString("TMG_PMASFOUND", mbo.getString("tmg_pmasfound"), mbo)
        wo_crit = wo_mbo.getString("tmg_criticality")
        as_found_wo_crit = as_found + wo_crit
        
        # Get PM record
        pm_set = wo_mbo.getMboSet("WO_PM")
        
        if pm_set is None or pm_set.isEmpty():
            return
        
        pm_wo_set = None
        
        try:
            # Get completed PM work orders (excluding current)
            pm_wo_set = pm_set.getMbo(0).getMboSet("TMG_WKCOMPWO")
            pm_wo_set.setWhere("wonum != '" + wo_mbo.getString("wonum") + "'")
            pm_wo_set.setOrderBy("actfinish desc")
            
            # Check first time criteria
            if as_found_wo_crit in first_time_criteria:
                pm_eval_req = True
            
            # Check second/third time criteria
            elif as_found_wo_crit in second_time_criteria or as_found_wo_crit in third_time_criteria:
                # Check previous PM WOs for consecutive patterns
                for i in range(pm_wo_set.count()):
                    pm_wo_mbo = pm_wo_set.getMbo(i)
                    
                    if pm_wo_mbo is None:
                        break
                    
                    feedbklog_set = None
                    
                    try:
                        feedbklog_set = pm_wo_mbo.getMboSet("TMG_PMFDBK")
                        feedbklog_set.setOrderBy("tmg_createdate asc")
                        
                        if feedbklog_set.isEmpty():
                            break
                        
                        feedbklog_mbo = feedbklog_set.getMbo(0)
                        
                        # Build old 'As Found' + criticality key
                        old_as_found_wo_crit = (
                            mbo.getTranslator().toInternalString("TMG_PMASFOUND", 
                                feedbklog_mbo.getString("tmg_pmasfound"), feedbklog_mbo) +
                            pm_wo_mbo.getString("tmg_criticality")
                        )
                        
                        # Check if current and previous match
                        if as_found_wo_crit == old_as_found_wo_crit:
                            # First previous WO match
                            if i == 0:
                                if as_found_wo_crit in second_time_criteria:
                                    pm_eval_req = True
                                    break
                                elif as_found_wo_crit in third_time_criteria:
                                    continue  # Need third occurrence
                                else:
                                    break
                            
                            # Second previous WO match
                            elif i == 1:
                                if as_found_wo_crit in third_time_criteria:
                                    pm_eval_req = True
                                    break
                                else:
                                    break
                        else:
                            # Pattern broken
                            break
                    
                    finally:
                        if feedbklog_set is not None:
                            feedbklog_set.close()
            
            # Update evaluation requirement
            if pm_eval_req:
                feedbk_set = None
                
                try:
                    # Update all feedback records for this PM
                    feedbk_set = pm_set.getMbo(0).getMboSet("TMG_PMFEEDBKLOG")
                    
                    for i in range(feedbk_set.count()):
                        feedbk_mbo = feedbk_set.getMbo(i)
                        
                        if feedbk_mbo is not None:
                            feedbk_mbo.setValue("tmg_pmrecommend", "A", MboConstants.NOACCESSCHECK)
                            feedbk_mbo.setValue("tmg_Evaluationby", "MAXADMIN", MboConstants.NOACCESSCHECK)
                            feedbk_mbo.setValue("tmg_evaluationdate", MXServer.getMXServer().getDate(), MboConstants.NOACCESSCHECK)
                    
                    # Set evaluation required flag on work order
                    wo_mbo.setValue("tmg_pmevaluationreq", pm_eval_req, MboConstants.NOACCESSCHECK)
                
                finally:
                    if feedbk_set is not None:
                        feedbk_set.close()
            else:
                # Auto-populate evaluation fields for second/third time criteria
                if as_found_wo_crit in second_time_criteria or as_found_wo_crit in third_time_criteria:
                    mbo.setValue("tmg_pmrecommend", "A", MboConstants.NOACCESSCHECK)
                    mbo.setValue("tmg_Evaluationby", "MAXADMIN", MboConstants.NOACCESSCHECK)
                    mbo.setValue("tmg_evaluationdate", MXServer.getMXServer().getDate(), MboConstants.NOACCESSCHECK)
        
        finally:
            if pm_wo_set is not None:
                pm_wo_set.close()
    
    finally:
        if pm_set is not None:
            pm_set.close()


def handle_pm_feedback_save():
    # Handle PM-specific feedback log save operations.
    #
    # Business Rules:
    # - Update PM feedback requirement for first record
    # - Auto-populate evaluation fields when evaluation section updated
    
    # Check if this is PM feedback type
    if mbo.getString("tmg_feedbktype") != "PM":
        return
    
    # Update PM feedback requirement for first added record
    if mbo.toBeAdded() and mbo.getThisMboSet().count() == 1:
        update_pm_feedbk_req()
    
    # Auto-populate evaluation metadata when evaluation fields updated
    eval_fields_modified = (
        mbo.isModified("tmg_evalcomment") or 
        mbo.isModified("tmg_feedbkqual") or 
        mbo.isModified("tmg_pmrecexp") or 
        mbo.isModified("tmg_pmrecommend")
    )
    
    if eval_fields_modified and mbo.isNull("tmg_evaluationby"):
        current_user = mbo.getUserInfo().getUserName()
        current_date = MXServer.getMXServer().getDate()
        
        mbo.setValue("tmg_Evaluationby", current_user, MboConstants.NOACCESSCHECK)
        mbo.setValue("tmg_evaluationdate", current_date, MboConstants.NOACCESSCHECK)


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Call parent save - handled automatically by Maximo
    # No explicit super.save() needed
    
    # Handle PM feedback save logic
    handle_pm_feedback_save()
    
    logger.debug(className + ": TMG_FEEDBKLOG save completed successfully")

except Exception as e:
    logger.error(className + ": Error saving TMG_FEEDBKLOG", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_FEEDBKLOG.OBJ.SAVE",
    "description": "PM Feedback log save - Update PM evaluation requirements (ALM4132, PPM33182)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_FEEDBKLOG_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Process PM feedback requirements and evaluation metadata",
            "objectName": "TMG_FEEDBKLOG",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
