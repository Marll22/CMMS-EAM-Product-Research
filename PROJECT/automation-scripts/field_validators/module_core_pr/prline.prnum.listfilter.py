################################################################################
# Script: prline.prnum.listfilter.py
# Purpose: Filter PR lookup to exclude CLOSED/CANCELLED status in default org
# Original Java: TMG_FldPRLinePRNum.java (54 lines)
# Module: 21 - PR (Purchase Requisition)
# Business Area: Purchase Requisition Details Report Lookup
# TR/PPM: TR_16469
#
# PWC Analysis:
# - Complexity: Medium
# - Convert to AutoScript: Partially
# - No External Libraries used
# - Quality: Good
# - Usage: MAXATTRIBUTE.PRLINE.PRNUM
#
# Business Logic:
# This script customizes the PR lookup on the PRDETAILS report request page.
# When orgid is not set on the PRLINE record, it retrieves PRs from the user's
# default organization (based on insert site) that are not in CLOSED or 
# CANCELLED status. The list is further filtered to show only PRs with at 
# least one PR line that has no PO or RFQ number assigned.
#
# Key Methods:
# - retrieveList(): Retrieves filtered PR list based on orgid and status
#
# Expected Outcome:
# - When orgid is set: Returns default list from parent class
# - When orgid is null:
#   * Gets user's default organization from insert site
#   * Filters PRs to exclude CLOSED and CANCELLED status
#   * Shows only PRs with open PR lines (no PO/RFQ assigned)
#   * Returns MboSet for filtered PRs in user's default org
#
# Conversion Notes:
# - Java used SiteServiceRemote.getOrgForSite() for default org lookup
# - Python uses same pattern with MXServer.getMXServer().lookup("SITE")
# - Java used AppServiceRemote.getCriteria("OPENPR") for base criteria
# - Python uses same service lookup pattern
# - Temporary MboSet named "$prlookup" for filtered results
################################################################################

from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.automation.prline.prnum.listfilter")


def retrieveList(mboValue, mbo):
    # Filter PR lookup to show open PRs in user's default organization
    # when orgid is not set on the PRLINE record.
    #
    # Args:
    #   mboValue: The MboValue object for the PRNUM field
    #   mbo: The current PRLINE MBO
    #
    # Returns:
    #   MboSetRemote: Filtered list of PR records
    
    prSet = None
    
    try:
        # Get orgid from current PRLINE record
        orgid = mbo.getString("orgid")
        
        if orgid and orgid.strip():
            # orgid is set, return default list from parent class
            logger.debug("orgid is set (" + orgid + "), returning default list")
            return mboValue.getList()
        else:
            # orgid is null, get user's default organization and filter PRs
            logger.debug("orgid is null, filtering by user's default organization")
            
            # Get user's insert site
            userInfo = mbo.getUserInfo()
            insertSite = userInfo.getInsertSite()
            logger.debug("User's insert site: " + str(insertSite))
            
            # Get organization for the insert site
            siteService = MXServer.getMXServer().lookup("SITE")
            orgid = siteService.getOrgForSite(insertSite, userInfo)
            logger.debug("Default organization: " + str(orgid))
            
            # Get base criteria for open PRs
            prService = MXServer.getMXServer().lookup("PR")
            baseCriteria = prService.getCriteria("OPENPR")
            
            # Add criteria to show only PRs with open PR lines (no PO/RFQ)
            prLinesCriteria = baseCriteria + " and prnum in (select prnum from prline where ponum is null and rfqnum is null)"
            
            # Create temporary MboSet with base criteria
            prSet = mbo.getMboSet("$prlookup", "PR", prLinesCriteria)
            
            # Filter to exclude CLOSED and CANCELLED status and restrict to user's org
            statusFilter = "status not in ('CLOSE','CAN') and orgid='" + orgid + "'"
            logger.debug("Applying status filter: " + statusFilter)
            prSet.setWhere(statusFilter)
            
            return prSet
            
    except Exception as e:
        logger.error("Error filtering PR list: " + str(e))
        if prSet is not None:
            try:
                prSet.close()
            except:
                pass
        raise


################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "prline.prnum.listfilter",
    "description": "Filter PR lookup to exclude CLOSED/CANCELLED status in default org",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPRLINEPRNUM_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PRLINE",
            "attributeName": "PRNUM",
            "description": "Show open PRs in user's default org when orgid not set",
            "retrieveList": True
        }
    ]
}
