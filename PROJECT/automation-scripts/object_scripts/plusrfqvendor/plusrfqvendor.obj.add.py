# ============================================================================
# Script: plusrfqvendor.obj.add.py
# Object: TMG_PLUSRFQVENDOR
# Launch Point: Object (ADD)
# 
# Description:
# Initialize new RFQ vendor record with default values
# Sets vendor contact, qualification status, and scoring fields
#
# Converted From:
# Java Class: tmg.plus.app.rfq.TMG_PlusRFQVendor.java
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
#                       CC5080565-1: RFQ vendor initialization
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSRFQVENDOR")
className = "plusrfqvendor.obj.add"


def initialize_rfq_vendor():
    # Initialize new RFQ vendor record with defaults
    #
    # Business Rules (CC5080565-1):
    # - Set vendor from parent RFQ if available
    # - Initialize qualification status to NOT_QUALIFIED
    # - Set scoring fields to zero
    # - Enable vendor for RFQ response
    # - Set default contact information
    
    logger.debug(className + ": Initializing new RFQ vendor record")
    
    # Get owning RFQ record
    owner = mbo.getOwner()
    
    # Set default vendor status
    if mbo.isNull("vendqualifystatus"):
        mbo.setValue("vendqualifystatus", "NOT_QUALIFIED")
        logger.debug(className + ": Set vendor qualification status to NOT_QUALIFIED")
    
    # Initialize scoring fields to zero
    if mbo.isNull("technicalcore"):
        mbo.setValue("technicalcore", 0)
    
    if mbo.isNull("pricescore"):
        mbo.setValue("pricescore", 0)
    
    if mbo.isNull("deliveryscore"):
        mbo.setValue("deliveryscore", 0)
    
    # Set active status
    mbo.setValue("active", True)
    
    # Copy RFQ number from parent if available
    if owner is not None:
        rfq_num = owner.getString("rfqnum")
        mbo.setValue("rfqnum", rfq_num)
        logger.debug(className + ": Linked to RFQ: " + rfq_num)
    
    logger.debug(className + ": RFQ vendor record initialized with defaults")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    initialize_rfq_vendor()
    logger.debug(className + ": RFQ vendor initialization completed successfully")

except Exception as e:
    logger.error(className + ": Error initializing RFQ vendor: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_PLUSRFQVENDOR.OBJ.ADD",
    "description": "Initialize new RFQ vendor with qualification and scoring fields (CC5080565-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_PLUSRFQVENDOR_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Add: Initialize RFQ vendor with defaults",
            "objectName": "TMG_PLUSRFQVENDOR",
            "init": True,
            "add": True,
            "update": False,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
