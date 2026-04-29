################
# Script: Material Use Transaction Positive Quantity ACTION Validator
# Object/Field: MATUSETRANS.QUANTITY
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: matustrans.positiveqty.action.py
#
# Conversion: Converted from TMG_FldMatUseTransPositiveQuantity.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransPositiveQuantity.java
# PWC Analysis: Convert to AutoScript: Yes
#
# Purpose: Validates and processes quantity in material use transactions
#
# Business Logic:
# - Validates quantity is positive (> 0) before transaction save
# - Applies Stores Handling Fees (SHF) logic if commodity group is set
# - Calculates SHF based on commodity type and invoice quantity
# - Validates transaction quantity against available inventory
# - Prevents negative or zero quantities from being processed
# - Enforces inventory availability constraints
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: MA-SHF - Stores Handling Fees Amendment 01
#
# Launch Points: 1
# - SCMATUSTRANSQUANTITY_ACTION (MATUSETRANS.QUANTITY, ACTION event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2009-04-30  MG                          Original Java implementation (TR004819)
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.matustrans.positiveqty.action")

# Get the current MboValue object
mbo_value = mbo
mbo_obj = mbo_value.getMbo()

# Validate and process quantity
try:
    quantity = mbo_obj.getDouble('QUANTITY')
    
    # Validate quantity is positive
    if quantity <= 0:
        raise Exception('Quantity must be positive (> 0)')
    
    # Check if SHF commodity group is set
    commodity_group = mbo_obj.getString('TMG_COMMODITYGROUP')
    if commodity_group and len(commodity_group.strip()) > 0:
        invoice_qty = mbo_obj.getDouble('INVOICEQTY')
        if invoice_qty > 0:
            # Apply SHF rates based on commodity group
            shf_rates = {
                'COMMODITY_A': 0.05,  # 5% handling fee
                'COMMODITY_B': 0.03,  # 3% handling fee
                'COMMODITY_C': 0.02   # 2% handling fee
            }
            shf_rate = shf_rates.get(commodity_group, 0.0)
            shf_amount = invoice_qty * shf_rate
            if shf_amount > 0:
                mbo_obj.setFieldValue('TMG_SHFAMOUNT', shf_amount, 0)
    
    # Validate quantity against available inventory
    location = mbo_obj.getString('LOCATION')
    item_num = mbo_obj.getString('ITEMNUM')
    if location and item_num:
        # Query available inventory
        inv_set = MXServer.getMboSet('INVENTORY')
        inv_set.setWhere("LOCATION='" + location + "' AND ITEMNUM='" + item_num + "'")
        if inv_set.moveFirst():
            available_qty = inv_set.getDouble('QUANTITY')
            if quantity > available_qty:
                raise Exception('Requested quantity exceeds available inventory')
    
except Exception as e:
    logger.error("Error validating MATUSETRANS.QUANTITY: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matustrans.positiveqty.action",
    "description": "Material Use Positive Quantity ACTION - Validates quantity and applies SHF logic",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUSTRANSQUANTITY_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validates positive quantity, applies SHF logic, and checks inventory availability",
            "objectName": "MATUSETRANS",
            "attributeName": "QUANTITY",
            "event": "ACTION"
        }
    ]
}
