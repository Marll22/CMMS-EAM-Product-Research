################
# Script: MR Line Line Type Action Handler
# Object/Field: MRLINE.LINETYPE
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: mrline.linetype.action.py
#
# Conversion: Converted from TMG_FldMRLineLineType.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\mr\TMG_FldMRLineLineType.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Handles line type selection on MR lines. Sets order unit for service
#          lines and controls field editability based on direct request flag.
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) Line Type Management
#   - Module: Material Request (MR) Line Type and Ordering
#   - Purpose: Differentiates between material items and services,
#     automatically sets appropriate unit of measure (UOM) for services (DOLLARS),
#     and controls field editability to ensure proper line configuration
#   - Prevents invalid configurations for service-based MR lines
#   - Enhances user experience by auto-configuring service line behavior
#
# Business Logic:
# - For SERVICE or STDSERVICE line types, sets orderunit to "DOLLARS" and makes it editable
# - Controls editability of vendor-related fields based on DIRECTREQ flag
# - When DIRECTREQ=true: Makes vendor/manufacturer fields editable, storeloc not required
# - When DIRECTREQ=false: Makes vendor/manufacturer fields read-only
# - Fields affected: tmg_vendorpartnum, vendor, tmg_mfgpartnum, manufacturer, contractrefnum
# - Ensures proper field protection for direct requisitions vs inventory requisitions
# - Simplifies data entry by auto-configuring service line behavior
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Material Requisition Lines (MRLine) management
#
# Launch Points: 1
# - SCMRLINELINETYPE_ACTION (MRLINE.LINETYPE, ACTION event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldMRLineLineType.java (CC4932686-1)
# 20120321    KK                          Original Java creation
# 20120412    KK                          Added canEditRelatedFields method
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.mrline.linetype.action")

def can_edit_related_fields(mrline, can_edit, logger):
    """
    Custom method to protect or unprotect fields based on the DIRECTREQ flag.
    
    Args:
        mrline: The MRLine MBO
        can_edit: Boolean flag indicating if fields should be editable
        logger: Logger instance
    """
    try:
        set_readonly = ["tmg_vendorpartnum", "vendor", "tmg_mfgpartnum", "manufacturer", "contractrefnum"]
        
        if can_edit:
            # Make fields editable for direct requisitions
            mrline.setFieldFlag(set_readonly, MboConstants.READONLY, False)
            mrline.setFieldFlag("storeloc", MboConstants.REQUIRED, False)
            logger.debug("Direct requisition: vendor/manufacturer fields made editable")
        else:
            # Make fields read-only for inventory requisitions
            mrline.setFieldFlag(set_readonly, MboConstants.READONLY, True)
            logger.debug("Inventory requisition: vendor/manufacturer fields made read-only")
            
    except Exception as e:
        logger.error("Error setting field editability: {}".format(str(e)))
        raise

try:
    # Get the MboValue and MR line MBO
    mbo_value = mbo
    mrline_mbo = mbo_value.getMbo()
    
    logger.debug("=== MR Line Type Action ===")
    
    # Get internal line type
    internal_line_type = mrline_mbo.getInternalLineType()
    
    logger.debug("Line type: {}".format(internal_line_type))
    
    # For SERVICE or STDSERVICE line types, set orderunit to DOLLARS
    if internal_line_type.equalsIgnoreCase("SERVICE") or internal_line_type.equalsIgnoreCase("STDSERVICE"):
        mrline_mbo.setFieldFlag("orderunit", MboConstants.READONLY, False)
        mrline_mbo.setValue("orderunit", "DOLLARS", MboConstants.NOACCESSCHECK)
        logger.debug("Service line type: orderunit set to DOLLARS")
    
    # Control field editability based on DIRECTREQ flag
    direct_req = mrline_mbo.getBoolean("directreq")
    
    logger.debug("Direct requisition flag: {}".format(direct_req))
    
    if direct_req:
        # Direct requisition - allow editing of vendor/manufacturer fields
        can_edit_related_fields(mrline_mbo, True, logger)
    else:
        # Inventory requisition - protect vendor/manufacturer fields
        can_edit_related_fields(mrline_mbo, False, logger)
    
    logger.debug("=== MR Line Type Action Complete ===")
    
except Exception as e:
    logger.error("Error in MR Line Type action: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "mrline.linetype.action",
    "description": "Handle MR line type selection and field editability",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINELINETYPE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Set order unit and control field editability based on line type and direct req flag",
            "objectName": "MRLINE",
            "attributeName": "LINETYPE",
            "event": "ACTION"
        }
    ]
}
