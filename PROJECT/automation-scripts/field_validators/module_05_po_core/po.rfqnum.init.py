################
# Script: PO Line RFQ Number Field Validator
# Attribute Launch Point
#
# Launch Point: SCPORFQNUM
# Object: POLINE
# Attribute: RFQNUM
#
# Author: SDK Conversion Tool
#
# Naming Convention: po.rfqnum.init.py
#
# Conversion: Converted from TMG_FldPOLineRFQNum.java
# Original: TMGMaximo\businessobjects\tmg\app\po\TMG_FldPOLineRFQNum.java
#
# ** PWC Recommendation **
# Complexity: Simple
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.POLINE.RFQNUM
# Purpose: Initializes PO Line RFQ Number by populating PRNUM and PRLINENUM from PRLINE
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - Field validator for PO Line RFQ Number
################

from psdi.mbo import MboConstants
from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    polineid = mbo.getString("POLINEID")
    siteid = mbo.getString("SITEID")
    orgid = mbo.getString("ORGID")
    
    where_clause = "polineid = '" + polineid + "' and siteid = '" + siteid + "' and orgid = '" + orgid + "'"
    prline_set = mbo.getMboSet("$prline_init", "PRLINE", where_clause)
    prline_set.setAppWhere("")
    prline_set.reset()
    
    prline = prline_set.getMbo(0)
    
    if prline is not None:
        prnum = prline.getString("PRNUM")
        prlinenum = prline.getString("PRLINENUM")
        mbo.setValue("PRNUM", prnum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        mbo.setValue("PRLINENUM", prlinenum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
except Exception as e:
    logger.error("Error in po.rfqnum.init: " + str(e))
    raise

# scriptConfig for deployment
scriptConfig = {
    "autoscript": "TMG.POLINE.RFQNUM.INIT",
    "description": "Initialize PO Line RFQ Number from PRLINE",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "launchpoints": [
        {
            "launchpoint": "SCPORFQNUM",
            "type": "ATTRIBUTE",
            "object": "POLINE",
            "attribute": "RFQNUM",
            "event": "INITIALIZE",
            "condition": "",
            "description": "Initialize RFQNUM field on POLINE"
        }
    ]
}
