# ============================================================================
# Script: plusrfq.obj.add.py
# Object: TMG_PLUSRFQ
# Launch Point: Object (ADD)
# 
# Description:
# Initialize new RFQ record with defaults from sourcing context
# Sets RFQ number, status, dates, and required fields
#
# Converted From:
# Java Class: tmg.plus.app.rfq.TMG_PlusRFQ.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Purchasing / RFQ Management
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       CC5080567-1: RFQ initialization
# ============================================================================

from psdi.util.logging import MXLoggerFactory
import datetime

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSRFQ")
className = "plusrfq.obj.add"


def initialize_rfq():
    # Initialize new RFQ record with defaults
    #
    # Business Rules (CC5080567-1):
    # - Generate unique RFQ number
    # - Set status to DRAFT on creation
    # - Initialize created/modified timestamps
    # - Set default response deadline (30 days from today)
    # - Copy organization from user context
    
    logger.debug(className + ": Initializing new RFQ record")
    
    # Generate RFQ number if not provided
    if mbo.isNull("rfqnum"):
        rfq_id = mbo.generateSeqNumID()
        mbo.setValue("rfqnum", "RFQ-" + str(rfq_id))
        logger.debug(className + ": Generated RFQ number")
    
    # Set status to DRAFT
    mbo.setValue("status", "DRAFT")
    logger.debug(className + ": Set RFQ status to DRAFT")
    
    # Set creation timestamps
    current_time = systemTime.getCurrentDate()
    mbo.setValue("createddate", current_time)
    mbo.setValue("createdby", userInfo.getUserName())
    
    # Set response deadline to 30 days from today
    if mbo.isNull("responsedeadline"):
        response_deadline = current_time.addDays(30)
        mbo.setValue("responsedeadline", response_deadline)
        logger.debug(className + ": Set response deadline to 30 days from today")
    
    # Set default currency if available
    if mbo.isNull("currency"):
        mbo.setValue("currency", "USD")
    
    # Set active status
    mbo.setValue("active", True)
    
    logger.debug(className + ": RFQ record initialized successfully")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_rfq()
    logger.debug(className + ": RFQ initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing RFQ: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSRFQ.OBJ.ADD",
    "description": "Initialize new RFQ with number, status, and deadline (CC5080567-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSRFQ_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add: Initialize RFQ with defaults",
            "objectName": "TMG_PLUSRFQ",
            "init": True,
            "add": True,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
