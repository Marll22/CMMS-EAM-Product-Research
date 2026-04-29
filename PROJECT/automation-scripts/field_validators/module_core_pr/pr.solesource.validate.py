################
# Script: PR Sole Source VALIDATE Validator
# Object/Field: PR.TMG_SOLESOURCE
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: pr.solesource.validate.py
#
# Conversion: Converted from TMG_FldSoleSource.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\pr\TMG_FldSoleSource.java
#
# Purpose: Enforces documentation requirement for sole source justification
#
# Business Logic:
# - If TMG_SOLESOURCE = 'OTHER':
#   * TMG_DOCAWARDJUST field becomes REQUIRED
#   * User must provide justification text or long description
# - If TMG_SOLESOURCE is not 'OTHER':
#   * TMG_DOCAWARDJUST field is NOT required
#
# PWC Recommendation: Not documented (SC-2.26 Amendment 1 specific)
#
# Launch Points: 1
# - SCPRSOLESOURCE_VALIDATE (PR.TMG_SOLESOURCE, VALIDATE)
#
# Business Case: SC-2.26 Amendment 1 - Sole source procurement rules
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 2009-01-20  Joseph                      Original Java implementation
################

from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.pr.solesource.validate")

# Get the current MboValue object
mbo_value = mbo

try:
    pr_mbo = mbo_value.getMbo()
    sole_source = pr_mbo.getString("TMG_SOLESOURCE")
    
    if sole_source.upper() == "OTHER":
        # Sole source is OTHER - require justification
        # Check if both justification and long description are empty
        if pr_mbo.isNull("TMG_DOCAWARDJUST") and pr_mbo.isNull("TMG_DOCAWARDJUST_longdescription"):
            # Set field as required
            pr_mbo.getMboValue("TMG_DOCAWARDJUST").setRequired(True)
        else:
            # At least one justification field has content
            pr_mbo.getMboValue("TMG_DOCAWARDJUST").setRequired(False)
    else:
        # Not sole source OTHER - no justification required
        pr_mbo.getMboValue("TMG_DOCAWARDJUST").setRequired(False)

except Exception as e:
    logger.error("Error in PR.TMG_SOLESOURCE validation: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "pr.solesource.validate",
    "description": "PR Sole Source VALIDATE - Enforces justification requirement for sole source procurement",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRSOLESOURCE_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Requires TMG_DOCAWARDJUST when sole source type is OTHER",
            "objectName": "PR",
            "attributeName": "TMG_SOLESOURCE",
            "event": "VALIDATE"
        }
    ]
}
