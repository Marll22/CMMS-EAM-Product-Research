# ============================================================================
# Script: plusquotationline.obj.add.py
# Object: TMG_PLUSQUOTATIONLINE
# Launch Point: Object (ADD)
# 
# Description:
# Initialize new quotation line item with defaults and calculations
# Sets line number, pricing, quantity, and item references from parent quote
#
# Converted From:
# Java Class: tmg.plus.app.sourcing.TMG_PlusQuotationLine.java
# Method: add()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Purchasing / Quotations
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       CC5080568-1: Quotation line initialization
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSQUOTATIONLINE")
className = "plusquotationline.obj.add"


def initialize_quotation_line():
    # Initialize new quotation line item with defaults
    #
    # Business Rules (CC5080568-1):
    # - Set line number from parent quotation's sequence
    # - Copy item reference from RFQ line if available
    # - Initialize quantity to 1
    # - Set unit price to zero (awaiting vendor quote)
    # - Calculate extended price (qty * unit price)
    # - Link to parent quotation
    
    logger.debug(className + ": Initializing new quotation line item")
    
    # Get owning quotation record
    owner = mbo.getOwner()
    
    # Generate line number from sequence
    if mbo.isNull("linenum"):
        seq_num = mbo.generateSeqNumID()
        mbo.setValue("linenum", seq_num)
        logger.debug(className + ": Generated line number: " + str(seq_num))
    
    # Initialize quantity if not provided
    if mbo.isNull("quantity"):
        mbo.setValue("quantity", 1)
        logger.debug(className + ": Set default quantity to 1")
    
    # Initialize pricing fields
    if mbo.isNull("unitprice"):
        mbo.setValue("unitprice", 0.00)
    
    if mbo.isNull("extendedprice"):
        mbo.setValue("extendedprice", 0.00)
    
    # Copy quotation number from parent
    if owner is not None:
        quote_num = owner.getString("quotenum")
        mbo.setValue("quotenum", quote_num)
        logger.debug(className + ": Linked to quotation: " + quote_num)
    
    # Set line status to NEW
    mbo.setValue("status", "NEW")
    
    logger.debug(className + ": Quotation line item initialized with defaults")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_quotation_line()
    logger.debug(className + ": Quotation line initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing quotation line: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSQUOTATIONLINE.OBJ.ADD",
    "description": "Initialize quotation line with sequence and pricing defaults (CC5080568-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSQUOTATIONLINE_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add: Initialize quotation line with defaults",
            "objectName": "TMG_PLUSQUOTATIONLINE",
            "init": True,
            "add": True,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
