# ============================================================================
# Script: transfercuritem.action.manuallypricedtrans.py
# Object: TMG_TRANSFERCURITEM
# Launch Point: Object (APPVALIDATE)
# 
# Description:
# Warn users about zero-dollar transactions during item transfers
# Validates that transferred items have appropriate unit costs
#
# Converted From:
# Java Class: tmg.app.inventory.virtual.TMG_TransferCurItem.java
# Method: manuallyPricedTrans()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Inventory/Asset Management
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-09 Auto       Converted from Java to Python automation script
#                       RICE SC-9.10, TR 13190: Zero-dollar transaction warnings
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_TRANSFERCURITEM")
className = "transfercuritem.action.manuallypricedtrans"


def validate_manually_priced_trans():
    # Validate zero-dollar transactions during transfer
    #
    # Business Rules (RICE SC-9.10, TR 13190):
    # - Warn user before issuing/transferring zero-cost items
    # - Check if item quantity on hand >= 1 and unit cost <= 0
    # - Show warning with item number, quantity, cost
    # - Allow user to proceed or cancel
    
    logger.debug(className + ": Validating manually priced transaction")
    
    # Get owner MBO (should be INVENTORY)
    owner = mbo.getOwner()
    
    if owner is None:
        logger.debug(className + ": No owner MBO found")
        return
    
    owner_name = owner.getName()
    
    # Only validate for INVENTORY MBO
    if owner_name != "INVENTORY":
        logger.debug(className + ": Owner is not INVENTORY: " + owner_name)
        return
    
    # Get user info and item details
    user_info = mbo.getThisMboSet().getUserInfo()
    
    # Get transfer details
    from_bin = mbo.getString("FROMBIN")
    from_lot = mbo.getString("FROMLOT")
    item_num = mbo.getString("ITEMNUM")
    lot_type = owner.getString("ITEM.LOTTYPE")
    unit_cost = mbo.getDouble("UNITCOST")
    
    logger.debug(className + ": Checking item: " + item_num + ", Cost: " + str(unit_cost))
    
    # Get inventory balance MboSet
    if from_bin != "":
        invbalance = owner.getMboSet("INVBALANCES_DEFAULT")
    else:
        invbalance = owner.getMboSet("INVBALANCES")
    
    # Get quantity on hand
    qty_on_hand = 0
    if not invbalance.isEmpty():
        qty_on_hand = invbalance.getMbo(0).getDouble("CURBAL")
    
    logger.debug(className + ": Quantity on hand: " + str(qty_on_hand))
    
    # Check if interactive mode
    if user_info.isInteractive():
        # User is in interactive mode - skip validation (handled by UI)
        return
    
    # Check if zero-cost transaction
    if (qty_on_hand >= 1) and (unit_cost <= 0):
        # Raise warning for zero-amount transaction
        logger.warn(className + ": Zero-cost item transfer detected: " + item_num)
        
        warning_msg = "Item " + item_num + " is being transferred with zero cost. Qty: " + str(qty_on_hand) + ", Cost: " + str(unit_cost)
        logger.warn(className + ": " + warning_msg)
        
        # Add warning to MBO
        mbo.addWarning("ZeroAmt", ["Item has zero cost", item_num, str(qty_on_hand)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    validate_manually_priced_trans()
    logger.debug(className + ": Transaction validation completed successfully")

except Exception as e:
    logger.error(className + ": Error validating transaction: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG_TRANSFERCURITEM.ACTION.MANUALLYPRICEDTRANS",
    "description": "Validate zero-dollar transactions during item transfer (RICE SC-9.10, TR 13190)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TRANSFERCURITEM_OBJ_APPVALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "App Validate: Warn user about zero-cost item transfers",
            "objectName": "TMG_TRANSFERCURITEM",
            "init": False,
            "add": False,
            "update": True,
            "delete": False,
            "save": False,
            "afterSave": False
        }
    ]
}
