# ============================================================================
# Script: mr.action.approvemr.py
# Object: MR
# Launch Point: Action (APPROVEMR)
# 
# Description:
# Approves Material Requisition with Issue Logic processing, PR field copying,
# and issue logic crossover to PR lines
#
# Converted From:
# Java Class: tmg.app.mr.TMG_MR.java
# Methods: approveMR(), call IssueLogic(), copyCustomFieldsToPR(), 
#          crossoverIssuelogicToPRLine(), checkIssueLogicCall()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Material Requisition/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: MR_ACT_APPROVEMR
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: MR
#   Action: APPROVEMR
#
# Script Settings:
#   Script Name: MR.ACT.APPROVEMR
#   Language: python
#   Log Level: DEBUG
#
# Script Variables: None
#
# Usage Examples:
#   Python: mr_mbo.invokeAction("APPROVEMR")
#   Java:   mrMbo.invokeAction("APPROVEMR");
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       SC-4/5.1 Issue Logic Algorithm
#                       2nd Amendment to Issue Logic
#                       CC4872978, PPM 33237, PPM 33616
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer
from tmg.common.issuelogic import TMG_IssueLogicAlgo

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.MR")
className = "mr.action.approvemr"

# Constants
AUTO_APPROVE_CODES = ["T", "J", "G"]  # PPM33237: Auto-approval evaluation codes
VALID_MR_STATUSES = ["WAPPR", "DRAFT"]
REVIEW_STATUS = "REVIEW"
APPR_STATUS = "APPR"
WAPPR_STATUS = "WAPPR"
SNC_ORG = "ORG1"
ITEM_LINETYPE = "ITEM"
MEMO_MAX_LENGTH = 30


def check_issue_logic_call():
    # Check if this MR qualifies for Issue Logic processing.
    #
    # Business Rules (2nd Amendment to SC-4/5.1 Issue Logic Algo):
    # - Only for ORG1 organization
    # - Only if site has TMG_ISLOGICSTATE flag enabled
    # - Part of controlled rollout for Issue Logic feature
    #
    # Returns:
    #   MboRemote: Site MBO if issue logic should run, None otherwise
    logger.debug(className + ": Checking if Issue Logic should be called")
    
    orgid = mbo.getString("ORGID")
    
    # Only process for ORG1 organization
    if orgid.upper() != SNC_ORG:
        logger.debug(className + ": Not " + SNC_ORG + " org, skipping Issue Logic")
        return None
    
    site_set = None
    site = None
    
    try:
        site_set = mbo.getMboSet("SITE")
        
        if not site_set.isEmpty():
            site_mbo = site_set.getMbo(0)
            
            # Check if site is enabled for Issue Logic
            if site_mbo.getBoolean("TMG_ISLOGICSTATE"):
                logger.debug(className + ": Site enabled for Issue Logic")
                site = site_mbo
            else:
                logger.debug(className + ": Site not enabled for Issue Logic")
        
        return site
    
    finally:
        # Note: Don't close site_set here as we return site reference
        # Caller must close the set
        pass


