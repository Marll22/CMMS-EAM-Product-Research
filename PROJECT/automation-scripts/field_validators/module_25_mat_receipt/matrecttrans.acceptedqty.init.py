################
# Script: Material Receipt Transaction Accepted Quantity INITIALIZE Validator
# Object/Field: MATRECTRANS.ACCEPTEDQTY
# Event: INITIALIZE
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.acceptedqty.init.py
#
# Conversion: Converted from TMG_FldMatRecTransAcceptedQty.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatRecTransAcceptedQty.java
# PWC Analysis: Convert to AutoScript: Yes
#
# Purpose: Initializes accepted quantity in material receipt transactions
#
# Business Logic:
# - Calculates ACCEPTEDQTY when transaction status is WASSET (inspection complete)
# - Formula: ACCEPTEDQTY = INSPECTEDQTY - REJECTQTY
# - Sets field to zero if calculation results in negative value
# - Used in material receipt inspection and disposition workflow
# - Ensures accurate tracking of received inventory quantities
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Inventory receipt quality control
#
# Launch Points: 1
# - SCMATRECTTRANSACCEPTEDQTY_INIT (MATRECTRANS.ACCEPTEDQTY, INITIALIZE event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2010-02-05  CMM                         Original Java implementation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.acceptedqty.init")

# Get the current MboValue object
mbo_value = mbo

# Initialize ACCEPTEDQTY field
try:
    mbo_obj = mbo_value.getMbo()
    status = mbo_obj.getString('STATUS')
    
    # Only calculate if status is WASSET (inspection complete)
    if status == 'WASSET':
        inspected_qty = mbo_obj.getDouble('INSPECTEDQTY')
        reject_qty = mbo_obj.getDouble('REJECTQTY')
        
        # Calculate accepted quantity
        accepted_qty = inspected_qty - reject_qty
        
        # Set ACCEPTEDQTY, minimum zero
        if accepted_qty < 0:
            accepted_qty = 0.0
        
        mbo_value.setValue(accepted_qty)
        
except AttributeError:
    # STATUS field may not exist - silently fail
    pass
except Exception as e:
    logger.warning("Error initializing MATRECTRANS.ACCEPTEDQTY: " + str(e))


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.acceptedqty.init",
    "description": "Material Receipt Accepted Quantity INITIALIZE - Calculates ACCEPTEDQTY = INSPECTEDQTY - REJECTQTY",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSACCEPTEDQTY_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Initializes ACCEPTEDQTY = INSPECTEDQTY - REJECTQTY when status is WASSET",
            "objectName": "MATRECTRANS",
            "attributeName": "ACCEPTEDQTY",
            "event": "INITIALIZE"
        }
    ]
}
