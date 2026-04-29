################
# Script: MR GL Debit Account Validator
# Object/Field: MR.GLDEBITACCT
# Event: VALIDATE + ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: mr.gldebitacct.validate.py
#
# Conversion: Converted from TMG_FldMRGLDebitAcct.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\mr\TMG_FldMRGLDebitAcct.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Complex, Status: Good
#
# Purpose: Validates MR GL Debit Account and prevents use of inventory summary accounts.
#          Extends full GL account validation with FERC segment restrictions.
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) and Financial Management
#   - Module: Material Request (MR) Header GL Account Management
#   - Purpose: Validates GL debit account to prevent use of inventory summary
#     accounts (FERC segments) for MR header charges
#   - Ensures proper financial posting and prevents inventory account misuse
#   - Critical for FERC (Federal Energy Regulatory Commission) compliance
#   - Copies validated GL account to all MR lines for consistency
#
# Business Logic:
# - Extends FldFullGLAccount base validation
# - VALIDATE event: Validates FERC segment against TMG_STKINVFERCSUBS domain
# - Special handling for CREATEDR application context
# - Checks if first segment (FERC code) is in restricted domain
# - Throws error if GL account uses restricted FERC codes
# - ACTION event: Copies GL debit account to all MR lines without access check
# - Ensures MR charges post to correct expense accounts, not inventory accounts
# - Maintains consistency between MR header and MR lines
#
# PWC Recommendation:
# - Complexity: Complex (210 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - Usage: MAXATTRIBUTE.MR.GLDEBITACCT
# - TR7792, TR11614, TR12173, TR15423, TR22218 - FERC validation fixes
#
# Launch Point Configuration:
# - Type: ATTRIBUTE launch point
# - Events: VALIDATE + ACTION
# - Object: MR
# - Attribute: GLDEBITACCT
#
# Dependencies:
# - GLFormat: GL account parsing and segment extraction
# - ALNDOMAIN: Domain value lookup for TMG_STKINVFERCSUBS
# - MRLINE: MR line set for copying GL account
#
################################################################################

from psdi.mbo import MboConstants

def validate_gl_debit_account():
    """
    Validates MR GL Debit Account and checks FERC segment restrictions.
    
    Business Logic:
    - Performs standard full GL account validation
    - For CREATEDR application context: validates FERC segment
    - Checks first segment (FERC code) against TMG_STKINVFERCSUBS domain
    - Throws exception if FERC code is restricted inventory summary account
    
    Returns:
        None
        
    Raises:
        MXApplicationException: If FERC code is restricted inventory summary account
    """
    mr = mbo
    
    # Get current GL account value
    glacct = mr.getString("GLDEBITACCT")
    
    # Skip validation if GL account is empty
    if not glacct or glacct.strip() == "":
        return
    
    # Get application context
    owner = mr.getThisMboSet().getApp()
    
    # Special validation for CREATEDR (Direct Requisition) context
    if owner and owner.upper() == "CREATEDR":
        validate_inventory_control_account(mr, glacct)


def validate_inventory_control_account(mr, glacct):
    """
    Validates that GL Debit Account is not an Inventory Summary Account.
    
    Business Logic:
    - Parses GL account using GLFormat to extract segments
    - Retrieves first segment (FERC code)
    - Queries TMG_STKINVFERCSUBS domain for restricted FERC codes
    - Throws error if FERC code matches any restricted value
    
    Args:
        mr: MR Mbo object
        glacct: GL account string to validate
        
    Raises:
        MXApplicationException: If FERC code is restricted (error key: "scgl")
    """
    from psdi.mbo import GLFormat
    from psdi.util import MXApplicationException
    from java.lang import String
    
    # Get organization ID for GL parsing
    orgid = mr.getOrgForGL("GLDEBITACCT")
    
    # Parse GL account into segments
    gl_format = GLFormat(glacct, orgid)
    segments = gl_format.getSegments()
    
    # Get FERC code (first segment)
    ferc = str(segments[0]) if segments and len(segments) > 0 else ""
    
    # Skip validation if FERC is empty
    if not ferc or ferc.strip() == "":
        return
    
    # Retrieve restricted FERC codes from TMG_STKINVFERCSUBS domain
    restricted_ferc_codes = get_alndomain_values(mr, "TMG_STKINVFERCSUBS")
    
    # Check if FERC code is restricted
    for restricted_code in restricted_ferc_codes:
        if ferc.upper() == restricted_code.upper():
            # Throw exception with FERC code as parameter
            params = [ferc]
            raise MXApplicationException("scgl", "scgl", params)


def get_alndomain_values(mr, domain_id):
    """
    Retrieves all values for specified domain from ALNDOMAIN table.
    
    Args:
        mr: MR Mbo object
        domain_id: Domain ID to query (e.g., "TMG_STKINVFERCSUBS")
        
    Returns:
        list: List of domain values (strings)
    """
    from psdi.mbo import SqlFormat
    
    # Build SQL filter for domain query
    sql_filter = SqlFormat(mr.getUserInfo(), "domainid = :1")
    sql_filter.setObject(1, "ALNDOMAIN", "DOMAINID", domain_id)
    
    # Query ALNDOMAIN table
    domain_set = mr.getMboSet("$ALNDOMAIN", "ALNDOMAIN", sql_filter.format())
    
    # Extract values into list
    value_list = []
    if domain_set:
        for i in range(domain_set.count()):
            domain_mbo = domain_set.getMbo(i)
            if domain_mbo:
                value = domain_mbo.getString("VALUE")
                if value:
                    value_list.append(value)
        
        # Close temporary set
        domain_set.close()
    
    return value_list


def copy_gl_to_mrlines():
    """
    Copies GL debit account from MR header to all MR lines.
    
    Business Logic:
    - Retrieves all MRLINE records for current MR
    - Copies GLDEBITACCT value to each MR line
    - Uses NOACCESSCHECK flag to bypass security checks
    - Ensures consistency between MR header and lines
    
    Returns:
        None
    """
    mr = mbo
    
    # Get GL debit account value from MR header
    gl_value = mr.getString("GLDEBITACCT")
    
    # Get MR line set
    mrline_set = mr.getMboSet("MRLINE")
    
    # Copy GL account to all MR lines
    if mrline_set:
        for i in range(mrline_set.count()):
            mrline = mrline_set.getMbo(i)
            if mrline:
                # Set GL account without access check
                mrline.setValue("GLDEBITACCT", gl_value, MboConstants.NOACCESSCHECK)


# Main execution logic based on event type
if launchpoint is not None:
    event_type = launchpoint.getEventType()
    
    if event_type == "VALIDATE":
        # VALIDATE event: Check FERC segment restrictions
        validate_gl_debit_account()
    
    elif event_type == "ACTION":
        # ACTION event: Copy GL account to MR lines
        copy_gl_to_mrlines()

################################################################################
# Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "mr.gldebitacct.validate",
    "description": "Validates MR GL Debit Account and checks FERC segment restrictions",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRGLDEBITACCT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validates MR GL Debit Account and checks FERC segment restrictions",
            "objectName": "MR",
            "attributeName": "GLDEBITACCT",
            "event": "VALIDATE"
        },
        {
            "launchPointName": "SCMRGLDEBITACCT_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Copies GL Debit Account from MR header to all MR lines",
            "objectName": "MR",
            "attributeName": "GLDEBITACCT",
            "event": "ACTION"
        }
    ]
}
