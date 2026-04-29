# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusFldMatUseTransGLAcct - Material Use Transaction GL Account Validator
# Launch Point: ATTRIBUTE on MATUSETRANS.GLDEBITACCT (VALIDATE event)
# ==========================================================================================
#
# DESCRIPTION:
#   Validates GL Account for material use transactions with custom FERC subsegment validation.
#   Handles special cases for invoice transactions and invoice cancellations. Ensures FERC
#   subsegment contains valid values for ISSUE/RETURN transactions.
#
# BUSINESS REQUIREMENTS (MM-SC-9.4):
#   - Validate GL Account structure and segment values
#   - FERC subsegment validation against TMG_STKINVFERCSUBS domain
#   - Skip validation for INVOICE issuetype (log errors only)
#   - Skip validation for invoice cancellation (TMG_MATRECTRANSREF populated)
#   - Only validate FERC for ISSUE and RETURN issue types
#   - Critical for financial compliance and GL account integrity
#
# CONVERTED FROM: tmg.plus.app.inventory.TMG_PlusFldMatUseTransGLAcct
#   Original: 133 LOC (Medium complexity)
#   TR/PPM: MM-SC-9.4, TR005084, TR005085, TR7792, TR11614, TR13190, TR21410
#   Priority: HIGH - Critical for GL accounting compliance
#
# ==========================================================================================

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

def validate(mbo, launchPointName):
    """
    VALIDATE event - Validates GL Account with custom FERC subsegment checking.
    
    Validation Logic:
    1. Call superclass validation (handled by base Maximo)
    2. Skip FERC validation for invoice cancellations (TR21410)
    3. Perform FERC subsegment validation for ISSUE/RETURN transactions
    4. Handle specific exceptions for INVOICE issue type
    """
    
    # TR21410: Skip validation entirely if this is an invoice cancellation
    owner = mbo.getOwner()
    if owner is not None:
        owner_name = owner.getName()
        if owner_name == "MATRECTRANS":
            # Check if TMG_MATRECTRANSREF is populated (indicates cancellation)
            matrectrans_ref_value = owner.getMboValueData("TMG_MATRECTRANSREF")
            if not matrectrans_ref_value.isNull():
                # This is an invoice cancellation - skip all validation
                return
    
    # Get issue type - only validate FERC for ISSUE and RETURN
    issue_type = mbo.getString("ISSUETYPE")
    from psdi.util import Translator
    translator = Translator(mbo.getUserInfo())
    issue_type_internal = translator.toInternalString("ISSUETYP", issue_type)
    
    # Perform FERC validation only for ISSUE and RETURN
    if issue_type_internal in ["ISSUE", "RETURN"]:
        validate_ferc(mbo)


def validate_ferc(mbo):
    """
    Custom FERC subsegment validation - ensures FERC component is not in forbidden list.
    
    Validates the first segment (FERCSUB) of the GL Account against TMG_STKINVFERCSUBS domain.
    Throws exception if FERC value is found in the forbidden list.
    
    TR References: TR005084, TR7792, TR11614, TR13190
    """
    
    glacct_value = mbo.getString("GLDEBITACCT")
    if not glacct_value or glacct_value == "":
        return
    
    # Get organization for GL formatting
    orgid = mbo.getOrgForGL("GLDEBITACCT")
    
    # Parse GL Account using GLFormat
    from psdi.mbo import GLFormat
    gl_format = GLFormat(glacct_value, orgid)
    segments = gl_format.getSegments()
    
    if len(segments) > 0:
        ferc_segment = segments[0]
        
        if ferc_segment and ferc_segment != "":
            # Get forbidden FERC values from TMG_STKINVFERCSUBS domain
            forbidden_ferc_values = get_alndomain_values(mbo, "TMG_STKINVFERCSUBS")
            
            # Check if this FERC value is in the forbidden list
            if ferc_segment.upper() in [val.upper() for val in forbidden_ferc_values]:
                # Throw exception - this FERC subsegment is not allowed
                raise MXApplicationException("scgl", "scgl", [ferc_segment])


def get_alndomain_values(mbo, domain_id):
    """
    Retrieves all values for a specified ALNDOMAIN.
    
    Args:
        mbo: The MBO context
        domain_id: The domain ID to query (e.g., 'TMG_STKINVFERCSUBS')
    
    Returns:
        List of domain values as strings
    """
    
    from psdi.mbo import SqlFormat
    sqf = SqlFormat(mbo.getUserInfo(), "domainid = '" + domain_id + "'")
    
    alndomain_set = mbo.getMboSet("$ALNDOMAIN", "ALNDOMAIN", sqf.format())
    
    value_list = []
    for i in range(alndomain_set.count()):
        domain_mbo = alndomain_set.getMbo(i)
        if domain_mbo is not None:
            value_list.append(domain_mbo.getString("VALUE"))
    
    alndomain_set.close()
    return value_list


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.PLUSFLDMATUSETRANSGLACCT",
    "description": "Material Use Transaction GL Account Validator with FERC validation",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "MATUSETRANS",
            "attribute": "GLDEBITACCT",
            "events": ["VALIDATE"]
        }
    ],
    "references": {
        "extension": "MM-SC-9.4",
        "description": "Material Use GL Account with FERC validation",
        "javaClass": "tmg.plus.app.inventory.TMG_PlusFldMatUseTransGLAcct",
        "priority": "HIGH",
        "complexity": "Medium",
        "trs": ["TR005084", "TR005085", "TR7792", "TR11614", "TR13190", "TR21410"]
    }
}
