################################################################################
# Script: pr.tmg_solesource.validate.py
# Purpose: Conditional required field validation for TMG_SOLESOURCE
# Original Java: TMG_FldSoleSource.java (76 lines)
# Module: 21 - PR (Purchase Requisition)
# Business Area: Purchase Requisition Sole Source Documentation
# TR/PPM: None specified
#
# PWC Analysis:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.PR.TMG_SOLESOURCE
#
# Business Logic:
# This script enforces conditional required field logic for the TMG_DOCAWARDJUST
# field based on the value of TMG_SOLESOURCE. When TMG_SOLESOURCE is set to 
# "OTHER", the TMG_DOCAWARDJUST field (Award/Justification Documentation) becomes
# required. The validation checks both the main field and its longdescription 
# field to determine if at least one contains data before requiring input.
#
# Key Methods:
# - validate(): Enforces conditional required field logic
#
# Expected Outcome:
# - When TMG_SOLESOURCE = "OTHER":
#   * If both TMG_DOCAWARDJUST and TMG_DOCAWARDJUST_longdescription are null,
#     make TMG_DOCAWARDJUST required
#   * If either field has data, make TMG_DOCAWARDJUST not required
# - When TMG_SOLESOURCE != "OTHER":
#   * Make TMG_DOCAWARDJUST not required
# - Ensures proper documentation when "OTHER" sole source reason is selected
#
# Conversion Notes:
# - Java used equalsIgnoreCase() for case-insensitive comparison
# - Python uses upper() for normalization
# - Java used isNull() for both regular and longdescription fields
# - Python uses same isNull() pattern for both field types
# - Uses setFieldFlag() with MboConstants.REQUIRED for required status
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.pr.tmg_solesource.validate")


def runValidate(mboValue, mbo):
    # Enforce conditional required field logic for TMG_DOCAWARDJUST
    # based on TMG_SOLESOURCE value.
    #
    # When TMG_SOLESOURCE is "OTHER", TMG_DOCAWARDJUST becomes required
    # unless either the main field or longdescription contains data.
    #
    # Args:
    #   mboValue: The MboValue object for the TMG_SOLESOURCE field
    #   mbo: The current PR MBO
    
    try:
        # Get the TMG_SOLESOURCE value
        tmg_solesource = mbo.getString("TMG_SOLESOURCE")
        
        # Check if TMG_SOLESOURCE is "OTHER" (case-insensitive)
        if tmg_solesource and tmg_solesource.upper() == "OTHER":
            # Check if both TMG_DOCAWARDJUST and its longdescription are null
            is_docawardjust_null = mbo.isNull("TMG_DOCAWARDJUST")
            is_longdesc_null = mbo.isNull("TMG_DOCAWARDJUST_longdescription")
            
            if is_docawardjust_null and is_longdesc_null:
                # Both fields are null, make TMG_DOCAWARDJUST required
                logger.debug("TMG_SOLESOURCE is OTHER and both documentation fields are null, making TMG_DOCAWARDJUST required")
                mbo.setFieldFlag("TMG_DOCAWARDJUST", MboConstants.REQUIRED, True)
            else:
                # At least one field has data, make TMG_DOCAWARDJUST not required
                logger.debug("TMG_SOLESOURCE is OTHER but documentation provided, TMG_DOCAWARDJUST not required")
                mbo.setFieldFlag("TMG_DOCAWARDJUST", MboConstants.REQUIRED, False)
        else:
            # TMG_SOLESOURCE is not "OTHER", make TMG_DOCAWARDJUST not required
            logger.debug("TMG_SOLESOURCE is not OTHER, TMG_DOCAWARDJUST not required")
            mbo.setFieldFlag("TMG_DOCAWARDJUST", MboConstants.REQUIRED, False)
            
    except Exception as e:
        logger.error("Error validating TMG_SOLESOURCE: " + str(e))
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "pr.tmg_solesource.validate",
    "description": "Conditional required field validation for TMG_SOLESOURCE",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSOLESOURCE_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PR",
            "attributeName": "TMG_SOLESOURCE",
            "description": "Make TMG_DOCAWARDJUST required when TMG_SOLESOURCE is OTHER",
            "runValidate": True
        }
    ]
}
