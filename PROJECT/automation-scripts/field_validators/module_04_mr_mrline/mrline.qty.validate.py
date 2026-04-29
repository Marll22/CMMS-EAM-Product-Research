################################################################################
# Script: mrline.qty.validate.py
# Description: Field validator for MRLINE.QTY attribute
#              Handles quantity changes and manages field editability based on
#              contract reference and order unit
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) Line Item Management
#   - Module: Material Request (MR) Management
#   - Purpose: Manages field editability for cost fields when contract reference
#     is used, and auto-sets unit cost for DOLLARS order unit
#
# Business Logic:
#   - When contract reference exists, enables editing of unitcost, linecost, orderunit
#   - When orderunit is "DOLLARS", sets unitcost to 1.0
#   - Ensures proper cost calculation for service-based MR lines
#
# Launch Points:
#   1. SCMRLINEQTY_ACTION (MRLINE.QTY, ACTION)
#
# History:
#   Date       Developer  Description
#   ---------- ---------- -------------------------------------------------------
#   2025-01-18 SDK        Converted from TMG_FldMRLineQty.java (CC4932686-1)
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    ############################################################################
    # Main script logic
    ############################################################################
    
    # Get the MR line Mbo
    mrline = mbo
    
    # If contract reference exists, enable editing of cost and unit fields
    if mrline.getString("CONTRACTREFID") and mrline.getString("CONTRACTREFID") != "":
        mrline.setFieldFlag("UNITCOST", 7, False)  # READONLY = 7
        mrline.setFieldFlag("LINECOST", 7, False)
        mrline.setFieldFlag("ORDERUNIT", 7, False)
    
    # If order unit is DOLLARS, set unit cost to 1.0
    if mrline.getString("ORDERUNIT") and mrline.getString("ORDERUNIT").upper() == "DOLLARS":
        mrline.setValue("UNITCOST", 1.0, 2)  # NOACCESSCHECK = 2

except Exception as e:
    logger.error("Error in mrline.qty.validate: %s", str(e))
    raise

################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "mrline.qty.validate",
    "description": "Manages field editability based on contract reference",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINEQTY_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Handle MR line quantity changes and field editability",
            "objectName": "MRLINE",
            "attributeName": "QTY",
            "event": "ACTION"
        }
    ]
}
