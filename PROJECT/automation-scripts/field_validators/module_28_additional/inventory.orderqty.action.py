# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusFldOrderQty - Inventory Order Quantity Field Validator
# Launch Point: ATTRIBUTE on INVENTORY.ORDERQTY (ACTION event)
# ==========================================================================================
#
# DESCRIPTION:
#   Automatically calculates and sets the tmg_maxlevel field when orderqty (economic order
#   quantity) is modified. The maximum level is computed as minlevel + orderqty.
#
# BUSINESS REQUIREMENTS (IN-D08):
#   - Automatic calculation of max inventory level
#   - Formula: tmg_maxlevel = minlevel + orderqty
#   - Triggered when orderqty (EOQ) is changed
#   - Complements TMG_PlusFldMinLevel for bidirectional updates
#
# CONVERTED FROM: tmg.plus.app.inventory.TMG_PlusFldOrderQty
#   Original: 52 LOC (Simple complexity)
#   TR/PPM: IN-D08 (Max Level Calculation)
#   TRs: TR014776 (Refetch error fix - moved from initValue to action)
#
# ==========================================================================================

from psdi.mbo import MboConstants

def action(mbo, launchPointName):
    """
    ACTION event - Calculates tmg_maxlevel when orderqty is modified.
    
    Formula: tmg_maxlevel = minlevel + orderqty
    
    TR014776: Logic moved from initValue() to action() to avoid refetch errors
    during data load operations.
    """
    
    # Get minlevel (reorder point)
    minlevel = mbo.getDouble("minlevel")
    
    # Get current orderqty (economic order quantity)
    orderqty = mbo.getDouble("orderqty")
    
    # Calculate maximum level
    maxlevel = minlevel + orderqty
    
    # Set tmg_maxlevel (flags 11L = NOVALIDATION_AND_NOACTION)
    mbo.setValue("tmg_maxlevel", maxlevel, MboConstants.NOVALIDATION_AND_NOACTION)


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.PLUSFLDORDERQTY",
    "description": "Inventory Order Qty Validator - Calculates max level from min level + order qty",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "INVENTORY",
            "attribute": "ORDERQTY",
            "events": ["ACTION"]
        }
    ],
    "references": {
        "extension": "IN-D08",
        "description": "Max Level Calculation",
        "javaClass": "tmg.plus.app.inventory.TMG_PlusFldOrderQty",
        "priority": "Medium",
        "complexity": "Simple",
        "trs": ["TR014776"],
        "relatedScripts": ["TMG_PlusFldMinLevel"]
    }
}
