################################################################################
# Script:
# Object Launch Point - APPVALIDATE (Custom Validation Override)
#
# Launch Point: ISSUECURRENTITEM.OBJ.APPVALIDATE
# Object: ISSUECURRENTITEM
#
# Author: Converted from Java MBO TMG_IssueCurrentItem
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_IssueCurrentItem.java
#                                         appValidate() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Low
# - Status: Converted to Python automation script
# - Business Area: Inventory / Tool Management
#
################################################################################
#
# DESCRIPTION:
#   Validation override for tool inventory type changes.
#   Prevents changing TOOLINVTYPE if tool has committed transactions.
#
# BUSINESS REQUIREMENTS (TR 13190):
#   - Check if TOOLINVTYPE field was modified
#   - Prevent change if tool has committed inventory transactions
#   - Raise error if change attempted on committed tool
#
# CONVERTED FROM: tmg.app.inventory.virtual.TMG_IssueCurrentItem.appValidate()
#   Original: Java virtual MBO appValidate() method
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.ISSUECURRENTITEM")
className = "issuecurrentitem.obj.appvalidate"

# Main script execution
try:
    logger.debug(className + ": Validating tool inventory type change")
    
    # Check if TOOLINVTYPE field was modified
    if mbo.toBeUpdated() and mbo.isModified("TOOLINVTYPE"):
        logger.debug(className + ": TOOLINVTYPE field was modified")
        
        # Get the item number
        item_num = mbo.getString("ITEMNUM")
        if item_num:
            # Check if there are any committed inventory transactions for this tool
            site_id = mbo.getString("SITEID")
            inv_trans_set = mbo.getMboSet("$TOOLTRANS", "INVTRANS", 
                                         "ITEMNUM='" + item_num + "' AND SITEID='" + site_id + "'")
            
            if inv_trans_set and not inv_trans_set.isEmpty():
                # Check if any transactions exist (which would indicate tool is in use)
                trans_count = inv_trans_set.count()
                if trans_count > 0:
                    # Tool has committed transactions - cannot change type
                    logger.warn(className + ": Tool has " + str(trans_count) + " transactions - cannot change type")
                    params = [item_num]
                    raise MXException("inventory", "cannotchangetoolinvtype", params)
            
            # Clean up the temporary mboset
            if inv_trans_set:
                inv_trans_set.cleanup()
    
    logger.debug(className + ": Tool inventory type validation successful")
    
except MXException as mx_ex:
    logger.error(className + ": MXException - " + str(mx_ex))
    raise
except Exception as ex:
    logger.error(className + ": Unexpected error - " + str(ex))
    raise MXException("system", "generalerror", [str(ex)])

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "ISSUECURRENTITEM.OBJ.APPVALIDATE",
    "description": "Validate tool inventory type changes (TR 13190)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "ISSUECURRENTITEM_OBJ_APPVALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validation for tool inventory type change restrictions",
            "objectName": "ISSUECURRENTITEM",
            "save": True,
            "update": True,
            "add": False,
            "delete": False,
            "beforeSave": False
        }
    ]
}
