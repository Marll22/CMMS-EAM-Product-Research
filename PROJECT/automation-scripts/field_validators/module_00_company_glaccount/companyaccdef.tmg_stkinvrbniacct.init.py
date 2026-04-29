################
# Script: Company Account Default Stock Inventory RBNIC Account Initializer
# Object/Field: COMPANYACCDEF.TMG_STKINVRBNIACCT
# Event: INITIALIZE_VALUE
#
# Author: SDK Conversion Tool
#
# Naming Convention: companyaccdef.tmg_stkinvrbniacct.init.py
#
# Conversion: Converted from TMG_FldCompanyAccDefStkInvRBNICAcct.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\financial\TMG_FldCompanyAccDefStkInvRBNICAcct.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Initializes TMG_STKINVRBNIACCT field by setting required flag based on
#          organization's accrual settings for inventory receiving accounting.
#
# PWC Business Context:
#   - Business Area: Financial - Company Account Defaults Configuration
#   - Module: Stock Inventory RB NI (Receiving But Not Invoiced) Account Management
#   - Purpose: Determines if TMG_STKINVRBNIACCT field should be required
#   - Checks organization's TMG_ACCRUEONREC (Accrue on Receipt) attribute
#   - Ensures proper account configuration for accrual-based organizations
#   - Critical for inventory accrual accounting and financial posting
#
# Business Logic:
# - INITIALIZE_VALUE event: Sets field flags during field initialization
# - Retrieves organization's TMG_ACCRUEONREC attribute value
# - If TMG_ACCRUEONREC is true: marks TMG_STKINVRBNIACCT as required field
# - If TMG_ACCRUEONREC is false: leaves TMG_STKINVRBNIACCT as optional
# - Ensures data integrity for organizations using accrual accounting
# - Used in Company Account Defaults for inventory financial configuration
#
# PWC Recommendation:
# - Complexity: Medium (47 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.COMPANYACCDEF.TMG_STKINVRBNIACCT
# - No external libraries required
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Event: INITIALIZE_VALUE
# - Object: COMPANYACCDEF
# - Attribute: TMG_STKINVRBNIACCT
#
# Dependencies:
# - COMPANYACCDEF: TMG_ACCRUEONREC attribute
# - MboConstants: REQUIRED flag
#
################################################################################

from psdi.mbo import MboConstants

# Main script execution
try:
    # Get the organization's accrual on receipt setting
    org_accrue_on_rec = mbo.getBoolean("TMG_ACCRUEONREC")
    
    # If organization uses accrual on receipt, mark TMG_STKINVRBNIACCT as required
    if org_accrue_on_rec:
        mbo.setFieldFlag("TMG_STKINVRBNIACCT", MboConstants.REQUIRED, True)
        service.log_info("TMG_STKINVRBNIACCT set to required due to TMG_ACCRUEONREC=true")
    else:
        service.log_info("TMG_STKINVRBNIACCT not required (TMG_ACCRUEONREC=false)")
    
except Exception as e:
    service.log_error(f"Error initializing Company Account Default Stock Inventory RBNIC Account: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "companyaccdef.tmg_stkinvrbniacct.init",
    "description": "Sets required flag for Stock Inventory RBNIC Account based on organization accrual settings",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_COMPANYACCDEF_STKINVRBNIACCT_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "COMPANYACCDEF",
            "attributeName": "TMG_STKINVRBNIACCT",
            "event": "INITIALIZE_VALUE",
            "condition": "",
            "description": "Initializes TMG_STKINVRBNIACCT required flag based on TMG_ACCRUEONREC"
        }
    ]
}
