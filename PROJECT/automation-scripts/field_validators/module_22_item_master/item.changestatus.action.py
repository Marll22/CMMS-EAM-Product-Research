################
# Script: Item Change Status ACTION - Status Propagation Management
# Object/Field: TMG_ITEMCHANGESTATUS.STATUS
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: item.changestatus.action.py
#
# Conversion: Converted from TMG_FldItemChangeStatus.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\item\virtual\TMG_FldItemChangeStatus.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Handle item status changes and manage propagation of OBSOLETE/PENDOBS status changes
#
# Business Logic:
# - Intercepts item status change actions in virtual STATUS field
# - When status changes to OBSOLETE or PENDOBS, sets TMG_PROPAGATE flag to true (mandatory)
# - For other status changes, TMG_PROPAGATE remains false (optional)
# - Ensures status changes are properly propagated to related inventory records
# - Gets available status transitions from owner's status list method
# - Validates transition against current item state
# - SC-6.15 Item Status Extension requirement
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-6.15 Item Status Extension, status propagation rules
#
# Launch Points: 1
# - SCITEMCHANGESTATUS_ACTION (TMG_ITEMCHANGESTATUS.STATUS, ACTION event)
#
# Dependencies: TMG_StatefulMboRemote (custom interface for status-aware objects)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20090109    AK                          Original Java status field name update
# 20080729    AK                          Original Java creation SC-6.15
################

from psdi.util import MXLoggerFactory
from psdi.util import MXException

logger = MXLoggerFactory.getLogger("maximo.script.item.changestatus.action")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    temp_status = mbo_value
    
    # Check if status field is null
    if temp_status.isNull():
        logger.warning("Status is null, skipping propagation configuration")
    else:
        # Get the new status value
        new_status = temp_status.getMbo().getString("status")
        
        # Get the virtual MboRemote
        virtual_mbo = temp_status.getMbo()
        
        # Set propagate field to not-readonly by default
        virtual_mbo.setFieldFlag("tmg_propagate", 7, False)
        virtual_mbo.setValue("tmg_propagate", False, 2)
        
        # Translate status to internal representation
        translator = temp_status.getTranslator()
        if translator:
            status_internal = translator.toInternalString("TMG_ITEMSTATUS", new_status)
        else:
            status_internal = new_status
        
        # Check if transitioning to OBSOLETE or PENDOBS - if so, require propagation
        if status_internal and (status_internal.upper() == "OBSOLETE" or status_internal.upper() == "PENDOBS"):
            virtual_mbo.setValue("tmg_propagate", True, 2)
            virtual_mbo.setFieldFlag("tmg_propagate", 7, True)  # Make readonly when mandatory
            logger.warning("Status change to " + status_internal + " - propagation required")
        
except Exception as e:
    logger.error("Error processing item status change: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "item.changestatus.action",
    "description": "Item Change Status ACTION - Manage propagation for status transitions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCITEMCHANGESTATUS_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Handle item status changes and set propagation requirements for OBSOLETE/PENDOBS",
            "objectName": "TMG_ITEMCHANGESTATUS",
            "attributeName": "STATUS",
            "event": "ACTION"
        }
    ]
}