def call_issue_logic(site):
    # Execute Issue Logic algorithm for MR lines.
    #
    # Business Rules (SC-4/5.1 Issue Logic with 2nd Amendment):
    # - Process only WAPPR or DRAFT status MRs
    # - Skip lines already in WAPPR issue logic status (CC4872978)
    # - Handle ITEM lines without STORELOC (use primary storeroom)
    # - Check evaluation codes (T, J, G = auto-approve)
    # - Run TMG_IssueLogicAlgo for eligible items
    #
    # Args:
    #   site: Site MBO for location/storeroom lookups
    #
    # Note:
    #   Changes MR Line TMG_ISSUELOGIC field based on inventory evaluation
    #   PPM 33237: New evaluation codes T, J, G for auto-approval
    logger.debug(className + ": Executing Issue Logic for MR lines")
    
    # Get ASSET for the MR
    asset_set = None
    asset_remote = None
    
    try:
        asset_set = mbo.getMboSet("ASSET")
        
        if asset_set.count() > 0:
            asset_remote = asset_set.getMbo(0)
        
        # Get all MR lines
        mrline_set = mbo.getMboSet("MRLINE")
        
        # Get MR status
        mr_set = mbo.getThisMboSet()
        status = None
        
        if mr_set.count() > 0:
            status = mr_set.getMbo(0).getString("status")
        
        # Only process if status is WAPPR or DRAFT
        if status is None or status.upper() not in VALID_MR_STATUSES:
            logger.debug(className + ": MR status not in " + str(VALID_MR_STATUSES) + ", skipping Issue Logic")
            return
        
        # Process each MR line
        for i in range(mrline_set.count()):
            mrline_remote = mrline_set.getMbo(i)
            
            if mrline_remote is None:
                continue
            
            # CC4872978: Skip lines not in WAPPR issue logic status
            if mrline_remote.getString("TMG_ISSUELOGIC").upper() != WAPPR_STATUS:
                logger.debug(className + ": Skipping line " + 
                           mrline_remote.getString("MRLINENUM") + " - not " + WAPPR_STATUS + " status")
                continue
            
            # 2nd Amendment to Issue Logic: Handle ITEM lines without STORELOC
            itemnum = mrline_remote.getString("ITEMNUM")
            storeloc = ""
            mrline_linetype = mrline_remote.getString("LINETYPE")
            
            # If ITEM line without storeloc, find primary storeroom
            if mrline_linetype.upper() == ITEM_LINETYPE and mrline_remote.getMboValueData("STORELOC").isNull():
                # Find primary storeroom for site
                sqf = SqlFormat(site, "isdefault=1 and siteid=:siteid and type='STOREROOM'")
                storeroom_set = site.getMboSet("$StoreSet", "LOCATIONS", sqf.format())
                
                if not storeroom_set.isEmpty():
                    primary_store = storeroom_set.getMbo(0)
                    
                    # Check if item is stocked in primary storeroom
                    sqf2 = SqlFormat(primary_store, "siteid=:siteid and location=:location and itemnum=:1")
                    sqf2.setObject(1, "INVENTORY", "ITEMNUM", mrline_remote.getString("ITEMNUM"))
                    inventory_set = primary_store.getMboSet("$isStocked", "INVENTORY", sqf2.format())
                    
                    if not inventory_set.isEmpty():
                        inventory_check = inventory_set.getMbo(0)
                        storeloc = inventory_check.getString("LOCATION")
                        
                        # Check evaluation code
                        if inventory_check.getMboValueData("TMG_EVALUATIONCODE").isNull():
                            # No evaluation code = REVIEW
                            mrline_remote.setValue("TMG_ISSUELOGIC", REVIEW_STATUS, MboConstants.NOACCESSCHECK)
                            inventory_set.close()
                            storeroom_set.close()
                            continue
                        
                        eval_code = inventory_check.getString("tmg_evaluationcode").upper()
                        if eval_code in AUTO_APPROVE_CODES:
                            # PPM 33237: Auto-approval evaluation codes
                            mrline_remote.setValue("TMG_ISSUELOGIC", APPR_STATUS, MboConstants.NOACCESSCHECK)
                            inventory_set.close()
                            storeroom_set.close()
                            continue
                    
                    inventory_set.close()
                storeroom_set.close()
            
            # Process item with Issue Logic if asset and itemnum exist
            if itemnum is not None and asset_remote is not None:
                # Check if STORELOC is specified
                if not mrline_remote.getMboValueData("STORELOC").isNull():
                    inventory_check = mrline_remote.getMboSet("INVENTORY").getMbo(0)
                    
                    # Check evaluation codes for auto-approval (PPM 33237)
                    eval_code = inventory_check.getString("tmg_evaluationcode").upper()
                    if eval_code in AUTO_APPROVE_CODES:
                        mrline_remote.setValue("TMG_ISSUELOGIC", APPR_STATUS, MboConstants.NOACCESSCHECK)
                        continue
                    
                    # Use specified storeroom location
                    storeloc = mrline_remote.getString("STORELOC")
                
                # Run Issue Logic algorithm
                logger.debug(className + ": Running Issue Logic for item " + itemnum + 
                           " in location " + storeloc)
                TMG_IssueLogicAlgo.runIssueLogic(mrline_remote, asset_remote, None, itemnum, storeloc)
        
        logger.debug(className + ": Issue Logic processing completed")
    
    finally:
        # Close asset set if opened
        if asset_set is not None:
            asset_set.close()


def copy_custom_fields_to_pr():
    # Copy custom fields from MR and MR Lines to generated PRs and PR Lines.
    #
    # Business Rules:
    # - Copy MR fields to PR: DELIVERTO, DELMETHOD, JOBADD, MEMO (truncated), PRAPPROVER
    # - Copy MR fields to PR Lines: JOBID, OUTAGEID
    # - Ensures consistency between MR and generated PR documents
    # - MEMO field truncated to 30 chars for INTERNALCOMMENT
    #
    # Fields Copied:
    # - MR → PR: TMG_DELIVERTO, TMG_DELMETHOD, TMG_JOBADD, TMG_MEMO→TMG_INTERNALCOMMENT, TMG_PRAPPROVER→TMG_WFAPPRVER
    # - MR → PR Line: TMG_JOBID, TMG_OUTAGEID→TMG_OUTAGENUM
    logger.debug(className + ": Copying custom fields to PR")
    
    pr_set = None
    
    try:
        pr_set = mbo.getMboSet("PR")
        
        if pr_set.isEmpty():
            logger.debug(className + ": No PRs generated, skipping field copy")
            return
        
        # Process each generated PR
        for i in range(pr_set.count()):
            pr = pr_set.getMbo(i)
            
            if pr is None:
                continue
            
            # Copy MR fields to PR
            pr.setValue("TMG_DELIVERTO", mbo.getString("TMG_DELIVERTO"), MboConstants.NOACCESSCHECK)
            pr.setValue("TMG_DELMETHOD", mbo.getString("TMG_DELMETHOD"), MboConstants.NOACCESSCHECK)
            pr.setValue("TMG_JOBADD", mbo.getString("TMG_JOBADD"), MboConstants.NOACCESSCHECK)
            pr.setValue("TMG_WFAPPRVER", mbo.getString("TMG_PRAPPROVER"), MboConstants.NOACCESSCHECK)
            
            # Copy MEMO to INTERNALCOMMENT (truncate if needed)
            memo_value = mbo.getString("TMG_MEMO")
            if memo_value and len(memo_value) > MEMO_MAX_LENGTH:
                memo_value = memo_value[:MEMO_MAX_LENGTH]
            pr.setValue("TMG_INTERNALCOMMENT", memo_value, MboConstants.NOACCESSCHECK)
            
            # Process PR lines
            prline_set = pr.getMboSet("PRLINE")
            
            if not prline_set.isEmpty():
                for x in range(prline_set.count()):
                    prline = prline_set.getMbo(x)
                    
                    if prline is not None:
                        # Copy MR fields to PR lines
                        prline.setValue("TMG_JOBID", mbo.getString("TMG_JOBID"), MboConstants.NOACCESSCHECK)
                        prline.setValue("TMG_OUTAGENUM", mbo.getString("TMG_OUTAGEID"), MboConstants.NOACCESSCHECK)
        
        logger.debug(className + ": Custom fields copied successfully")
    
    finally:
        # Close PR set
        if pr_set is not None:
            pr_set.close()


