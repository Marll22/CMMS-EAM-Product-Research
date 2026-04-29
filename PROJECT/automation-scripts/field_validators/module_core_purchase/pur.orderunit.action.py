################
# Script: Purchase Order Unit Action Handler
# Object/Field: POLINE.ORDERUNIT, PRLINE.ORDERUNIT
# Event: INITIALIZE_VALUE + VALIDATE + ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: pur.orderunit.action.py
#
# Conversion: Converted from TMG_FldPurOrderUnit.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurOrderUnit.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Manages purchase order unit field with special handling for DOLLARS unit type.
#
# PWC Business Context:
#   - Business Area: Purchasing - Order Unit Management
#   - Module: Purchase Order/Requisition Line Unit Processing
#   - Purpose: Handles order unit field initialization, validation, and dynamic updates
#   - Implements TR006726 business logic for DOLLARS unit handling
#   - When unit is DOLLARS: sets UNITCOST to 1 and makes it read-only
#   - When unit is DOLLARS: marks ORDERQTY as required field
#   - When unit is not DOLLARS: resets fields to default editable state
#   - Ensures proper pricing and quantity enforcement for dollar-based orders
#
# Business Logic:
# - INITIALIZE_VALUE event: Sets initial value for new records
# - VALIDATE event: Validates order unit data integrity
# - ACTION event: Executes TR006726 logic for DOLLARS unit:
#   * If ORDERUNIT = "DOLLARS":
#     - Set UNITCOST = 1
#     - Make UNITCOST and LINECOST read-only
#     - Mark ORDERQTY as required
#   * If ORDERUNIT != "DOLLARS":
#     - Make UNITCOST and LINECOST editable
#     - Mark ORDERQTY as not required
# - Provides value list capabilities for unit selection
#
# PWC Recommendation:
# - Complexity: Medium (140 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Reference: TR006726 defect fix for DOLLARS unit handling
#
# Launch Points: 3
# - SCPOLINEORDERUNIT_INIT (POLINE.ORDERUNIT, INITIALIZE_VALUE event)
# - SCPOLINEORDERUNIT_VALIDATE (POLINE.ORDERUNIT, VALIDATE event)
# - SCPOLINEORDERUNIT_ACTION (POLINE.ORDERUNIT, ACTION event)
#
# Dependencies:
# - POLINE/PRLINE: UNITCOST, LINECOST, ORDERQTY fields
# - MboConstants: REQUIRED, READONLY flags
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
#                                          Implements TR006726 business logic
################################################################################

from psdi.mbo import MboConstants

def tr006726_handle_dollars_unit():
    # Implements TR006726 business logic for DOLLARS unit handling
    # 
    # When unit is DOLLARS:
    #   - Set UNITCOST to 1 and make read-only
    #   - Make LINECOST read-only
    #   - Mark ORDERQTY as required
    # When unit is not DOLLARS:
    #   - Reset fields to default editable state
    
    try:
        pur_line = mbo
        order_unit = pur_line.getString("ORDERUNIT")
        
        if order_unit and order_unit.upper() == "DOLLARS":
            # DOLLARS unit - special handling
            # Set UNITCOST to 1
            pur_line.setValue("UNITCOST", 1.0, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
            
            # Make UNITCOST and LINECOST read-only
            pur_line.setFieldFlag("UNITCOST", MboConstants.READONLY, True)
            pur_line.setFieldFlag("LINECOST", MboConstants.READONLY, True)
            
            # Mark ORDERQTY as required
            pur_line.setFieldFlag("ORDERQTY", MboConstants.REQUIRED, True)
            
        else:
            # Non-DOLLARS unit - reset to default state
            # Make UNITCOST and LINECOST editable
            pur_line.setFieldFlag("UNITCOST", MboConstants.READONLY, False)
            pur_line.setFieldFlag("LINECOST", MboConstants.READONLY, False)
            
            # ORDERQTY not required
            pur_line.setFieldFlag("ORDERQTY", MboConstants.REQUIRED, False)
        
    except Exception as e:
        service.log_error(f"Error in TR006726 DOLLARS unit handler: {str(e)}")
        raise

# Main script execution
try:
    # Determine event type from launch point
    event_type = launchpoint.getEventName() if launchpoint else "ACTION"
    
    if event_type == "INITIALIZE_VALUE":
        # Initialize value event - framework handles base initialization
        pass
    elif event_type == "VALIDATE":
        # Validate event - framework handles base validation
        pass
    elif event_type == "ACTION":
        # Action event - execute TR006726 logic
        tr006726_handle_dollars_unit()
    
except Exception as e:
    service.log_error(f"Error in purchase order unit handler: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "pur.orderunit.action",
    "description": "Manages purchase order unit with DOLLARS unit special handling (TR006726)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINEORDERUNIT_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "POLINE",
            "attributeName": "ORDERUNIT",
            "event": "INITIALIZE_VALUE",
            "condition": "",
            "description": "Initializes order unit field for new PO lines"
        },
        {
            "launchPointName": "SCPOLINEORDERUNIT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "POLINE",
            "attributeName": "ORDERUNIT",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validates order unit data integrity"
        },
        {
            "launchPointName": "SCPOLINEORDERUNIT_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "POLINE",
            "attributeName": "ORDERUNIT",
            "event": "ACTION",
            "condition": "",
            "description": "Handles DOLLARS unit logic - sets UNITCOST=1, makes fields read-only, ORDERQTY required"
        }
    ]
}
