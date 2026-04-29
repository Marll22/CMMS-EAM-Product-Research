# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusFldPurContractRefNum - Virtual Purchase Contract Reference Field
# Launch Point: ATTRIBUTE on TMG_RELPOFROMRFQ.TMG_CONTRACTNUM (ACTION, LISTFILTER events)
# ==========================================================================================
#
# DESCRIPTION:
#   Virtual field validator for selecting purchase contracts when creating release POs from RFQs.
#   Filters contracts to show only valid PURCHASE/BLANKET contracts that require POs, match the
#   RFQ vendor, are authorized for the site, and are within active date range.
#
# BUSINESS REQUIREMENTS:
#   - Filter contracts by type (PURCHASE, BLANKET)
#   - Show only APPROVED status contracts
#   - Validate date range (between startdate-enddate or startdate-null)
#   - Match RFQ vendor
#   - Verify POREQUIRED flag and CREATEREL capability
#   - Check site authorization via CONTRACTAUTH
#   - Auto-populate contract revision number on selection
#
# CONVERTED FROM: tmg.plus.app.rfq.virtual.TMG_PlusFldPurContractRefNum
#   Original: 99 LOC (Medium complexity)
#   TR/PPM: Fix 8483, CC4811787-3 (Multi-org contract support)
#
# ==========================================================================================

from psdi.mbo import MboConstants

def action(mbo, launchPointName):
    """
    ACTION event - Triggered when contract is selected.
    Populates contract revision number field based on selected contract.
    """
    
    contractnum_value = mbo.getString("tmg_contractnum")
    
    if contractnum_value and contractnum_value != "":
        # Get the selected contract to retrieve its revision number
        from psdi.server import MXServer
        contract_set = MXServer.getMXServer().getMboSet("CONTRACT", mbo.getUserInfo())
        contract_set.setWhere("contractnum = '" + contractnum_value + "'")
        
        if not contract_set.isEmpty():
            contract_mbo = contract_set.getMbo(0)
            revision_num = contract_mbo.getInt("revisionnum")
            
            # Set the contract revision number on the dialog
            mbo.setValue("tmg_contractrev", revision_num, 
                        MboConstants.NOVALIDATION_AND_NOACTION | MboConstants.NOACCESSCHECK)
        
        contract_set.close()


def listfilter(mbo, launchPointName):
    """
    LISTFILTER event - Filters contract lookup based on multiple business rules.
    
    Filter Criteria:
    - Contract type: PURCHASE or BLANKET
    - Status: APPROVED only
    - Date range: Current date between startdate and enddate (or enddate is null)
    - POREQUIRED flag must be 'YES'
    - Contract must have CREATEREL capability (PURCHVIEW)
    - Vendor must match RFQ vendor
    - Site must be authorized (CONTRACTAUTH.AUTHSITEID)
    """
    
    owner = mbo.getOwner()
    if owner is None:
        return None
    
    rfq_vendor = owner.getString("vendor")
    siteid = owner.getString("siteid").upper()
    orgid = owner.getString("orgid").upper()
    
    # Get current date function for SQL
    from psdi.server import MXServer
    from psdi.mbo import SqlFormat
    current_date = SqlFormat.getDateFunction(MXServer.getMXServer().getDate())
    
    # Get APPROVED status translation
    contract_set = MXServer.getMXServer().getMboSet("CONTRACT", owner.getUserInfo())
    if not contract_set.isEmpty():
        contract_mbo = contract_set.getMbo(0)
        from psdi.util import Translator
        translator = Translator(owner.getUserInfo())
        status_list = translator.toExternalList("CONTRACTSTATUS", "APPR", contract_mbo)
    else:
        status_list = "'APPR'"
    contract_set.close()
    
    # Build comprehensive where clause (CC4811787-3: removed org restriction for multi-org support)
    where_clause = (
        "contracttype in ('PURCHASE','BLANKET') and " +
        "status in (" + status_list + ") and " +
        "(" + current_date + " between startdate and enddate or " +
        "(" + current_date + " >= startdate and enddate is null)) and " +
        "porequired = :yes and " +
        "vendor = '" + rfq_vendor + "' and " +
        "contractnum in (select contractnum from purchview where createrel = :yes) and " +
        "contractnum in (select contractnum from contractauth where authsiteid = '" + siteid + "')"
    )
    
    sqf = SqlFormat(owner.getUserInfo(), where_clause)
    return sqf.format()


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.PLUSFLDPURCONTRACTREFNUM",
    "description": "Virtual Purchase Contract Reference Field - Filters valid contracts for release PO",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "TMG_RELPOFROMRFQ",
            "attribute": "TMG_CONTRACTNUM",
            "events": ["ACTION", "LISTFILTER"]
        }
    ],
    "references": {
        "extension": "RFQ to Release PO Contract Selection",
        "javaClass": "tmg.plus.app.rfq.virtual.TMG_PlusFldPurContractRefNum",
        "priority": "Low",
        "complexity": "Simple",
        "trs": ["Fix 8483", "CC4811787-3"]
    }
}
