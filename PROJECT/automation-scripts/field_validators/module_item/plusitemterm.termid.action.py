################################################################################
# Script: plusitemterm.termid.action.py
# Extension: CO-D05b
# Author: Shyla Vellal
# Date: 2008-10-17
#
# Description:
# Field validation script for PLUSITEMTERM.TERMID that automatically creates
# PLUSCOMPITEM records when a SUPPLIERQA/TECHNICAL term is added to an item.
# Links items to companies based on Nuclear QA programs.
#
# Business Logic:
# - When PLUSITEMTERM is added with term type SUPPLIERQA and plustype TECHNICAL:
#   * Extracts Nuclear QA ID from term ID (substring after "QATERM")
#   * Looks up company from TMG_COMPNUCQA using the QA ID
#   * Creates PLUSCOMPITEM record linking item to company
#   * Sets itemnum, itemsetid, company, orgid
#
# - Prevents duplicate PLUSCOMPITEM creation (TR21191)
#
# TR/PPM References:
# - CO-D05b: QA term to company item linking
# - TR21191: Duplicate prevention fix
#
# Dependencies:
# - PlusFldTermID (parent class)
# - TERM table (QA terms)
# - TMG_COMPNUCQA (Nuclear QA programs)
# - COMPANIES (company lookup)
# - PLUSCOMPITEM (company item relationships)
#
# Launch Point: SCPLUSITEMTERM_ACTION
# Object: PLUSITEMTERM
# Event: ACTION
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runAction - Execute when TERMID field changes
################################################################################
def runAction():
    """
    Handles term selection. Creates PLUSCOMPITEM record when a SUPPLIERQA/TECHNICAL
    term is added, linking the item to the appropriate company.
    """
    plusitemterm_mbo = mbo_value.getMbo()
    term_id = plusitemterm_mbo.getString("termid")
    
    # Get term details
    from psdi.server import MXServer
    user_info = plusitemterm_mbo.getUserInfo()
    term_set = MXServer.getMXServer().getMboSet("TERM", user_info)
    
    term_where = "termid = '" + term_id + "'"
    term_set.setWhere(term_where)
    term_set.reset()
    
    if term_set.isEmpty():
        return
    
    term = term_set.getMbo(0)
    
    # Check if term is SUPPLIERQA and TECHNICAL type
    if (term.getString("type").upper() == "SUPPLIERQA" and 
        term.getString("plustype").upper() == "TECHNICAL"):
        
        # Extract Nuclear QA ID from term ID (after "QATERM")
        tmg_nuc_qa_id = term_id[6:]  # Skip "QATERM" prefix
        
        # Get company from Nuclear QA program
        create_pluscompitem_from_qa(plusitemterm_mbo, tmg_nuc_qa_id, user_info)


################################################################################
# Helper Functions
################################################################################
def create_pluscompitem_from_qa(plusitemterm_mbo, tmg_nuc_qa_id, user_info):
    """
    Creates PLUSCOMPITEM record from Nuclear QA company lookup.
    
    Args:
        plusitemterm_mbo: The PLUSITEMTERM MboRemote object
        tmg_nuc_qa_id: The Nuclear QA ID extracted from term
        user_info: User information for queries
    """
    from psdi.server import MXServer
    from psdi.mbo import SqlFormat
    
    # Look up Nuclear QA program
    tmg_compnucqa_set = MXServer.getMXServer().getMboSet("TMG_COMPNUCQA", user_info)
    where = "tmg_nucqaid = '" + tmg_nuc_qa_id + "'"
    tmg_compnucqa_set.setWhere(where)
    tmg_compnucqa_set.reset()
    
    if tmg_compnucqa_set.isEmpty():
        return
    
    tmg_compnucqa = tmg_compnucqa_set.getMbo(0)
    
    # Get company
    sqf = SqlFormat(plusitemterm_mbo, "company = :1 and orgid=:2")
    sqf.setObject(1, "COMPANIES", "company", tmg_compnucqa.getString("tmg_company"))
    sqf.setObject(2, "COMPANIES", "orgid", tmg_compnucqa.getString("orgid"))
    company_set = plusitemterm_mbo.getMboSet("$company", "COMPANIES", sqf.format())
    
    if company_set.isEmpty():
        if company_set:
            company_set.close()
        if tmg_compnucqa_set:
            tmg_compnucqa_set.close()
        return
    
    company = company_set.getMbo(0)
    
    # Get item details from owner
    item_owner = plusitemterm_mbo.getOwner()
    itemnum = item_owner.getString("itemnum")
    company_name = company.getString("company")
    orgid = company.getString("orgid")
    
    # Check if PLUSCOMPITEM already exists (TR21191)
    pluscompitem_set = company.getMboSet("PLUSCOMPITEM")
    pluscompitem_set.setWhere("orgid='" + orgid + "' and itemnum='" + itemnum + 
                              "' and company='" + company_name + "'")
    pluscompitem_set.reset()
    
    if pluscompitem_set.isEmpty():
        # Create new PLUSCOMPITEM
        pluscompitem = pluscompitem_set.add()
        pluscompitem.setValue("itemnum", itemnum, MboConstants.NOACCESSCHECK)
        pluscompitem.setValue("itemsetid", item_owner.getString("itemsetid"), MboConstants.NOACCESSCHECK)
        pluscompitem.setValue("company", company_name, MboConstants.NOACCESSCHECK)
        pluscompitem.setValue("orgid", orgid, MboConstants.NOACCESSCHECK)
    
    # Cleanup
    if company_set:
        company_set.close()
    if tmg_compnucqa_set:
        tmg_compnucqa_set.close()


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.PLUSITEMTERM.TERMID.ACTION",
    "description": "Create PLUSCOMPITEM when SUPPLIERQA/TECHNICAL term added to item",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-10-17",
    "references": ["CO-D05b", "TR21191"],
    "launchpoints": [
        {
            "name": "SCPLUSITEMTERM_ACTION",
            "object": "PLUSITEMTERM",
            "attribute": "TERMID",
            "event": "ACTION",
            "description": "Link item to company via PLUSCOMPITEM when QA term added"
        }
    ]
}
