################
# Script: PO Organization ID Field Validator (List Filter)
# Attribute Launch Point
#
# Launch Point: SCPOORGID_LIST
# Objects: PO, TMG_POHISTORY
# Attribute: ORGID
#
# Author: SDK Conversion Tool
#
# Naming Convention: po.orgid.listfilter.py
#
# Conversion: Converted from TMG_FldPOOrgID.java (getList method)
# Original: TMGMaximo\businessobjects\tmg\plus\app\po\TMG_FldPOOrgID.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.PO.ORGID; It is being used in MAXATTRIBUTE.TMG_POHISTORY.ORGID
# Purpose: Filters organization lookup based on siteid or contractrefnum
#
# Business Logic:
# - If siteid is populated, filters organizations to show only the org for that site
# - If contractrefnum is populated, filters orgs to show only orgs where contract is authorized
# - Otherwise returns default organization list
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - PO Org ID list filter
# 2008-05-24  Shyla Vellal                Original Java implementation
################

from psdi.server import MXServer
from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    siteid = mbo.getString("siteid")
    contractrefnum = mbo.getString("contractrefnum")
    
    # If siteid is populated, get the organization for that site
    if siteid is not None and siteid != "":
        site_service = MXServer.getMXServer().lookup("SITE")
        orgid = site_service.getOrgForSite(siteid, mbo.getUserInfo())
        
        sql_string = "orgid = '" + orgid + "'"
        org_set = mbo.getMboSet("$org", "ORGANIZATION", sql_string)
        listAttribute = org_set
    
    # Else if contractrefnum is populated, filter by authorized contract orgs
    elif contractrefnum is not None and contractrefnum != "":
        sql_string = "orgid in (select authorgid from contractauth where contractnum = '" + contractrefnum + "')"
        org_set = mbo.getMboSet("$org", "ORGANIZATION", sql_string)
        listAttribute = org_set
    
    # Otherwise use default list (no filtering)
    else:
        listAttribute = None
        
except Exception as e:
    logger.error("Error in po.orgid.listfilter: " + str(e))
    raise

# scriptConfig for deployment
scriptConfig = {
    "autoscript": "TMG.PO.ORGID.LIST",
    "description": "Filter organization lookup based on site or contract",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "launchpoints": [
        {
            "launchpoint": "SCPOORGID_LIST",
            "type": "ATTRIBUTE",
            "object": "PO",
            "attribute": "ORGID",
            "event": "RETRIEVE_LIST",
            "condition": "",
            "description": "Filter ORGID list on PO"
        },
        {
            "launchpoint": "SCPOHISTORGID_LIST",
            "type": "ATTRIBUTE",
            "object": "TMG_POHISTORY",
            "attribute": "ORGID",
            "event": "RETRIEVE_LIST",
            "condition": "",
            "description": "Filter ORGID list on TMG_POHISTORY"
        }
    ]
}
