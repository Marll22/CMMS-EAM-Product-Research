################
# Script: PO Organization ID Field Validator (Action)
# Attribute Launch Point
#
# Launch Point: SCPOORGID_ACTION
# Objects: PO, TMG_POHISTORY
# Attribute: ORGID
#
# Author: SDK Conversion Tool
#
# Naming Convention: po.orgid.action.py
#
# Conversion: Converted from TMG_FldPOOrgID.java (action method)
# Original: TMGMaximo\businessobjects\tmg\plus\app\po\TMG_FldPOOrgID.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: Uses Maximo AUTOKEY service for PONUM generation
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.PO.ORGID; It is being used in MAXATTRIBUTE.TMG_POHISTORY.ORGID
# Purpose: Clears siteid and generates new ponum when orgid changes
#
# Business Logic:
# - If ORGID is cleared (null), also clears SITEID and PONUM
# - If ORGID is set to a value, generates new PONUM from AUTOKEY for that organization
# - Retrieves autokey seed, increments it, and formats PONUM with prefix if defined
# - Updates autokey seed after generating new PONUM
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - PO Org ID action
# 2008-05-24  Shyla Vellal                Original Java implementation
################

from psdi.mbo import MboConstants
from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    orgid = mbo.getString("orgid")
    
    # If ORGID is cleared, also clear SITEID and PONUM
    if orgid is None or orgid == "":
        mbo.setValueNull("siteid", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        mbo.setValueNull("ponum", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    # If ORGID has a value, generate new PONUM from AUTOKEY for that org
    else:
        # Query AUTOKEY table for this org's PONUM autokey
        sql_string = "orgid = '" + orgid + "' and autokeyname = 'PONUM'"
        autokey_set = mbo.getMboSet("$autokeySet", "AUTOKEY", sql_string)
        
        if autokey_set.count() > 0:
            autokey_mbo = autokey_set.getMbo(0)
            
            # Get current seed and increment it
            seed = autokey_mbo.getInt("seed") + 1
            new_ponum = str(seed)
            
            # Add prefix if defined
            prefix = autokey_mbo.getString("prefix")
            if prefix is not None and prefix != "":
                new_ponum = prefix + new_ponum
            
            # Set the new PONUM
            mbo.setValue("ponum", new_ponum, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Update the seed in AUTOKEY table
            autokey_mbo.setValue("seed", seed, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
except Exception as e:
    logger.error("Error in po.orgid.action: " + str(e))
    raise

# scriptConfig for deployment
scriptConfig = {
    "autoscript": "TMG.PO.ORGID.ACTION",
    "description": "Clear site and generate new ponum when org changes",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "launchpoints": [
        {
            "launchpoint": "SCPOORGID_ACTION",
            "type": "ATTRIBUTE",
            "object": "PO",
            "attribute": "ORGID",
            "event": "VALIDATE",
            "condition": "",
            "description": "Clear SITEID and generate PONUM on PO"
        },
        {
            "launchpoint": "SCPOHISTORGID_ACTION",
            "type": "ATTRIBUTE",
            "object": "TMG_POHISTORY",
            "attribute": "ORGID",
            "event": "VALIDATE",
            "condition": "",
            "description": "Clear SITEID and generate PONUM on TMG_POHISTORY"
        }
    ]
}
