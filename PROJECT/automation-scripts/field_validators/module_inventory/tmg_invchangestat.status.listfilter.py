################################################################################
# Script: tmg_invchangestat.status.listfilter.py
# Purpose: Filter inventory status change list to valid transitions
# Original Java: TMG_FldInvChangeStatus.java (136 lines)
# Module: 24 - Virtual Field Validators
# Business Area: Inventory Management - Status Change
# TR/PPM: SC-6.15_Item_Status Extension
#
# PWC Analysis:
# - Complexity: Complex
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.TMG_INVCHANGESTAT.STATUS
#
# Business Logic:
# This script filters the status change list for inventory items to show only
# valid status transitions. It retrieves the full status list from the inventory
# object, then removes statuses that cannot be transitioned to based on the
# current state and business rules. The canChangeStatus() method on the
# TMG_PlusInventory object validates each potential status change.
#
# Key Methods:
# - retrieveList(): Returns filtered list of valid status transitions
#
# Expected Outcome:
# - Retrieves status list from TMG_PlusInventory.getStatusList()
# - Iterates through statuses and tests each with canChangeStatus()
# - Removes invalid status transitions from the list
# - Returns only statuses that inventory can transition to
# - Ensures status changes follow defined business rules
#
# Conversion Notes:
# - Java used getStatusList() to get full status list
# - Java iterated backwards through list to safely remove items
# - Python uses same pattern: iterate backwards, test, remove
# - Java caught MXException to identify invalid transitions
# - Python uses same exception handling pattern
# - Requires TMG_PlusInventory object with canChangeStatus() method
################################################################################

from psdi.util import MXException
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.tmg_invchangestat.status.listfilter")


def retrieveList(mboValue, mbo):
    # Filter status list to show only valid status transitions for inventory.
    # Tests each status with canChangeStatus() and removes invalid ones.
    #
    # Args:
    #   mboValue: The MboValue object for the STATUS field
    #   mbo: The current TMG_INVCHANGESTAT MBO (virtual)
    #
    # Returns:
    #   MboSetRemote: Filtered list of valid status values
    
    try:
        # Get the owner inventory object
        inventory = mbo.getOwner()
        
        if inventory is None:
            logger.error("No inventory owner found for status change")
            return None
        
        logger.debug("Getting status list for inventory: " + str(inventory.getString("itemnum")))
        
        # Get the full status list from inventory
        status_list = inventory.getStatusList()
        
        if status_list is None:
            logger.debug("No status list available")
            return None
        
        # Count total statuses
        num_status = 0
        temp_mbo = status_list.getMbo(num_status)
        while temp_mbo is not None:
            num_status = num_status + 1
            temp_mbo = status_list.getMbo(num_status)
        
        logger.debug("Total statuses in list: " + str(num_status))
        
        # Iterate backwards through the list to safely remove invalid statuses
        i = num_status - 1
        while i >= 0:
            try:
                status_mbo = status_list.getMbo(i)
                
                if status_mbo is not None:
                    status_value = status_mbo.getString("value")
                    
                    # Test if inventory can change to this status
                    try:
                        inventory.canChangeStatus(status_value)
                        logger.debug("Status " + status_value + " is valid")
                    except MXException as me:
                        # Status change is not allowed, remove from list
                        logger.debug("Status " + status_value + " is invalid, removing: " + str(me))
                        status_list.remove(status_mbo)
                        
            except Exception as e:
                logger.error("Error processing status at index " + str(i) + ": " + str(e))
            
            i = i - 1
        
        logger.debug("Filtered status list returned")
        return status_list
        
    except Exception as e:
        logger.error("Error filtering status change list: " + str(e))
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "tmg_invchangestat.status.listfilter",
    "description": "Filter inventory status change list to valid transitions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVCHANGESTATUS_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_INVCHANGESTAT",
            "attributeName": "STATUS",
            "description": "Show only valid status transitions for inventory items",
            "retrieveList": True
        }
    ]
}
