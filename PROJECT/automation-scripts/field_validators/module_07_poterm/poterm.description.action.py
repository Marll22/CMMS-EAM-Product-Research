################
# Script: PO Term Description Field Validator (Action)
# Attribute Launch Point
#
# Launch Point: SCPOTERMDESCR_ACTION
# Object: POTERM
# Attribute: DESCRIPTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: poterm.description.action.py
#
# Conversion: Converted from TMG_FldPOTermDescription.java (action method)
# Original: TMGMaximo\businessobjects\tmg\app\po\TMG_FldPOTermDescription.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: Organization-specific logic for ORG1
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.POTERM.DESCRIPTION
# Purpose: Prevents POTERM description sync with TERM for ORG1 Commercial terms in WAPPR status
#
# Business Logic:
# - For PO Terms in WAPPR status
# - For ORG1 organization only
# - For COMMERCIAL plustype only
# - When DESCRIPTION is modified, reverts TERMID and CANEDIT to previous values
# - This prevents the base class from overriding the custom description with TERM.DESCRIPTION
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - Field validator for PO Term Description Action
################

from psdi.mbo import MboConstants
from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    owner_po = mbo.getOwner()
    
    if owner_po is not None:
        po_status = owner_po.getString("STATUS")
        poterm_orgid = mbo.getString("ORGID")
        poterm_plustype = mbo.getString("PLUSTYPE")
        
        description_mbovalue = mbo.getMboValue("DESCRIPTION")
        current_description = mbo.getString("DESCRIPTION")
        previous_description = description_mbovalue.getPreviousValue().asString()
        
        if (po_status == "WAPPR" and 
            poterm_orgid.upper() == "ORG1" and 
            poterm_plustype.upper() == "COMMERCIAL" and
            current_description != previous_description):
            
            termid_mbovalue = mbo.getMboValue("TERMID")
            canedit_mbovalue = mbo.getMboValue("CANEDIT")
            
            prev_canedit = canedit_mbovalue.getPreviousValue().asBoolean()
            prev_termid = termid_mbovalue.getPreviousValue().asString()
            
            mbo.setValue("TERMID", prev_termid, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("CANEDIT", prev_canedit, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
except Exception as e:
    logger.error("Error in poterm.description.action: " + str(e))
    raise

# scriptConfig for deployment
scriptConfig = {
    "autoscript": "TMG.POTERM.DESCRIPTION.ACTION",
    "description": "Prevent POTERM description sync for ORG1 Commercial in WAPPR",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "launchpoints": [
        {
            "launchpoint": "SCPOTERMDESCR_ACTION",
            "type": "ATTRIBUTE",
            "object": "POTERM",
            "attribute": "DESCRIPTION",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validate POTERM DESCRIPTION for ORG1"
        }
    ]
}
