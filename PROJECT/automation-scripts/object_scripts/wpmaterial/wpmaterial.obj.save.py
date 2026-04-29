################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: WPMATERIAL.OBJ.SAVE
# Object: WPMATERIAL
#
# Author: Converted from Java MBO TMG_WPMaterial
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_WPMaterial.java save/customSave
#                                         TR17927: Trigger issue logic on save
#                                         TR20710: Issue logic for permit work orders
#                                         ALM3269: Support for permit WOs
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Work Order / Material Planning
#
################################################################################
#
# DESCRIPTION:
#   Handles WPMATERIAL record save and triggers issue logic for owning work order.
#   Supports regular work orders, permit work orders, and Primavera activities.
#
# BUSINESS REQUIREMENTS (TR17927):
#   - Call save on owning TMG_PlusWO to trigger issue logic
#   - Skip for PRLINE owners (Clarify 4646007-1)
#   - Support PlusPermit work orders (ALM3269)
#   - Support Primavera activities
#   - Run issue logic calculation when material saved
#
# CONVERTED FROM: tmg.app.workorder.TMG_WPMaterial.customSave()
#   Original: Java MBO save() and customSave() methods
#   TR: TR17927, TR20710
#   ALM: 3269
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.WPMATERIAL")
className = "wpmaterial.obj.save"

# Constants
AUTO_APPROVE_CODES = ["T", "J", "G"]  # PPM33237: Auto-approval evaluation codes
REVIEW_STATUS = "REVIEW"
APPR_STATUS = "APPR"
WAPPR_STATUS = "WAPPR"


def check_call_to_issue_logic():
    # Custom method to determine if issue logic should be calculated for the WO.
    # Done for 2nd amendment to Issue Logic Algorithm.
    #
    # Business Rules:
    # - Only for ORG1 organization
    # - Only if site has TMG_ISLOGICSTATE flag enabled
    # - Part of controlled rollout for issue logic feature
    
    logger.debug(className + ": Checking if issue logic should be called")
    
    # Only process for ORG1 organization
    if mbo.getString("ORGID").upper() != "ORG1":
        logger.debug(className + ": Not ORG1 org, skipping issue logic")
        return
    
    site_set = None
    
    try:
        # Get site with matching orgid and siteid
        from psdi.mbo import SqlFormat
        
        sqf = SqlFormat(mbo, "orgid=:orgid and siteid=:siteid")
        site_set = mbo.getMboSet("$RetrieveSite", "SITE", sqf.format())
        
        if not site_set.isEmpty():
            site = site_set.getMbo(0)
            
            # Check if site is enabled for issue logic
            if site.getBoolean("TMG_ISLOGICSTATE"):
                logger.debug(className + ": Site enabled for issue logic")
                call_issue_logic(site)
            else:
                logger.debug(className + ": Site not enabled for issue logic")
    
    finally:
        # Close site set
        if site_set is not None:
            site_set.close()


