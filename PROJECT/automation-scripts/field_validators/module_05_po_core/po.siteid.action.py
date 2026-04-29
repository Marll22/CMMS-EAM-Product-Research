################################################################################
# Script: po.siteid.action.py
# Extension: P2P-PO-D29, TR 19850
# Author: Shyla Vellal
# Date: 2008-05-24
#
# Description:
# Field validation script for PO.SITEID that provides custom site filtering and
# automatic organization population. Filters site lookup based on org/contract
# authorization and sets organization from selected site.
#
# Business Logic:
# - If ORGID is populated: Filters site list to show only sites for that org
# - If CONTRACTREFNUM is populated: Filters to authorized sites from CONTRACTAUTH
# - On site selection: Auto-populates ORGID from selected site
# - For new POs: Refactors PONUM based on site (ORG1 prefix change - TR 19850)
#
# TR/PPM References:
# - TR 19850: PONUM prefix change for ORG1 P2P-SNCPO-01
# - Extension: P2P-PO-D29 (Allow updates to org/site)
#
# Dependencies:
# - FldSiteID (parent class logic)
# - SITE table (organization lookup)
# - CONTRACTAUTH table (site authorization)
# - TMG_ModifyPONUMPrefix (PONUM refactoring utility)
# - SiteServiceRemote (org-for-site lookup)
#
# Launch Point: SCPOSID_ACTION, SCPOSID_LISTFILTER
# Object: PO
# Event: ACTION, LISTFILTER
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runAction - Execute when SITEID field changes
################################################################################
def runAction():
    """
    Handles site selection logic. Updates organization from selected site
    and refactors PONUM for new PO records based on site prefix.
    """
    po_mbo = mbo_value.getMbo()
    
    # Only process if siteid was modified
    if not mbo_value.isModified():
        return
    
    site_id = po_mbo.getString("siteid")
    
    # Get organization from SiteService
    from psdi.server import MXServer
    site_service = MXServer.getMXServer().lookup("SITE")
    org_id = site_service.getOrgForSite(site_id, po_mbo.getUserInfo())
    
    # Set organization (flags: 11L = NOACCESSCHECK | NOVALIDATION_AND_NOACTION)
    po_mbo.setValue("orgid", org_id, 11)
    
    # For new POs, refactor PONUM based on site prefix (TR 19850)
    if po_mbo.isNew():
        refactor_ponum(po_mbo)


################################################################################
# retrieveList - Filter site lookup list
################################################################################
def retrieveList():
    """
    Filters the site lookup list based on:
    1. Organization (if orgid is populated) - shows only sites for that org
    2. Contract authorization (if contractrefnum is populated) - shows authorized sites
    3. Default behavior (no filters) - returns all sites
    
    Returns:
        MboSetRemote: Filtered site list
    """
    from psdi.mbo import SqlFormat
    
    po_mbo = mbo_value.getMbo()
    org_id = po_mbo.getString("orgid")
    contract_ref_num = po_mbo.getString("contractrefnum")
    
    # Filter by organization if provided
    if org_id and org_id.strip():
        sqf = SqlFormat(po_mbo, "orgid = :1")
        sqf.setObject(1, "SITE", "orgid", org_id)
        site_set = po_mbo.getMboSet("$site", "SITE", sqf.format())
        return site_set
    
    # Filter by contract authorization if contract reference provided
    if contract_ref_num and contract_ref_num.strip():
        # Build where clause to get authorized sites from CONTRACTAUTH
        temp_string = "siteid in (select authsiteid from contractauth where contractnum in (" + contract_ref_num + "))"
        sqf = SqlFormat(po_mbo.getUserInfo(), temp_string)
        site_set = po_mbo.getMboSet("site", "SITE", sqf.format())
        return site_set
    
    # No filters - return default behavior
    # Note: In Python scripts, parent class behavior is not directly accessible
    # Return unfiltered site list
    site_set = po_mbo.getMboSet("SITE", "SITE", "")
    return site_set


################################################################################
# Helper Functions
################################################################################
def refactor_ponum(po_mbo):
    """
    Refactors PONUM prefix based on site (ORG1 prefix change - TR 19850).
    Uses TMG_ModifyPONUMPrefix utility class.
    
    Args:
        po_mbo: The PO MboRemote object
    """
    from tmg.app.common import TMG_ModifyPONUMPrefix
    
    ponum = po_mbo.getString("ponum")
    refactored_ponum = TMG_ModifyPONUMPrefix.refactorPONUM(po_mbo, ponum)
    
    if refactored_ponum:
        # Set with NOACCESSCHECK | NOVALIDATION_AND_NOACTION
        po_mbo.setValue("ponum", refactored_ponum, 
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.PO.SITEID.ACTION",
    "description": "PO site validation with org/contract filtering and auto-population",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-05-24",
    "references": ["TR 19850", "P2P-PO-D29", "P2P-SNCPO-01"],
    "launchpoints": [
        {
            "name": "SCPOSID_ACTION",
            "object": "PO",
            "attribute": "SITEID",
            "event": "ACTION",
            "description": "Auto-populate organization from site and refactor PONUM"
        },
        {
            "name": "SCPOSID_LISTFILTER",
            "object": "PO",
            "attribute": "SITEID",
            "event": "LISTFILTER",
            "description": "Filter site list by org/contract authorization"
        }
    ]
}
