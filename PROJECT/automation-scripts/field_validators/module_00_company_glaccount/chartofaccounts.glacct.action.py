################
# Script: Chart of Accounts GL Account Action Override
# Object/Field: CHARTOFACCOUNTS.GLACCT
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: chartofaccounts.glacct.action.py
#
# Conversion: Converted from TMG_FldChartOfAcctGLAcct.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\financial\TMG_FldChartOfAcctGLAcct.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Simple, Status: Good
#
# Purpose: Overrides default action behavior for GL Account in Chart of Accounts.
#          Disables standard action processing to prevent unwanted side effects.
#
# PWC Business Context:
#   - Business Area: Financial - Chart of Accounts and General Ledger Management
#   - Module: Financial Account Configuration
#   - Purpose: Prevents default MAXTableDomain action from executing
#   - Allows custom control over GL account behavior in Chart of Accounts
#   - Ensures no unintended side effects during GL account modifications
#
# Business Logic:
# - ACTION event: Performs no operation (empty action override)
# - Prevents superclass action() from executing
# - Used for custom GL account field behavior control
# - No validation or data manipulation required
#
# PWC Recommendation:
# - Complexity: Simple (28 lines Java source)
# - Convert to AutoScript: Partially
# - Status: Good
# - No external libraries required
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Event: ACTION
# - Object: CHARTOFACCOUNTS
# - Attribute: GLACCT
#
# Dependencies:
# - None
#
################################################################################

from psdi.mbo import MboConstants

# Main script execution
# Override action behavior by performing no operation
# This prevents the default MAXTableDomain action from executing
# The Java implementation had an empty action() method that did not call super.action()
# No action required - script exits normally without performing any operations

# Script configuration
scriptConfig = {
    "autoscript": "chartofaccounts.glacct.action",
    "description": "Disables default action for Chart of Accounts GL Account validation",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CHARTOFACCOUNTS_GLACCT_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "CHARTOFACCOUNTS",
            "attributeName": "GLACCT",
            "event": "ACTION",
            "condition": "",
            "description": "Prevents default GL account action in Chart of Accounts"
        }
    ]
}
