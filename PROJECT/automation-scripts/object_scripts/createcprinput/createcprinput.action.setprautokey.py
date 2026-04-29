# ============================================================================
# Script: createcprinput.action.setprautokey.py
# Object: TMG_CREATECPRINPUT
# Launch Point: Custom (ACTION)
# 
# Description:
# Set AutoKey for CPR (Centralized Purchase Request) auto-numbering
# Generates unique CPR number using Maximo AutoKey service
#
# Converted From:
# Java Class: tmg.app.ticket.virtual.TMG_CreateCPRInput.java
# Method: setPRAutoKey()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Ticket Management/Purchasing
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       RICE SC-3.17: CPR auto-numbering for CPR input
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer
from psdi.security import ConnectionKey
from psdi.mbo import AutoKey

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_CREATECPRINPUT")
className = "createcprinput.action.setprautokey"


def set_pr_auto_key():
    # Set AutoKey for CPR number generation
    #
    # Business Rules (RICE SC-3.17):
    # - Generate unique CPR number for purchase requests
    # - Use Maximo AutoKey service for number generation
    # - Get PR MboSetInfo and PRNum MboValueInfo from MaximoDD
    # - Create connection for AutoKey service
    # - Set CPR field with next auto-generated number
    # - Only set if CPR field is empty
    
    logger.debug(className + ": Setting PR AutoKey for CPR")
    
    con_key = None
    
    try:
        # Get user info for connection and AutoKey
        user_info = mbo.getUserInfo()
        
        # Create connection key for database access
        con_key = ConnectionKey(user_info)
        
        # Get MXServer instance
        mx_server = MXServer.getMXServer()
        
        # Get Maximo DD info
        maximo_dd = mx_server.getMaximoDD()
        
        # Get PR MboSetInfo and PRNum MboValueInfo for AutoKey generation
        pr_mbo_set_info = maximo_dd.getMboSetInfo("pr")
        pr_num_mbo_value_info = pr_mbo_set_info.getMboValueInfo("prnum")
        
        # Get database connection
        owner = mbo.getOwner()
        mbo_server = owner.getMboServer()
        con = mbo_server.getDBConnection(con_key)
        
        # Create AutoKey instance
        auto_key = AutoKey(con, pr_num_mbo_value_info, user_info, owner, pr_mbo_set_info)
        
        # Get current CPR value
        cpr_value = mbo.getString("cpr")
        
        # Only set CPR if it's empty
        if cpr_value == "":
            # Get next AutoKey value
            next_value = auto_key.nextValue()
            
            # Set CPR with generated number
            mbo.setValue("cpr", next_value, 11)
            
            logger.debug(className + ": CPR AutoKey set to: " + str(next_value))
        else:
            logger.debug(className + ": CPR already has value: " + cpr_value)
        
    finally:
        # Always free database connection
        if con_key is not None:
            try:
                owner = mbo.getOwner()
                mbo_server = owner.getMboServer()
                mbo_server.freeDBConnection(con_key)
                logger.debug(className + ": Database connection freed")
            except Exception as e:
                logger.warn(className + ": Error freeing database connection: " + str(e))


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    set_pr_auto_key()
    logger.debug(className + ": AutoKey generation completed successfully")

except Exception as e:
    logger.error(className + ": Error setting AutoKey: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_CREATECPRINPUT.ACTION.SETPRAUTOKEY",
    "description": "Set AutoKey for CPR auto-numbering (RICE SC-3.17)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CREATECPRINPUT_ACTION_SETPRAUTOKEY",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom Action: Set CPR AutoKey number for purchase request",
            "objectName": "TMG_CREATECPRINPUT",
            "init": False,
            "add": False,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
