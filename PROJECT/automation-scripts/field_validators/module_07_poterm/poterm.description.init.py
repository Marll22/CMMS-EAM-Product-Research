################
# Script: PO Term Description Field Validator (Initialize)
# Attribute Launch Point
#
# Launch Point: SCPOTERMDESCR_INIT
# Object: POTERM
# Attribute: DESCRIPTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: poterm.description.init.py
#
# Conversion: Converted from TMG_FldPOTermDescription.java (initValue method)
# Original: TMGMaximo\businessobjects\tmg\app\po\TMG_FldPOTermDescription.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: Organization-specific logic for ORG1
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.POTERM.DESCRIPTION
# Purpose: Makes POTERM description editable for ORG1 Commercial terms in WAPPR status
#
# Business Logic:
# - For PO Terms in WAPPR status
# - For ORG1 organization only
# - For COMMERCIAL plustype only
# - Removes READONLY flag from DESCRIPTION field to allow editing
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - Field validator for PO Term Description Init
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
        
        if (po_status == "WAPPR" and 
            poterm_orgid.upper() == "ORG1" and 
            poterm_plustype.upper() == "COMMERCIAL"):
            
            mbo.setFlag(MboConstants.READONLY, False)
            mbo.setFieldFlag("DESCRIPTION", MboConstants.READONLY, False)
            mbo.setFieldFlag("DESCRIPTION_LONGDESCRIPTION", MboConstants.READONLY, False)
            
except Exception as e:
    logger.error("Error in poterm.description.init: " + str(e))
    raise

# scriptConfig for deployment
scriptConfig = {
    "autoscript": "TMG.POTERM.DESCRIPTION.INIT",
    "description": "Make POTERM description editable for ORG1 Commercial in WAPPR",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "launchpoints": [
        {
            "launchpoint": "SCPOTERMDESCR_INIT",
            "type": "ATTRIBUTE",
            "object": "POTERM",
            "attribute": "DESCRIPTION",
            "event": "INITIALIZE",
            "condition": "",
            "description": "Initialize POTERM DESCRIPTION for ORG1"
        }
    ]
}
