################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: ISSUECURRENTITEM.ACTION.VALIDATEISM
# Object: ISSUECURRENTITEM
#
# Author: Converted from Java MBO TMG_IssueCurrentItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_IssueCurrentItem.java
#                                         validateISM() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Inventory / Tool Management
#
################################################################################
#
# DESCRIPTION:
#   In-Storage Maintenance (ISM) validation warning before issuing tool items.
#   Warns user if tool item is marked for In-Storage Maintenance before issuing.
#
# BUSINESS REQUIREMENTS (RICE SC-10.17):
#   - Check if ISMINSERVICE flag is set on tool item
#   - Warn user before allowing issue transaction
#   - Provide option to proceed or cancel
#
# CONVERTED FROM: tmg.app.inventory.virtual.TMG_IssueCurrentItem.validateISM()
#   Original: Java virtual MBO method for ISM warnings
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.ISSUECURRENTITEM")
className = "issuecurrentitem.action.validateism"


def validate_ism():
    # Validate In-Storage Maintenance status and warn user if needed.
    # Check if tool item is marked for ISM before issuing.
    
    try:
        logger.debug(className + ": Validating In-Storage Maintenance status")
        
        # Get the item number
        item_num = mbo.getString("ITEMNUM")
        if not item_num:
            logger.debug(className + ": No item number found")
            return
        
        # Get the ITEM record to check ISM flag
        item_set = mbo.getMboSet("ITEM")
        if item_set is None or item_set.isEmpty():
            logger.debug(className + ": Item not found")
            return
        
        # Get the item mbo
        item_mbo = item_set.getMbo(0)
        if item_mbo is None:
            logger.debug(className + ": Item mbo is null")
            return
        
        # Check if item is marked for In-Storage Maintenance
        is_in_service = item_mbo.getBoolean("ISMINSERVICE")
        if is_in_service:
            # Item is marked for ISM - warn user
            logger.warn(className + ": Item " + item_num + " is marked for In-Storage Maintenance")
            
            # Add warning to mbo warning list
            params = [item_num]
            mbo.getThisMboSet().getWarningList().addWarning(
                mbo.getWarning("inventory", "ismitemwarning", params))
            
            logger.info(className + ": ISM warning added for item " + item_num)
        else:
            logger.debug(className + ": Item " + item_num + " is not marked for ISM")
        
    except Exception as ex:
        logger.error(className + ": Unexpected error - " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

validate_ism()

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "ISSUECURRENTITEM.ACTION.VALIDATEISM",
    "description": "In-Storage Maintenance validation warning (RICE SC-10.17)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "ISSUECURRENTITEM_ACTION_VALIDATEISM",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom action for ISM warning before item issue",
            "objectName": "ISSUECURRENTITEM"
        }
    ]
}
