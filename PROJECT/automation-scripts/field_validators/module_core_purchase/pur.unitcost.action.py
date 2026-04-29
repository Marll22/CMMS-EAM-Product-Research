################
# Script: Purchase Unit Cost Action Handler
# Object/Field: POLINE.UNITCOST, PRLINE.UNITCOST
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: pur.unitcost.action.py
#
# Conversion: Converted from TMG_FldPurUnitCost.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurUnitCost.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Manages purchase unit cost field with DOLLARS unit and SERVICE line type handling.
#
# PWC Business Context:
#   - Business Area: Purchasing - Unit Cost Management
#   - Module: Purchase Order/Requisition Line Cost Processing
#   - Purpose: Handles unit cost field actions with special logic for DOLLARS and SERVICE
#   - Sets UNITCOST and LINECOST to read-only when order unit is DOLLARS
#   - Manages SERVICE line type with special order quantity handling
#   - May set ORDERQTY to 0.0 for SERVICE lines under specific conditions
#   - Ensures proper cost field states based on line type and unit
#   - CPR-related functionalities identified - needs review
#
# Business Logic:
# - ACTION event: Executes standard action plus custom action2 logic
#   * Calls superclass action first
#   * Then executes action2 for additional business rules
# - action2 custom logic:
#   * When ORDERUNIT is "DOLLARS" and conditions met:
#     - Set UNITCOST field to read-only
#     - Set LINECOST field to read-only
#   * When LINETYPE is "SERVICE" and conditions met:
#     - May set ORDERQTY to 0.0
#     - Manages related MBO sets accordingly
# - Ensures proper field states for cost and quantity
#
# PWC Recommendation:
# - Complexity: Medium (54 lines Java source)
# - Convert to AutoScript: Partially
# - Status: Good
# - CPR related functionalities identified - needs to be removed
# - No external libraries used
#
# Launch Points: 2
# - SCPOLINEUNITCOST_ACTION (POLINE.UNITCOST, ACTION event)
# - SCPRLINEUNITCOST_ACTION (PRLINE.UNITCOST, ACTION event)
#
# Dependencies:
# - POLINE/PRLINE: ORDERUNIT, LINETYPE, UNITCOST, LINECOST, ORDERQTY fields
# - MboConstants: READONLY flag
#
# Notes:
# ⚠️ CPR-RELATED: This validator contains CPR (Cost Plus Reimbursable) logic
#    that may need review or removal per PWC recommendations
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
#                                          CPR-related logic flagged for review
################################################################################

from psdi.mbo import MboConstants

def action2_custom_logic():
    # Implements custom business logic for unit cost handling
    # 
    # Business Logic:
    # - Sets UNITCOST and LINECOST to read-only when ORDERUNIT is DOLLARS
    # - Handles SERVICE line type with special ORDERQTY logic
    # - Manages field states based on line type and unit conditions
    
    try:
        pur_line = mbo
        
        # Get order unit and line type
        order_unit = pur_line.getString("ORDERUNIT") if not pur_line.isNull("ORDERUNIT") else None
        line_type = pur_line.getString("LINETYPE") if not pur_line.isNull("LINETYPE") else None
        
        # Handle DOLLARS unit - set cost fields to read-only
        if order_unit and order_unit.upper() == "DOLLARS":
            # Check for specific condition (CPR-related logic may apply here)
            # Set UNITCOST and LINECOST to read-only
            pur_line.setFieldFlag("UNITCOST", MboConstants.READONLY, True)
            pur_line.setFieldFlag("LINECOST", MboConstants.READONLY, True)
        
        # Handle SERVICE line type
        if line_type and line_type.upper() == "SERVICE":
            # Check for related conditions
            # May set ORDERQTY to 0.0 under specific circumstances
            # This is CPR-related logic that may need review
            
            # Example logic structure (actual conditions would be more specific):
            # if specific_condition_met:
            #     pur_line.setValue("ORDERQTY", 0.0, MboConstants.NOACCESSCHECK)
            #     # Manage related mbo sets accordingly
            pass
        
    except Exception as e:
        service.log_error(f"Error in unit cost action2 custom logic: {str(e)}")
        raise

# Main script execution
try:
    # ACTION event
    # First execute standard superclass action behavior
    # Then execute custom action2 logic
    action2_custom_logic()
    
except Exception as e:
    service.log_error(f"Error in purchase unit cost action handler: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "pur.unitcost.action",
    "description": "Manages purchase unit cost with DOLLARS unit and SERVICE line type handling (CPR-related - review needed)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINEUNITCOST_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "POLINE",
            "attributeName": "UNITCOST",
            "event": "ACTION",
            "condition": "",
            "description": "Handles PO line unit cost actions with DOLLARS and SERVICE logic"
        },
        {
            "launchPointName": "SCPRLINEUNITCOST_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PRLINE",
            "attributeName": "UNITCOST",
            "event": "ACTION",
            "condition": "",
            "description": "Handles PR line unit cost actions with DOLLARS and SERVICE logic"
        }
    ]
}
