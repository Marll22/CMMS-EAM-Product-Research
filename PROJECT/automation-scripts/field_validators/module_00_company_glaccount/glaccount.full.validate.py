################
# Script: Full GL Account FERC Compliance Validator
# Object/Field: Multiple (77 MAXATTRIBUTE locations)
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: glaccount.full.validate.py
#
# Conversion: Converted from TMG_FldFullGLAccount.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\financial\TMG_FldFullGLAccount.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Comprehensive GL account validation with FERC (Federal Energy Regulatory
#          Commission) compliance checking for inventory and financial transactions.
#
# PWC Business Context:
#   - Business Area: Financial Management and Inventory Transactions
#   - Module: General Ledger Account Validation with FERC Compliance
#   - Purpose: Ensures GL accounts comply with FERC regulations for utility companies
#   - Performs context-sensitive validation based on MBO type and attribute
#   - Critical for inventory transactions and material usage financial posting
#   - Prevents use of restricted FERC codes in inventory GL accounts
#
# Business Logic:
# - VALIDATE event: Context-sensitive FERC validation
# - Checks FERC values only for specific MBOs: INVUSE, MATUSETRANS, MATRECTRANS
# - Extracts first segment (FERC code) from GL account string
# - Validates against TMG_STKINVFERCSUBS domain for disallowed FERC values
# - Throws exception if prohibited FERC segment found
# - Applies to: INVUSE.GLCREDITACCT, MATUSETRANS.TMG_SHFGLACCT, MATRECTRANS.TMG_SHFGLACCT
# - Used across 77 MAXATTRIBUTE locations for comprehensive GL validation
#
# PWC Recommendation:
# - Complexity: Complex (243 lines Java source)
# - Convert to AutoScript: Partially (due to multiple MBO contexts)
# - Status: Good
# - Usage: 77 MAXATTRIBUTE locations including:
#   * CHANGECAPSTATUS.CAPITALACC, COMPANIES.APCONTROLACC/APSUSPENSEACC/RBNIACC
#   * COMPANYACCDEF.RBNIACC/APCONTROLACC, CONTRACTLINE.TMG_GLDEBITACCT
#   * INVADJUSTMENT.CONTROLACC, INVCOST.CONTROLACC, INVENTORY.CONTROLACC
#   * INVOICE.TAX1GL-TAX5GL, LOCATIONS.CONTROLACC/SHRINKAGEACC, And 60+ more
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch points
# - Event: VALIDATE
# - Primary Objects: INVUSE, MATUSETRANS, MATRECTRANS (FERC-specific)
# - Attributes: GLCREDITACCT, TMG_SHFGLACCT
#
# Dependencies:
# - ALNDOMAIN: TMG_STKINVFERCSUBS domain for restricted FERC codes
# - GLFormat: GL account parsing and segment extraction
# - MXApplicationException: Error handling for FERC violations
#
################################################################################

from psdi.mbo import MboConstants, MboSetRemote
from psdi.util import MXApplicationException

def check_ferc_values(mbo, attribute_name):
    # Determines whether FERC validation should be performed based on MBO type and attribute.
    # 
    # Args:
    #     mbo: The MBO being validated
    #     attribute_name: The name of the attribute being validated
    # 
    # Returns:
    #     bool: True if FERC validation is required, False otherwise
    object_name = mbo.getName().upper()
    attr_upper = attribute_name.upper()
    
    # FERC validation applies to specific inventory/material transaction contexts
    ferc_contexts = [
        ("INVUSE", "GLCREDITACCT"),
        ("MATUSETRANS", "TMG_SHFGLACCT"),
        ("MATRECTRANS", "TMG_SHFGLACCT")
    ]
    
    for obj, attr in ferc_contexts:
        if object_name == obj and attr_upper == attr:
            return True
    
    return False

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
                domain_values.append(value.strip())
            domain_mbo = domain_set.moveNext()
        
        domain_set.close()
        return domain_values
        
    except Exception as e:
        service.log_error(f"Error retrieving ALNDOMAIN values for {domain_id}: {str(e)}")
        return []

def validate_ferc_account(mbo, gl_account_value):
    # Validates that the GL account does not contain disallowed FERC values.
    # 
    # Args:
    #     mbo: The MBO being validated
    #     gl_account_value: The GL account string to validate
    # 
    # Raises:
    #     MXApplicationException: If invalid FERC value detected
    if not gl_account_value:
        return
    
    # Get FERC segment (first segment of GL account)
    gl_parts = gl_account_value.split("-")
    if not gl_parts or len(gl_parts) == 0:
        return
    
    ferc_segment = gl_parts[0].strip()
    
    # Get disallowed FERC values from TMG_STKINVFERCSUBS domain
    disallowed_ferc_values = get_aln_domain_values(mbo, "TMG_STKINVFERCSUBS")
    
    # Check if FERC segment matches any disallowed value
    if ferc_segment in disallowed_ferc_values:
        error_key = "tmg_fldFullGLAcct"  # Error message key from Java
        error_params = [ferc_segment]
        raise MXApplicationException(error_key, error_params)

# Main script execution
try:
    # Get current attribute name and value
    attribute_name = launchpoint.getAttributeName()
    gl_account = mbo.getString(attribute_name)
    
    # Determine if FERC validation is required based on context
    if check_ferc_values(mbo, attribute_name):
        service.log_info(f"Performing FERC validation for {mbo.getName()}.{attribute_name}")
        validate_ferc_account(mbo, gl_account)
        service.log_info(f"FERC validation passed for GL Account: {gl_account}")
    else:
        service.log_info(f"No FERC validation required for {mbo.getName()}.{attribute_name}")
    
except MXApplicationException as mx_ex:
    # Re-raise Maximo exceptions
    service.log_error(f"FERC validation failed: {str(mx_ex)}")
    raise
except Exception as e:
    service.log_error(f"Error in Full GL Account validation: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "glaccount.full.validate",
    "description": "Comprehensive GL account validation with FERC compliance checking",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_INVUSE_GLCREDITACCT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "INVUSE",
            "attributeName": "GLCREDITACCT",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validates GL credit account with FERC checking for inventory usage"
        },
        {
            "launchPointName": "TMG_MATUSETRANS_SHFGLACCT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "MATUSETRANS",
            "attributeName": "TMG_SHFGLACCT",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validates SHF GL account with FERC checking for material use transactions"
        },
        {
            "launchPointName": "TMG_MATRECTRANS_SHFGLACCT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "MATRECTRANS",
            "attributeName": "TMG_SHFGLACCT",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validates SHF GL account with FERC checking for material receipt transactions"
        }
    ]
}
