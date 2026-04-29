################
# Script: Partial GL Account Inventory Summary Validator
# Object/Field: GENERIC.GLDEBITACCT (Multiple contexts)
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: glaccount.partial.validate.py
#
# Conversion: Converted from TMG_FldPartialGLAccount.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\financial\TMG_FldPartialGLAccount.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Validates partial GL accounts to ensure they are not Inventory Summary
#          Accounts. Prevents incorrect account classifications in transactions.
#
# PWC Business Context:
#   - Business Area: Financial Accounting - General Ledger Management
#   - Module: GL Debit Account Validation and Classification
#   - Purpose: Ensures GL Debit Accounts are not Inventory Summary Accounts
#   - Maintains proper account segregation between operational and summary accounts
#   - Prevents incorrect financial posting to inventory summary accounts
#   - Used across multiple transaction contexts requiring non-summary GL accounts
#
# Business Logic:
# - VALIDATE event: Validates GL account is not an Inventory Summary Account
# - Retrieves valid Inventory Summary Account codes from TMG_INVSUMMARYACCTS domain
# - Checks if GL account value matches any summary account code
# - Throws exception if GL account is an invalid Inventory Summary Account
# - Enforces proper account classification in financial transactions
# - Prevents misuse of summary accounts for detailed transaction posting
#
# PWC Recommendation:
# - Complexity: Medium (214 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - No external libraries required
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Event: VALIDATE
# - Object: GENERIC (Multiple objects)
# - Attribute: GLDEBITACCT
#
# Dependencies:
# - ALNDOMAIN: TMG_INVSUMMARYACCTS domain for restricted summary accounts
# - MXApplicationException: Error handling for invalid account validation
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

def get_aln_domain_values(mbo, domain_id):
    # Retrieves all valid values for a specified ALNDOMAIN.
    # 
    # Args:
    #     mbo: The MBO context
    #     domain_id: The domain identifier to query
    # 
    # Returns:
    #     list: Array of valid domain values
    try:
        domain_set = mbo.getMboSet("$getALNDomain", "ALNDOMAIN", f"domainid='{domain_id}'")
        domain_values = []
        
        domain_mbo = domain_set.moveFirst()
        while domain_mbo:
            value = domain_mbo.getString("VALUE")
            if value:
                domain_values.append(value.strip().upper())
            domain_mbo = domain_set.moveNext()
        
        domain_set.close()
        return domain_values
        
    except Exception as e:
        service.log_error(f"Error retrieving ALNDOMAIN values for {domain_id}: {str(e)}")
        return []

def string_in_aln_domain(mbo, test_string, domain_id):
    # Checks if a given string exists within a specified ALN domain.
    # 
    # Args:
    #     mbo: The MBO context
    #     test_string: The string to check
    #     domain_id: The domain identifier to query
    # 
    # Returns:
    #     bool: True if string is found in domain values, False otherwise
    if not test_string:
        return False
    
    domain_values = get_aln_domain_values(mbo, domain_id)
    return test_string.strip().upper() in domain_values

def validate_inventory_control_account(mbo, gl_account_value):
    # Validates that the GL Debit Account is not an Inventory Summary Account.
    # 
    # Args:
    #     mbo: The MBO being validated
    #     gl_account_value: The GL account string to validate
    # 
    # Raises:
    #     MXApplicationException: If GL account is an invalid Inventory Summary Account
    if not gl_account_value:
        return
    
    # Check if GL account is in the Inventory Summary Accounts domain
    if string_in_aln_domain(mbo, gl_account_value, "TMG_INVSUMMARYACCTS"):
        error_key = "tmg_fldPartialGLAcct"  # Error message key from Java
        error_params = [gl_account_value]
        raise MXApplicationException(error_key, error_params)

# Main script execution
try:
    # Get current attribute name and value
    attribute_name = launchpoint.getAttributeName()
    gl_account = mbo.getString(attribute_name)
    
    # Perform validation
    service.log_info(f"Validating {mbo.getName()}.{attribute_name} is not an Inventory Summary Account")
    validate_inventory_control_account(mbo, gl_account)
    service.log_info(f"Validation passed for GL Account: {gl_account}")
    
except MXApplicationException as mx_ex:
    # Re-raise Maximo exceptions
    service.log_error(f"GL Account validation failed: {str(mx_ex)}")
    raise
except Exception as e:
    service.log_error(f"Error in Partial GL Account validation: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "glaccount.partial.validate",
    "description": "Validates GL accounts are not Inventory Summary Accounts",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_GLDEBITACCT_PARTIAL_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "GENERIC",
            "attributeName": "GLDEBITACCT",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validates GL Debit Account is not an Inventory Summary Account"
        }
    ]
}
