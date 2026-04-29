# ============================================================================
# Script: plusrfqline.obj.add.py
# Object: TMG_PLUSRFQLINE
# Launch Point: Object (ADD)
# 
# Description:
# Initialize new RFQ line item with defaults from parent RFQ
# Sets line number, quantity, delivery date, and item references
#
# Converted From:
# Java Class: tmg.plus.app.rfq.TMG_PlusRFQLine.java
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
#                       CC5080566-1: RFQ line item initialization
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSRFQLINE")
className = "plusrfqline.obj.add"


def initialize_rfq_line():
    # Initialize new RFQ line item with defaults
    #
    # Business Rules (CC5080566-1):
    # - Set line number from parent RFQ's next sequence
    # - Copy required delivery date from RFQ
    # - Initialize quantity to 1 if not provided
    # - Link item reference if specified
    # - Set line status to NEW
    
    logger.debug(className + ": Initializing new RFQ line item")
    
    # Get owning RFQ record
    owner = mbo.getOwner()
    
    # Set line number from sequence
    if mbo.isNull("linenum"):
        seq_num = mbo.generateSeqNumID()
        mbo.setValue("linenum", seq_num)
        logger.debug(className + ": Generated line number: " + str(seq_num))
    
    # Copy delivery date from RFQ
    if owner is not None and mbo.isNull("reqdeliverydate"):
        rfq_deliv_date = owner.getDate("reqdeliverydate")
        mbo.setValue("reqdeliverydate", rfq_deliv_date)
        logger.debug(className + ": Set delivery date from parent RFQ")
    
    # Initialize quantity if not provided
    if mbo.isNull("quantity"):
        mbo.setValue("quantity", 1)
        logger.debug(className + ": Set default quantity to 1")
    
    # Set line status to NEW
    mbo.setValue("status", "NEW")
    
    # Copy RFQ number from parent
    if owner is not None:
        rfq_num = owner.getString("rfqnum")
        mbo.setValue("rfqnum", rfq_num)
    
    logger.debug(className + ": RFQ line item initialized with defaults")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_rfq_line()
    logger.debug(className + ": RFQ line item initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing RFQ line: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSRFQLINE.OBJ.ADD",
    "description": "Initialize new RFQ line item with sequence and delivery defaults (CC5080566-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSRFQLINE_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add: Initialize RFQ line item with defaults",
            "objectName": "TMG_PLUSRFQLINE",
            "init": True,
            "add": True,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
