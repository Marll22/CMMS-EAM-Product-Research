################################################################################
# Script: companies.tmg_compnucqasc_status.action.py
# Extension: CO-D05a
# Author: Shyla Vellal
# Date: 2008-10-02
#
# Description:
# Field validation script for TMG_COMPNUCQA.TMG_STATUS that creates QATERM records
# in the TERM table when Nuclear QA program status changes to ACCEPTABLE or
# CONDITIONAL. Critical for nuclear compliance and quality assurance tracking.
#
# Business Logic:
# - When TMG_STATUS changes to "ACCEPTABLE" or "CONDITIONAL":
#   * Creates QATERM record with ID: "QATERM" + tmg_nucqaid
#   * Term type: SUPPLIERQA, TECHNICAL
#   * Sets revision to 0
#   * Generates description from company name + " APPLICABLE QUALITY ASSURANCE PROGRAM"
#   * Calls setTermLD() to populate long description
#
# - Only creates term if it doesn't already exist (prevents duplicates - TR 17572)
# - Handles status changes: ACCEPTABLE → INACTIVE → ACCEPTABLE (recreates term)
#
# TR/PPM References:
# - CO-D05a: Nuclear QA program status management
# - TR 015189: Term creation fix
# - TR 17572: Prevent duplicate QATERM creation
# - TR 1.3: Update revision to zero on creation
#
# Dependencies:
# - ALNDomain (parent class, domain: TMG_NUCQASTATUS)
# - TERM table (QA term records)
# - TMG_COMPNUCQA (Nuclear QA programs)
# - COMPANIES (company info for description)
# - TMG_PlusSC_CompNucQA.setTermLD() (long description utility)
#
# Launch Point: SCCOMPNUCQASTATUS_ACTION
# Object: TMG_COMPNUCQA
# Event: ACTION
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runAction - Execute when TMG_STATUS field changes
################################################################################
def runAction():
    """
    Handles Nuclear QA status change logic. Creates QATERM record when status
    changes to ACCEPTABLE or CONDITIONAL, ensuring nuclear compliance tracking.
    """
    compnucqa_mbo = mbo_value.getMbo()
    
    # Get previous and current status
    previous_status = mbo_value.getPreviousValue()
    if previous_status:
        previous_status = str(previous_status)
    
    tmg_status = compnucqa_mbo.getString("tmg_status")
    
    # Get the company owner
    company_mbo = compnucqa_mbo.getOwner()
    
    # Build term ID from nuclear QA ID
    term_id = "QATERM" + compnucqa_mbo.getString("tmg_nucqaid")
    org_id = compnucqa_mbo.getString("orgid")
    
    # Check if term already exists (TR 17572 - prevent duplicates)
    from psdi.server import MXServer
    user_info = compnucqa_mbo.getUserInfo()
    term_set = MXServer.getMXServer().getMboSet("TERM", user_info)
    term_set.setOwner(compnucqa_mbo)
    
    where = "termid = '" + term_id + "' and orgid = '" + org_id + "'"
    term_set.setWhere(where)
    term_set.reset()
    
    # Only create if term doesn't exist
    if term_set.isEmpty():
        # Create term only if status is ACCEPTABLE or CONDITIONAL
        if tmg_status and (tmg_status.upper() == "ACCEPTABLE" or tmg_status.upper() == "CONDITIONAL"):
            create_qa_term(compnucqa_mbo, company_mbo, term_set, term_id, org_id)


################################################################################
# Helper Functions
################################################################################
def create_qa_term(compnucqa_mbo, company_mbo, term_set, term_id, org_id):
    """
    Creates a QATERM record in the TERM table for nuclear quality assurance tracking.
    
    Args:
        compnucqa_mbo: The TMG_COMPNUCQA MboRemote object
        company_mbo: The COMPANIES MboRemote object (owner)
        term_set: The TERM MboSetRemote
        term_id: The generated term ID (QATERM + nucqaid)
        org_id: The organization ID
    """
    # Add new term record
    term_mbo = term_set.add()
    
    # Set term ID
    term_mbo.setValue("termid", term_id, MboConstants.NOACCESSCHECK)
    
    # Set term type and plus type
    term_mbo.setValue("TYPE", "SUPPLIERQA", MboConstants.NOACCESSCHECK)
    term_mbo.setValue("PLUSTYPE", "TECHNICAL", MboConstants.NOACCESSCHECK)
    
    # Set revision to zero (TR 1.3)
    term_mbo.setValue("PLUSREV", 0, MboConstants.NOACCESSCHECK)
    
    # Set organization
    term_mbo.setValue("ORGID", company_mbo.getString("orgid"), MboConstants.NOACCESSCHECK)
    
    # Build description from company name
    description = company_mbo.getString("name") + " APPLICABLE QUALITY ASSURANCE PROGRAM"
    term_mbo.setValue("DESCRIPTION", description, MboConstants.NOACCESSCHECK)
    
    # Set term long description using utility method
    set_term_long_description(compnucqa_mbo, term_mbo, company_mbo.getString("name"))


def set_term_long_description(compnucqa_mbo, term_mbo, company_name):
    """
    Sets the long description for the QATERM using the TMG_PlusSC_CompNucQA utility.
    
    Args:
        compnucqa_mbo: The TMG_COMPNUCQA MboRemote object (cast to TMG_PlusSC_CompNucQA)
        term_mbo: The TERM MboRemote object (PlusTermRemote)
        company_name: The company name for description
    """
    from tmg.plus.app.company import TMG_PlusSC_CompNucQA
    
    # Cast to the proper type and call the utility method
    # Note: In Python, we trust the MBO is the correct type
    # The setTermLD method populates the long description field
    tmg_compnucqa = compnucqa_mbo
    tmg_compnucqa.setTermLD(compnucqa_mbo, term_mbo, company_name)


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.COMPNUCQA.STATUS.ACTION",
    "description": "Nuclear QA status management - creates QATERM for ACCEPTABLE/CONDITIONAL status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-10-02",
    "references": ["CO-D05a", "TR 015189", "TR 17572"],
    "compliance": "Nuclear Quality Assurance - Critical",
    "launchpoints": [
        {
            "name": "SCCOMPNUCQASTATUS_ACTION",
            "object": "TMG_COMPNUCQA",
            "attribute": "TMG_STATUS",
            "event": "ACTION",
            "description": "Create QATERM when Nuclear QA status is ACCEPTABLE or CONDITIONAL"
        }
    ]
}
