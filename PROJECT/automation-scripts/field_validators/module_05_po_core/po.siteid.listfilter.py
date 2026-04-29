################
# Script: PO Site ID Field Validator (List Filter)
# Attribute Launch Point
#
# Launch Point: SCPOSITES_LIST
# Objects: PO, TMG_POHISTORY
# Attribute: SITEID
#
# Author: SDK Conversion Tool
#
# Naming Convention: po.siteid.listfilter.py
#
# Conversion: Converted from TMG_FldPOSiteID.java (getList method)
# Original: TMGMaximo\businessobjects\tmg\plus\app\po\TMG_FldPOSiteID.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Yes
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.PO.SITEID; It is being used in MAXATTRIBUTE.TMG_POHISTORY.SITEID
# Purpose: Filters site lookup based on orgid or contractrefnum
#
# Business Logic:
# - If orgid is populated, filters sites to show only sites for that organization
# - If contractrefnum is populated, filters sites to show only sites where contract is authorized
# - Otherwise returns default site list
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - PO Site ID list filter
# 2008-05-24  Shyla Vellal                Original Java implementation
################

from psdi.mbo import SqlFormat
from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    orgid = mbo.getString("orgid")
    contractrefnum = mbo.getString("contractrefnum")
    
    # If orgid is populated, filter sites by organization
    if orgid is not None and orgid != "":
        sql_string = "orgid = '" + orgid + "'"
        site_set = mbo.getMboSet("$site", "SITE", sql_string)
        listAttribute = site_set
    
    # Else if contractrefnum is populated, filter by authorized contract sites
    elif contractrefnum is not None and contractrefnum != "":
        sql_string = "siteid in (select authsiteid from contractauth where contractnum = '" + contractrefnum + "')"
        site_set = mbo.getMboSet("$site", "SITE", sql_string)
        listAttribute = site_set
    
    # Otherwise use default list (no filtering)
    else:
        listAttribute = None
        
except Exception as e:
    logger.error("Error in po.siteid.listfilter: " + str(e))
    raise

# scriptConfig for deployment
scriptConfig = {
    "autoscript": "TMG.PO.SITEID.LIST",
    "description": "Filter site lookup based on orgid or contract",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "launchpoints": [
        {
            "launchpoint": "SCPOSITES_LIST",
            "type": "ATTRIBUTE",
            "object": "PO",
            "attribute": "SITEID",
            "event": "RETRIEVE_LIST",
            "condition": "",
            "description": "Filter SITEID list on PO"
        },
        {
            "launchpoint": "SCPOHISTSITES_LIST",
            "type": "ATTRIBUTE",
            "object": "TMG_POHISTORY",
            "attribute": "SITEID",
            "event": "RETRIEVE_LIST",
            "condition": "",
            "description": "Filter SITEID list on TMG_POHISTORY"
        }
    ]
}
