################################################################################
# Script:
# Object Launch Point - DELETE
#
# Launch Point: PLUSITEMTERM.OBJ.DELETE
# Object: TMG_PLUSITEMTERM
#
# Author: Converted from Java MBO TMG_PlusItemTerm
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusItemTerm.java delete() method
#                                         CO-D05b: SUPPLIERQA/TECHNICAL term deletion
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: High
# - Status: Converted to Python automation script
# - Business Area: Item/Supplier Management
#
################################################################################
#
# DESCRIPTION:
#   When a PLUSITEMTERM record associated with a term of type 'SUPPLIERQA'
#   and plustype 'TECHNICAL' is deleted, the corresponding PLUSCOMPITEM record
#   is automatically deleted where plusitemterm.itemnum = pluscompitem.itemnum.
#
# BUSINESS REQUIREMENTS (CO-D05b):
#   - Identify SUPPLIERQA/TECHNICAL terms by termid
#   - Lookup company from TMG_COMPNUCQA using termid substring
#   - Delete matching PLUSCOMPITEM record for the company/itemnum
#   - Maintain referential integrity across supplier QA relationships
#
# CONVERTED FROM: tmg.plus.app.item.TMG_PlusItemTerm.coDO5aDelete()
#   Original: Java MBO delete() method with cascade logic
#   TR: CO-D05b
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSITEMTERM")
className = "plusitemterm.obj.delete"


def delete_pluscompitem_for_supplierqa():
    # Deletes PLUSCOMPITEM record when SUPPLIERQA/TECHNICAL term is deleted.
    #
    # Process:
    # 1. Get termid from current PLUSITEMTERM record
    # 2. Check if term is type=SUPPLIERQA and plustype=TECHNICAL
    # 3. Extract tmg_nucqaid from termid (substring after position 6)
    # 4. Lookup company from TMG_COMPNUCQA
    # 5. Delete matching PLUSCOMPITEM for that company and itemnum
    logger.debug(className + ": Checking if PLUSCOMPITEM deletion required")
    
    term_id = mbo.getString("termid")
    if term_id is None or term_id.strip() == "":
        logger.debug(className + ": No termid found, skipping PLUSCOMPITEM deletion")
        return
    
    # Get term record to check type and plustype
    user_info = mbo.getUserInfo()
    term_set = MXServer.getMXServer().getMboSet("TERM", user_info)
    term_where = "termid = '" + term_id + "'"
    term_set.setWhere(term_where)
    term_set.reset()
    
    if term_set.isEmpty():
        logger.debug(className + ": Term not found for termid: " + term_id)
        term_set.close()
        return
    
    term = term_set.getMbo(0)
    term_type = term.getString("type")
    plus_type = term.getString("plustype")
    
    # Check if this is a SUPPLIERQA/TECHNICAL term
    if not (term_type is not None and term_type.upper() == "SUPPLIERQA" and 
            plus_type is not None and plus_type.upper() == "TECHNICAL"):
        logger.debug(className + ": Term is not SUPPLIERQA/TECHNICAL, skipping deletion")
        term_set.close()
        return
    
    logger.debug(className + ": Term is SUPPLIERQA/TECHNICAL, proceeding with PLUSCOMPITEM deletion")
    
    # Extract tmg_nucqaid from termid (substring starting at position 6)
    tmg_nuc_qa_id = term_id[6:] if len(term_id) > 6 else ""
    
    if tmg_nuc_qa_id == "":
        logger.warn(className + ": Unable to extract tmg_nucqaid from termid: " + term_id)
        term_set.close()
        return
    
    # Lookup company from TMG_COMPNUCQA
    tmg_comp_nuc_qa_set = MXServer.getMXServer().getMboSet("TMG_COMPNUCQA", user_info)
    qa_where = "tmg_nucqaid = '" + tmg_nuc_qa_id + "'"
    tmg_comp_nuc_qa_set.setWhere(qa_where)
    tmg_comp_nuc_qa_set.reset()
    
    if tmg_comp_nuc_qa_set.isEmpty():
        logger.debug(className + ": No TMG_COMPNUCQA found for tmg_nucqaid: " + tmg_nuc_qa_id)
        tmg_comp_nuc_qa_set.close()
        term_set.close()
        return
    
    tmg_comp_nuc_qa = tmg_comp_nuc_qa_set.getMbo(0)
    company = tmg_comp_nuc_qa.getString("tmg_company")
    org_id = tmg_comp_nuc_qa.getString("orgid")
    
    logger.debug(className + ": Found company: " + str(company) + ", orgid: " + str(org_id))
    
    # Get company record
    sqf = SqlFormat(mbo, "company = :1 and orgid = :2")
    sqf.setObject(1, "COMPANIES", "company", company)
    sqf.setObject(2, "COMPANIES", "orgid", org_id)
    company_set = mbo.getMboSet("$company", "COMPANIES", sqf.format())
    
    if company_set.isEmpty():
        logger.debug(className + ": Company record not found")
        company_set.close()
        tmg_comp_nuc_qa_set.close()
        term_set.close()
        return
    
    company_mbo = company_set.getMbo(0)
    
    # Get PLUSCOMPITEM set for this company and itemnum
    item_num = mbo.getString("itemnum")
    plus_comp_item_set = company_mbo.getMboSet("PLUSCOMPITEM")
    plus_comp_item_where = "itemnum = '" + item_num + "'"
    plus_comp_item_set.setWhere(plus_comp_item_where)
    plus_comp_item_set.reset()
    
    if not plus_comp_item_set.isEmpty():
        logger.debug(className + ": Deleting PLUSCOMPITEM for company: " + str(company) + 
                     ", itemnum: " + item_num)
        plus_comp_item_set.getMbo(0).delete(MboConstants.NOACCESSCHECK)
    else:
        logger.debug(className + ": No PLUSCOMPITEM found for deletion")
    
    # Close all MboSets
    company_set.close()
    tmg_comp_nuc_qa_set.close()
    term_set.close()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing PLUSITEMTERM deletion")
    
    # Check if PLUSCOMPITEM deletion is required for SUPPLIERQA/TECHNICAL terms
    delete_pluscompitem_for_supplierqa()
    
    logger.debug(className + ": PLUSITEMTERM deletion processing completed")

except Exception as e:
    logger.error(className + ": Error during PLUSITEMTERM deletion", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSITEMTERM.OBJ.DELETE",
    "description": "TMG_PLUSITEMTERM delete - Cascade delete PLUSCOMPITEM for SUPPLIERQA/TECHNICAL terms (CO-D05b)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSITEMTERM_OBJ_DELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Delete related PLUSCOMPITEM when SUPPLIERQA/TECHNICAL term deleted",
            "objectName": "TMG_PLUSITEMTERM",
            "save": True,
            "add": False,
            "update": False,
            "delete": True,
            "beforeSave": False
        }
    ]
}
