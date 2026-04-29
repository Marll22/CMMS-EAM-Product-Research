################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: ISSUECURRENTITEM.ACTION.MANUALLYPRICEDTRANS
# Object: ISSUECURRENTITEM
#
# Author: Converted from Java MBO TMG_IssueCurrentItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_IssueCurrentItem.java
#                                         manuallyPricedTrans() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Inventory / Costing
#
################################################################################
#
# DESCRIPTION:
#   Validation for manually priced inventory transactions.
#   Warns user if issuing tool item with zero cost/price before completing transaction.
#
# BUSINESS REQUIREMENTS (RICE SC-9.10):
#   - Check item cost/price before issue
#   - Warn if transaction would be zero-dollar
#   - Allow user to proceed or cancel
#
# CONVERTED FROM: tmg.app.inventory.virtual.TMG_IssueCurrentItem.manuallyPricedTrans()
#   Original: Java virtual MBO method for cost validation
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.ISSUECURRENTITEM")
className = "issuecurrentitem.action.manuallypricedtrans"


def validate_manually_priced_trans():
    # Validate manually priced transactions and warn about zero-dollar transactions.
    # Check if item cost is zero before allowing issue.
    
    try:
        logger.debug(className + ": Validating manually priced transaction")
        
        # Get the item number
        item_num = mbo.getString("ITEMNUM")
        if not item_num:
            logger.debug(className + ": No item number found")
            return
        
        # Get the quantity being issued
        qty_issued = mbo.getDouble("QUANTITY")
        if qty_issued <= 0:
            logger.debug(className + ": Quantity is zero or negative, no pricing validation needed")
            return
        
        # Get the item cost/price
        unit_cost = mbo.getDouble("UNITCOST")
        logger.debug(className + ": Item " + item_num + " unit cost: " + str(unit_cost))
        
        # Calculate total cost for this transaction
        total_cost = qty_issued * unit_cost
        
        # Check if this would be a zero-dollar transaction
        if total_cost == 0 or unit_cost == 0:
            # Zero-dollar transaction warning
            logger.warn(className + ": Zero-dollar transaction for item " + item_num)
            
            # Add warning to mbo warning list
            params = [item_num, str(qty_issued), str(unit_cost)]
            mbo.getThisMboSet().getWarningList().addWarning(
                mbo.getWarning("inventory", "zerodollartransactionwarning", params))
            
            logger.info(className + ": Zero-dollar warning added for item " + item_num)
        else:
            logger.debug(className + ": Transaction cost is non-zero: " + str(total_cost))
        
    except Exception as ex:
        logger.error(className + ": Unexpected error - " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

validate_manually_priced_trans()

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "ISSUECURRENTITEM.ACTION.MANUALLYPRICEDTRANS",
    "description": "Manually priced transaction validation warning (RICE SC-9.10)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "ISSUECURRENTITEM_ACTION_MANUALLYPRICEDTRANS",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom action for zero-dollar transaction warning on item issue",
            "objectName": "ISSUECURRENTITEM"
        }
    ]
}
