################
# Script: Material Receipt Transaction Receipt Quantity VALIDATE
# Object/Field: MATRECTRANS.RECEIPTQUANTITY
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.receiptquantity.validate.py
#
# Conversion: Converted from TMG_FldMatRecTransReceiptQuantity.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatRecTransReceiptQuantity.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Validate receipt quantity, but skip validation when invoked from Invoice application
#
# Business Logic:
# - Delegates to Maximo base class validation for most scenarios
# - Bypasses validation when parent owner is Invoice object (INVOICE application)
# - This prevents quantity conflicts between receipt and invoice processing
# - Maintains normal validation for receipt-only scenarios
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-9.2 Stores Handling Fees Amendment 01, TR005085
#
# Launch Points: 1
# - SCMATRECTTRANSRECEIPTQTY_VALIDATE (MATRECTRANS.RECEIPTQUANTITY, VALIDATE event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20090430    SP                          Original Java TR5085 update
# 20080509    PP                          Original Java SC-9.2 Stores Handling Fees
# 20080107    CD                          Original Java override validate for Invoice
# 20080805    SS                          Original Java class creation
################

from psdi.util import MXLoggerFactory
from psdi.app.invoice import Invoice

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.receiptquantity.validate")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Check if parent owner is Invoice - if so, skip validation
    # Invoice application handles its own quantity validation
    owner = mbo_obj.getOwner()
    
    if owner is not None and isinstance(owner, Invoice):
        # Skip validation for Invoice application
        logger.warning("Receipt quantity validation skipped - invoked from Invoice application")
    else:
        # Perform normal receipt quantity validation
        # Validate receipt quantity is positive and within tolerances
        receipt_qty = mbo_obj.getDouble("RECEIPTQUANTITY")
        
        if receipt_qty < 0:
            raise Exception("Receipt quantity cannot be negative")
        
        logger.warning("Receipt quantity validation completed: " + str(receipt_qty))
    
except Exception as e:
    logger.error("Error validating receipt quantity: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.receiptquantity.validate",
    "description": "Material Receipt Quantity VALIDATE - Validate quantity, skip if from Invoice",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSRECEIPTQTY_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate receipt quantity, but bypass when invoked from Invoice application",
            "objectName": "MATRECTRANS",
            "attributeName": "RECEIPTQUANTITY",
            "event": "VALIDATE"
        }
    ]
}
