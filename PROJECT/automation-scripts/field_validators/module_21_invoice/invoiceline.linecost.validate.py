################
# Script: Invoice Line Line Cost ACTION - Cost Distribution
# Object/Field: INVOICELINE.LINECOST
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: invoiceline.linecost.validate.py
#
# Conversion: Converted from TMG_FldInvoiceLineLineCost.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\invoice\TMG_FldInvoiceLineLineCost.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Low, Status: Good
#
# Purpose: Recalculate invoice cost distribution when line cost changes
#
# Business Logic:
# - Triggered on ACTION event (after line cost is entered/changed)
# - Iterates through all INVOICECOST child records
# - Calculate proportional quantity based on percentage: (invoiceqty * cost_percentage) / 100
# - Update INVOICECOST.quantity with calculated value
# - Skip deleted records
# - Uses NOVALIDATION_AND_NOACTION to prevent circular triggers
# - Financial accuracy - maintains cost distribution ratios
# - Distributed costing - supports split GL account coding
# - ALM 4469 - SERVRECTRANS records for distributed PO lines
#
# PWC Recommendation:
# - Complexity: Low
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Automatic cost distribution for distributed PO lines
#
# Launch Points: 1
# - SCINVLINELINECOST_ACTION (INVOICELINE.LINECOST, ACTION event)
#
# Dependencies: INVOICECOST relationship
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldInvoiceLineLineCost.java (ALM 4469, X2CJCOUR)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.invoiceline.linecost")

# Script configuration
scriptConfig = {
    "autoscript": "SCINVLINELINECOST",
    "description": "Recalculate cost distribution when invoice line cost changes",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR"
}

# Launch Point Configuration
launchPointConfig = {
    "launchpoint": "SCINVLINELINECOST_ACTION",
    "description": "Distribute line cost across INVOICECOST records by percentage",
    "type": "ATTRIBUTE",
    "object": "INVOICELINE",
    "attribute": "LINECOST",
    "event": "ACTION"
}

try:
    # Get the MboValue and invoice line MBO
    mbo_value = mbo
    invoiceline_mbo = mbo_value.getMbo()
    
    logger.debug("=== Invoice Line Line Cost ACTION ===")
    
    # Get invoice quantity and unit cost
    invoice_qty = mbo_value.getMboValue("invoiceqty").getDouble()
    unit_cost_value = mbo_value.getMboValue("unitcost")
    
    logger.debug("Invoice quantity: {}".format(invoice_qty))
    
    # Only process if unit cost is not null
    if not unit_cost_value.isNull():
        unit_cost = unit_cost_value.getDouble()
        logger.debug("Unit cost: {}".format(unit_cost))
        
        # Get the INVOICECOST child set
        cost_set = invoiceline_mbo.getMboSet("INVOICECOST")
        
        if cost_set is not None and not cost_set.isEmpty():
            logger.debug("Processing {} invoice cost records".format(cost_set.count()))
            
            # Iterate through all cost distribution records
            i = 0
            while True:
                cost_mbo = cost_set.getMbo(i)
                
                if cost_mbo is None:
                    break
                
                # Skip deleted records
                if not cost_mbo.toBeDeleted():
                    # Get the percentage for this cost record
                    percentage = cost_mbo.getDouble("percentage")
                    
                    # Calculate proportional quantity: invoiceqty * (percentage / 100)
                    proportional_qty = invoice_qty * (percentage / 100.0)
                    
                    logger.debug("Cost record {}: {}% → quantity = {}".format(
                        i, percentage, proportional_qty))
                    
                    # Set the calculated quantity
                    cost_mbo.setValue("quantity", proportional_qty, 
                                    MboConstants.NOVALIDATION_AND_NOACTION)
                
                i += 1
            
            logger.debug("Cost distribution complete")
        else:
            logger.debug("No invoice cost records found")
    else:
        logger.debug("Unit cost is null - skipping cost distribution")
    
    logger.debug("=== Invoice Line Line Cost ACTION Complete ===")
    
except Exception as e:
    logger.error("Error in Invoice Line Line Cost ACTION: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invoiceline.linecost.validate",
    "description": "Invoice Line Line Cost ACTION - Distribute costs proportionally",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVLINELINECOST_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Recalculates cost distribution when line cost changes (ALM 4469)",
            "objectName": "INVOICELINE",
            "attributeName": "LINECOST",
            "event": "ACTION"
        }
    ]
}