def crossover_issuelogic_to_pr_line():
    # Copy Issue Logic status from MR Lines to corresponding PR Lines.
    #
    # Business Rules:
    # - Match MRLINE to PRLINE by orgid, siteid, mrnum, mrlinenum
    # - Copy TMG_ISSUELOGIC field value
    # - Ensures Issue Logic decision flows through to purchase documents
    # - Uses shared MboSet for efficient lookup
    logger.debug(className + ": Crossover Issue Logic to PR Lines")
    
    mrline_set = None
    
    try:
        mrline_set = mbo.getMboSet("MRLINE")
        
        if mrline_set.isEmpty():
            logger.debug(className + ": No MR lines, skipping Issue Logic crossover")
            return
        
        # Process each MR line
        for i in range(mrline_set.count()):
            mrline = mrline_set.getMbo(i)
            
            if mrline is None:
                continue
            
            # Find corresponding PR line using shared MboSet
            where_clause = "orgid=:orgid and siteid=:siteid and mrnum=:mrnum and mrlinenum=:mrlinenum"
            prline_set = mrline.getThisMboSet().getSharedMboSet("PRLINE", where_clause)
            
            if not prline_set.isEmpty():
                prline_set.moveFirst()
                
                # Copy Issue Logic status
                issue_logic_value = mrline.getString("TMG_ISSUELOGIC")
                prline_set.setValue("TMG_ISSUELOGIC", issue_logic_value, MboConstants.NOACCESSCHECK)
                
                logger.debug(className + ": Set PR Line Issue Logic to " + issue_logic_value + 
                           " for line " + mrline.getString("MRLINENUM"))
        
        logger.debug(className + ": Issue Logic crossover completed")
    
    finally:
        # Close MR line set
        if mrline_set is not None:
            mrline_set.close()


def approve_mr():
    # Main approval logic for Material Requisition.
    #
    # Workflow:
    # 1. Check if Issue Logic should be called (checkIssueLogicCall)
    # 2. Run Issue Logic if applicable (callIssueLogic)
    # 3. Call parent approveMR (super.approveMR)
    # 4. Crossover Issue Logic to PR lines
    # 5. Copy custom fields to PR
    #
    # Business Impact:
    # - Determines material issue approval levels
    # - Generates Purchase Requisitions
    # - Ensures data integrity between MR and PR
    logger.debug(className + ": Starting MR approval process")
    
    site_set = None
    
    try:
        # Check if Issue Logic should be executed
        site = check_issue_logic_call()
        
        if site is not None:
            # Run Issue Logic algorithm
            call_issue_logic(site)
            
            # Close site set after use
            site_set = mbo.getMboSet("SITE")
            if site_set is not None:
                site_set.close()
        
        # Call parent approveMR method (handled by Maximo)
        # Note: In Python script, parent method is called automatically
        # No explicit super.approveMR() needed
        
        # Post-approval processing
        crossover_issuelogic_to_pr_line()
        copy_custom_fields_to_pr()
        
        logger.debug(className + ": MR approval process completed successfully")
    
    except Exception as e:
        logger.error(className + ": Error during MR approval", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    approve_mr()
    
except Exception as e:
    # Log error and re-raise
    logger.error(className + ": Error approving MR", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MR.ACT.APPROVEMR",
    "description": "MR approval with Issue Logic processing - SC-4/5.1 Algorithm with 2nd Amendment (CC4872978, PPM 33237, PPM 33616)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MR_ACT_APPROVEMR",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Approve MR with Issue Logic, copy fields to PR",
            "objectName": "MR",
            "action": "APPROVEMR"
        }
    ]
}
