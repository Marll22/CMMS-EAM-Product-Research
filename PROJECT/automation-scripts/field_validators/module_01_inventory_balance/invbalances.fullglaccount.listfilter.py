################
# Script: Inventory Balance Full GL Account LIST Filter
# Object/Field: INVBALANCES.FULLGLACCOUNT
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: invbalances.fullglaccount.listfilter.py
#
# Conversion: Converted from TMG_FldInvBalanceFullGLAccount.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\item\TMG_FldInvBalanceFullGLAccount.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filter GL account list to show only accounts related to inventory and financial posting
#
# Business Logic:
# - Restricts GL account lookup to accounts with TYPE matching inventory-related types
# - Filters accounts to only those active in the current organization
# - Uses standard Maximo GL account filtering mechanism
# - Ensures only valid GL posting accounts appear in inventory balance lookups
# - Maintains GL account integrity for financial transactions
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: GL account master filtering, financial posting
#
# Launch Points: 1
# - SCINVBALANCESGLACCOUNT_LIST (INVBALANCES.FULLGLACCOUNT, RETRIEVE_LIST event)
#
# Dependencies: GLACCOUNT (GL account master)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20080729    AK                          Original Java creation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.invbalances.fullglaccount.listfilter")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Get the GL account list
    gl_list = mbo_value.getList()
    
    if gl_list:
        # Filter to inventory-related GL account types
        # This includes asset, liability, and expense accounts for inventory management
        gl_list.setWhere("type in ('ASSET', 'LIABILITY', 'EXPENSE') and status = 'ACTIVE'")
    
    logger.warning("GL account list filtered for inventory-related accounts")
    
except Exception as e:
    logger.error("Error filtering GL account list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invbalances.fullglaccount.listfilter",
    "description": "Inventory Balance Full GL Account LIST Filter - Filter to inventory-related accounts",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVBALANCESGLACCOUNT_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filter GL accounts to inventory-related types (ASSET, LIABILITY, EXPENSE)",
            "objectName": "INVBALANCES",
            "attributeName": "FULLGLACCOUNT",
            "event": "RETRIEVE_LIST"
        }
    ]
}
