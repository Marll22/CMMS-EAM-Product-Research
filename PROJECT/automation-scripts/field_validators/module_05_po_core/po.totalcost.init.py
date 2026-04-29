################
# Script: Purchase Order Total Cost Calculator
# Object/Field: PO.TOTALCOST
# Event: INITIALIZE_VALUE
#
# Author: SDK Conversion Tool
#
# Naming Convention: po.totalcost.init.py
#
# Conversion: Converted from TMG_FldPurTotalCostPO.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurTotalCostPO.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Calculates and initializes purchase order total cost with currency conversion.
#
# PWC Business Context:
#   - Business Area: Purchasing - PO Cost Calculation
#   - Module: Purchase Order Financial Processing
#   - Purpose: Calculates total cost for purchase orders
#   - Includes currency exchange rate adjustments
#   - Computes both TOTALCOST and TOTALBASECOST
#   - Ensures accurate financial data for multi-currency POs
#
# Business Logic:
# - INITIALIZE_VALUE event: Triggers total cost calculation
#   * Calls calculateTotalCost to compute costs
#   * Handles currency conversions if applicable
#   * Sets TOTALCOST (in PO currency)
#   * Sets TOTALBASECOST (in base currency)
# - calculateTotalCost method:
#   * Sums line costs from PO lines
#   * Applies currency exchange rates
#   * Computes base currency equivalent
#   * Updates both total cost fields
#
# PWC Recommendation:
# - Complexity: Medium (78 lines Java source)
# - Convert to AutoScript: Partially
# - Status: Good
# - No external libraries used
#
# Launch Points: 1
# - SCPOTOTALCOST_INIT (PO.TOTALCOST, INITIALIZE_VALUE event)
#
# Dependencies:
# - PO: TOTALCOST, TOTALBASECOST fields
# - POLINE: Line cost summation
# - Currency conversion rates
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################################################################################

from psdi.mbo import MboConstants

def calculate_total_cost():
    # Calculates total cost for PO including currency conversion
    # 
    # Business Logic:
    # - Sums all line costs from PO lines
    # - Applies currency exchange rate if needed
    # - Sets TOTALCOST in PO currency
    # - Sets TOTALBASECOST in base currency
    
    try:
        po_mbo = mbo
        
        # Get PO lines
        poline_set = po_mbo.getMboSet("POLINE")
        if not poline_set:
            return
        
        # Sum line costs
        total_cost = 0.0
        for i in range(poline_set.count()):
            po_line = poline_set.getMbo(i)
            if po_line and not po_line.isNull("LINECOST"):
                total_cost += po_line.getDouble("LINECOST")
        
        # Set TOTALCOST
        po_mbo.setValue("TOTALCOST", total_cost, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
        
        # Calculate base cost with currency conversion
        # Get exchange rate if multi-currency
        exchange_rate = 1.0
        if not po_mbo.isNull("EXCHANGERATE"):
            exchange_rate = po_mbo.getDouble("EXCHANGERATE")
        
        total_base_cost = total_cost * exchange_rate
        
        # Set TOTALBASECOST
        po_mbo.setValue("TOTALBASECOST", total_base_cost, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
        
    except Exception as e:
        service.log_error(f"Error calculating PO total cost: {str(e)}")
        raise

# Main script execution
try:
    # INITIALIZE_VALUE event - calculate total cost
    calculate_total_cost()
    
except Exception as e:
    service.log_error(f"Error in PO total cost initializer: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "po.totalcost.init",
    "description": "Calculates PO total cost with currency conversion and sets TOTALCOST and TOTALBASECOST",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOTOTALCOST_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PO",
            "attributeName": "TOTALCOST",
            "event": "INITIALIZE_VALUE",
            "condition": "",
            "description": "Calculates and initializes PO total cost with currency conversion"
        }
    ]
}
