# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusFldMinLevel - Inventory Minimum Level Field Validator
# Launch Point: ATTRIBUTE on INVENTORY.MINLEVEL (ACTION event)
# ==========================================================================================
#
# DESCRIPTION:
#   Automatically calculates and sets the tmg_maxlevel field when minlevel (reorder point)
#   is modified. The maximum level is computed as minlevel + orderqty (economic order quantity).
#
# BUSINESS REQUIREMENTS (IN-D08):
#   - Automatic calculation of max inventory level
#   - Formula: tmg_maxlevel = minlevel + orderqty
#   - Triggered when minlevel (ROP) is changed
#   - Complements TMG_PlusFldOrderQty for bidirectional updates
#
# CONVERTED FROM: tmg.plus.app.inventory.TMG_PlusFldMinLevel
#   Original: 48 LOC (Simple complexity)
#   TR/PPM: IN-D08 (Max Level Calculation)
#   TRs: TR014776 (Refetch error fix - moved from initValue to action)
#
# ==========================================================================================

from psdi.mbo import MboConstants

def action(mbo, launchPointName):
    """
    ACTION event - Calculates tmg_maxlevel when minlevel is modified.
    
    Formula: tmg_maxlevel = minlevel + orderqty
    
    TR014776: Logic moved from initValue() to action() to avoid refetch errors
    during data load operations.
    """
    
    # Get current minlevel (reorder point)
    minlevel = mbo.getDouble("minlevel")
    
    # Get order quantity (economic order quantity)
    orderqty = mbo.getDouble("orderqty")
    
    # Calculate maximum level
    maxlevel = minlevel + orderqty
    
    # Set tmg_maxlevel (flags 11L = NOVALIDATION_AND_NOACTION)
    mbo.setValue("tmg_maxlevel", maxlevel, MboConstants.NOVALIDATION_AND_NOACTION)


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.PLUSFLDMINLEVEL",
    "description": "Inventory Min Level Validator - Calculates max level from min level + order qty",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "INVENTORY",
            "attribute": "MINLEVEL",
            "events": ["ACTION"]
        }
    ],
    "references": {
        "extension": "IN-D08",
        "description": "Max Level Calculation",
        "javaClass": "tmg.plus.app.inventory.TMG_PlusFldMinLevel",
        "priority": "Medium",
        "complexity": "Simple",
        "trs": ["TR014776"],
        "relatedScripts": ["TMG_PlusFldOrderQty"]
    }
}
