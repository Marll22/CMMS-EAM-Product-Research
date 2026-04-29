# ============================================================================
# Script: pluswo.obj.init.py
# Object: TMG_PLUSWO
# Launch Point: Object (INIT)
# 
# Description:
# Initialize work order with field readonly status based on WO status
# Controls editability of TMG_REQDMODE, TMG_PERFMODE, TMG_DEFICIENCYTAG, TMG_DEPARTMENT
# based on current work order status and user's persongroup membership
#
# Converted From:
# Java Class: tmg.plus.app.workorder.TMG_PlusWO.java
# Method: init()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Work Order Management
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       Multiple PPM/ALM references (37569, 32593, etc)
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSWO")
className = "pluswo.obj.init"


def initialize_work_order():
    # Initialize work order with field readonly based on status
    #
    # Business Rules:
    # - WAPPR, WPLAN, PLANNED status: Allow editing of mode/department/unitcond
    # - COMP, FNACCEPT, CLOSE, CAN status: Lock mode fields
    # - APPR/INPRG status: Check user's persongroup membership
    # - For ORG1 org: Control TMG_DEFICIENCYTAG based on SNCMODEMGR role
    
    logger.debug(className + ": Initializing work order")
    
    # Get current status, site, org, and user
    status = mbo.getString("status")
    site = mbo.getString("SITEID")
    org = mbo.getString("ORGID")
    usr = userInfo.getUserName()
    
    # Define status groups
    working_statuses = ["WAPPR", "WPLAN", "PLANNED"]
    complete_statuses = ["COMP", "FNACCEPT", "CLOSE", "HISTEDIT", "CAN"]
    
    try:
        # Determine field editability based on status
        if status in working_statuses or mbo.toBeAdded():
            # Working status: Allow editing
            mbo.getMboValue("TMG_REQDMODE").setReadOnly(False)
            mbo.getMboValue("TMG_PERFMODE").setReadOnly(False)
            mbo.getMboValue("TMG_DEPARTMENT").setReadOnly(False)
            mbo.getMboValue("PERSONGROUP").setReadOnly(False)
            mbo.getMboValue("TMG_UNITCOND").setReadOnly(False)
            mbo.getMboValue("WORKTYPE").setReadOnly(False)
            mbo.getMboValue("TMG_OUTAGEREQD").setReadOnly(False)
            
            logger.debug(className + ": Status is WORKING - Fields editable")
            
            # For ORG1 org, check if user is mode manager
            if org.upper() == "ORG1":
                if is_mode_mgr(mbo, site, org, usr):
                    mbo.getMboValue("TMG_DEFICIENCYTAG").setReadOnly(False)
                    logger.debug(className + ": User is mode manager - TMG_DEFICIENCYTAG editable")
                else:
                    mbo.getMboValue("TMG_DEFICIENCYTAG").setReadOnly(True)
                    logger.debug(className + ": User not mode manager - TMG_DEFICIENCYTAG locked")
        else:
            # Non-working status: Lock certain fields
            mbo.getMboValue("TMG_DEPARTMENT").setReadOnly(True)
            mbo.getMboValue("PERSONGROUP").setReadOnly(True)
            mbo.getMboValue("TMG_UNITCOND").setReadOnly(True)
            mbo.getMboValue("WORKTYPE").setReadOnly(True)
            mbo.getMboValue("TMG_OUTAGEREQD").setReadOnly(True)
            
            if status in complete_statuses:
                # Complete/Close status: Lock mode fields
                mbo.getMboValue("TMG_REQDMODE").setReadOnly(True)
                mbo.getMboValue("TMG_PERFMODE").setReadOnly(True)
                mbo.getMboValue("TMG_DEFICIENCYTAG").setReadOnly(True)
                logger.debug(className + ": Status is COMPLETE/CLOSE - Mode fields locked")
            else:
                # APPR/INPRG status: Check user's persongroup
                if org.upper() == "ORG1":
                    if is_mode_mgr(mbo, site, org, usr):
                        mbo.getMboValue("TMG_REQDMODE").setReadOnly(False)
                        mbo.getMboValue("TMG_PERFMODE").setReadOnly(False)
                        mbo.getMboValue("TMG_DEFICIENCYTAG").setReadOnly(False)
                        logger.debug(className + ": Status is APPR/INPRG, user is mode manager - Fields editable")
                    else:
                        mbo.getMboValue("TMG_REQDMODE").setReadOnly(True)
                        mbo.getMboValue("TMG_PERFMODE").setReadOnly(True)
                        mbo.getMboValue("TMG_DEFICIENCYTAG").setReadOnly(True)
                        logger.debug(className + ": Status is APPR/INPRG, user not mode manager - Fields locked")
        
        # Initialize GL account field based on status
        initialize_gl_account(mbo, status)
        
        logger.debug(className + ": Work order initialization completed")
    
    except Exception as e:
        logger.error(className + ": Error during field initialization: " + str(e))


def is_mode_mgr(mbo, site, org, usr):
    # Check if user is member of SNCMODEMGR persongroup
    
    logger.debug(className + ": Checking if user is mode manager")
    
    try:
        where = "respparty=:1 and persongroup = 'SNCMODEMGR' "
        where = where + "and ((useforsite = :2 "
        where = where + "or (useforsite is null and usefororg = :3) "
        where = where + "or (useforsite is null and usefororg is null)))"
        
        pgrp_set = mbo.getMboSet("PERSONGROUPTEAM", where)
        
        # Check if user found in persongroup
        is_manager = pgrp_set.count() > 0
        pgrp_set.close()
        
        return is_manager
    
    except Exception as e:
        logger.error(className + ": Error checking persongroup: " + str(e))
        return False


def initialize_gl_account(mbo, status):
    # Make GLACCOUNT field readonly for certain statuses
    
    lock_statuses = ["WKCOMP", "CLOSE"]
    
    if status in lock_statuses:
        mbo.getMboValue("glaccount").setReadOnly(True)
        logger.debug(className + ": GL account locked for status " + status)


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_work_order()
    logger.debug(className + ": Work order initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing work order: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSWO.OBJ.INIT",
    "description": "Initialize work order field editability based on status and user role",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_PLUSWO.INIT",
            "launchPointType": "OBJECT",
            "objectName": "TMG_PLUSWO",
            "description": "Init: Control field editability based on WO status and user role",
            "initializeValue": True
        }
    ]
}