def call_issue_logic(site):
    # Method to run the issue logic during Work order Planning before any item
    # is saved so that proper Issue Logic status is assigned for the item.
    #
    # Business Rules (SC-4/5.1 Issue Logic with 2nd Amendment):
    # - Only process WAPPR status work orders
    # - Skip if TMG_ISSUELOGIC already set (2nd amendment)
    # - Handle direct req without location (use primary storeroom)
    # - Check evaluation codes (T, J, G = auto-approve) PPM33237
    # - Set REVIEW if no evaluation code
    # - Run TMG_IssueLogicAlgo for eligible items
    # - Support for work orders without assets (PPM37442)
    
    logger.debug(className + ": Executing issue logic for WPMaterial")
    
    from tmg.common.issuelogic import TMG_IssueLogicAlgo
    from psdi.mbo import SqlFormat
    
    # Get the work order (may be nested for tasks)
    wo_mbo = mbo.getOwner().getOwner()
    
    if wo_mbo is None:
        wo_mbo = mbo.getOwner()
    
    if wo_mbo is None:
        logger.debug(className + ": No work order found")
        return
    
    asset_set = None
    
    try:
        # Get asset for work order
        asset_set = wo_mbo.getMboSet("ASSET")
        asset_remote = None
        
        # Get work order status
        status = wo_mbo.getTranslator().toInternalString("WOSTATUS", wo_mbo.getString("status"))
        
        if not asset_set.isEmpty():
            asset_remote = asset_set.getMbo(0)
        else:
            # PPM37442: No asset - set to REVIEW if WAPPR and TMG_ISSUELOGIC empty
            if status.upper() == "WAPPR" and mbo.getString("TMG_ISSUELOGIC") == "":
                mbo.setValue("TMG_ISSUELOGIC", "REVIEW", MboConstants.NOACCESSCHECK)
                logger.debug(className + ": No asset - set TMG_ISSUELOGIC to REVIEW")
                return
        
        storeloc = ""
        
        # Only process if work order is WAPPR status
        if status.upper() == "WAPPR" and asset_remote is not None:
            # 2nd amendment to Issue Logic: Skip if already evaluated
            if mbo.getString("TMG_ISSUELOGIC") != "":
                logger.debug(className + ": Issue logic already set, skipping")
                return
            
            # Handle direct requisition without location
            if mbo.getBoolean("DIRECTREQ"):
                # Find primary storeroom
                sqf = SqlFormat(site, "isdefault=1 and siteid=:siteid and type='STOREROOM'")
                storeroom_set = site.getMboSet("$PrimaryStore", "LOCATIONS", sqf.format())
                
                if not storeroom_set.isEmpty():
                    primary_store = storeroom_set.getMbo(0)
                    
                    # Check if item is stocked in primary storeroom
                    sqf2 = SqlFormat(primary_store, "siteid=:siteid and location=:location and itemnum=:1")
                    sqf2.setObject(1, "INVENTORY", "ITEMNUM", mbo.getString("ITEMNUM"))
                    inventory_set = primary_store.getMboSet("$isStocked", "INVENTORY", sqf2.format())
                    
                    if not inventory_set.isEmpty():
                        inventory = inventory_set.getMbo(0)
                        storeloc = inventory.getString("LOCATION")
                        
                        # Check evaluation code
                        if inventory.getMboValueData("TMG_EVALUATIONCODE").isNull():
                            # No evaluation code = REVIEW
                            mbo.setValue("TMG_ISSUELOGIC", REVIEW_STATUS, MboConstants.NOACCESSCHECK)
                            inventory_set.close()
                            storeroom_set.close()
                            return
                        elif inventory.getString("TMG_EVALUATIONCODE").upper() in AUTO_APPROVE_CODES:
                            # PPM33237: Auto-approval evaluation codes
                            mbo.setValue("TMG_ISSUELOGIC", APPR_STATUS, MboConstants.NOACCESSCHECK)
                            inventory_set.close()
                            storeroom_set.close()
                            return
                    
                    inventory_set.close()
                storeroom_set.close()
            
            # Check if issue logic re-run is required
            item_num = mbo.getString("ITEMNUM")
            issue_logic_status = mbo.getString("TMG_ISSUELOGIC")
            
            # Issue Logic re-run is not required if status is ONE-TIME or REJECT
            if issue_logic_status in ["ONE-TIME", "REJECT"]:
                logger.debug(className + ": Issue logic is " + issue_logic_status + ", skipping rerun")
                return
            
            # If location is specified, check evaluation code
            if not mbo.getMboValueData("LOCATION").isNull():
                inventory_check = mbo.getMboSet("TMG_INVENTORY").getMbo(0)
                storeloc = inventory_check.getString("LOCATION")
                
                # TR21179: Set to Review if evaluation code is null
                if inventory_check.getMboValueData("TMG_EVALUATIONCODE").isNull():
                    mbo.setValue("TMG_ISSUELOGIC", "REVIEW", MboConstants.NOACCESSCHECK)
                    logger.debug(className + ": No evaluation code - set to REVIEW")
                    return
                
                # Check for auto-approve codes (PPM33237)
                eval_code = inventory_check.getString("tmg_evaluationcode").upper()
                if eval_code in ["T", "J", "G"]:
                    mbo.setValue("TMG_ISSUELOGIC", "APPR", MboConstants.NOACCESSCHECK)
                    logger.debug(className + ": Auto-approve code " + eval_code + " - set to APPR")
                    return
            
            # Run Issue Logic algorithm
            logger.debug(className + ": Running Issue Logic algorithm")
            TMG_IssueLogicAlgo.runIssueLogic(mbo, asset_remote, None, item_num, storeloc)
    
    finally:
        # Close asset set
        if asset_set is not None:
            asset_set.close()


def custom_save():
    # Custom save method to update owning work order and trigger issue logic.
    #
    # Business Rules:
    # - Skip for PRLINE owners (Clarify 4646007-1)
    # - Call save on TMG_PlusWO to trigger issue logic (TR17927)
    # - Support PlusPermit work orders (ALM3269, TR20710)
    # - Support Primavera activities
    
    logger.debug(className + ": Custom save processing")
    
    wo_mbo = mbo.getOwner()
    
    if wo_mbo is None:
        return
    
    mbo_name = wo_mbo.getName()
    
    # Clarify case 4646007-1: Skip for PRLINE to avoid MXException
    if mbo_name.upper() == "PRLINE":
        logger.debug(className + ": Owner is PRLINE, skipping custom save")
        return
    
    # TR17927: Call save on owning WO to trigger issue logic
    # Check object type by class name to avoid import dependencies
    wo_class = wo_mbo.getClass().getName()
    
    if "TMG_PlusWO" in wo_class:
        logger.debug(className + ": Saving TMG_PlusWO to trigger issue logic")
        wo_mbo.save()
    elif "PlusPermit" in wo_class:
        logger.debug(className + ": Processing issue logic for PlusPermit")
        check_call_to_issue_logic()
    elif "TMG_PSSPVWOActivity" in wo_class:
        logger.debug(className + ": Processing issue logic for Primavera activity")
        check_call_to_issue_logic()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Call parent save - handled automatically by Maximo
    # No explicit super.save() needed
    
    # Run custom save logic
    custom_save()
    
    logger.debug(className + ": WPMATERIAL save completed successfully")

except Exception as e:
    logger.error(className + ": Error saving WPMATERIAL", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "WPMATERIAL.OBJ.SAVE",
    "description": "WPMATERIAL save event - Trigger issue logic and WO save (TR17927, TR20710, ALM3269, PPM33237, PPM37442)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WPMATERIAL_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Trigger issue logic when WPMaterial saved",
            "objectName": "WPMATERIAL",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "afterSave": True
        }
    ]
}
