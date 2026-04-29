################
# Script: PO Utility Functions
# Shared utilities for Purchase Order field validators
#
# Author: SDK Conversion Tool
#
# Naming Convention: po_utils.py
#
# Conversion: Converted from TMG_ModifyPONUMPrefix.java
# Original: TMGMaximo\businessobjects\tmg\app\common\TMG_ModifyPONUMPrefix.java
#
# Purpose: Provides utility functions for PO numbering with site-specific prefixes
#
# Business Logic:
# - For ORG1 organization sites with TMG_POPREFIX, prefixes PONUM with site prefix
# - Handles PONUM refactoring when site changes between different operating orgs
# - Strips existing orgid prefix and applies correct prefix based on site
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial creation - PO utility functions
# 2010-09-27  SS                          TR 19850 - Original Java implementation
################

from psdi.mbo import SqlFormat
from psdi.util import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.po_utils")

def refactor_ponum(po_mbo, ponum):
    """
    Refactor PO number with site-specific prefix if needed.
    
    For ORG1 sites with TMG_POPREFIX defined, replaces orgid prefix with site prefix.
    
    Args:
        po_mbo: PO MboRemote object
        ponum: Current PO number
        
    Returns:
        Refactored PONUM string or None if no change needed
    """
    try:
        if ponum is None or len(ponum) < 3:
            return None
            
        orgid = po_mbo.getString("orgid")
        siteid = po_mbo.getString("siteid")
        
        # Extract orgid prefix from PONUM (first 3 characters)
        orgid_from_ponum = ponum[0:3]
        ponum_without_orgid = ponum[3:]
        
        # Only refactor if orgid is ORG1 or prefix doesn't match current orgid
        if orgid.upper() == "ORG1" or orgid_from_ponum.upper() != orgid.upper():
            # Query SITE table to get TMG_POPREFIX
            sql_string = "siteid = '" + siteid + "' and orgid = '" + orgid + "'"
            site_set = po_mbo.getMboSet("$SITEORG", "SITE", sql_string)
            
            if site_set.count() > 0:
                site_mbo = site_set.getMbo(0)
                po_prefix = site_mbo.getString("TMG_POPREFIX")
                
                if po_prefix is not None and po_prefix != "":
                    # Use site prefix
                    return po_prefix + ponum_without_orgid
                else:
                    # Use orgid as prefix
                    return orgid + ponum_without_orgid
        
        return None
        
    except Exception as e:
        logger.error("Error in refactor_ponum: " + str(e))
        raise


def set_refactored_ponum(po_mbo, ponum, field_access):
    """
    Set refactored PONUM on PO if refactoring is needed.
    
    Args:
        po_mbo: PO MboRemote object
        ponum: Current PO number
        field_access: Access flags for setValue operation
    """
    try:
        refactored_ponum = refactor_ponum(po_mbo, ponum)
        
        if refactored_ponum is not None:
            po_mbo.setValue("ponum", refactored_ponum, field_access)
            
    except Exception as e:
        logger.error("Error in set_refactored_ponum: " + str(e))
        raise


def update_accrue_on_receipt(poline_mbo):
    """
    Update TMG_ACCRUEONREC flag and GLCREDITACCT for IBE7 accrual logic.
    
    Sets accrual on receipt based on:
    - Organization accrual flag (TMG_ACCRUEONREC on ORGANIZATION)
    - Store location presence
    - Item capitalization flag (TMG_CAPITALIZED on ITEMORGINFO)
    - FERCSUB GL account validation against TMG_STKINVFERCSUBS domain
    
    Updates:
    - TMG_ACCRUEONREC: Set true if stocked, non-capitalized, FERCSUB valid
    - GLCREDITACCT: TMG_STKINVRBNIACCT if accruing, RBNIACC if not
    
    Args:
        poline_mbo: POLINE MboRemote object
    """
    from psdi.mbo import MboConstants, GLFormat
    
    try:
        # Exit if no itemnum (service lines, etc.)
        itemnum = poline_mbo.getString("ITEMNUM")
        if itemnum is None or itemnum == "":
            return
            
        orgid = poline_mbo.getString("ORGID")
        
        # Get organization accrual flag
        org_set = poline_mbo.getMboSet("$ORG" + orgid, "ORGANIZATION", "orgid ='" + orgid + "'")
        org_mbo = org_set.getMbo(0)
        org_accrue_on_rec = org_mbo.getBoolean("TMG_ACCRUEONREC")
        org_set.close()
        
        # Get item organization info
        itemorg_set = poline_mbo.getMboSet("$ITEMORGINFO", "ITEMORGINFO", 
            "orgid ='" + orgid + "' and itemnum='" + itemnum + "'")
        itemorg_mbo = itemorg_set.getMbo(0)
        itemorg_set.close()
        
        # Get parent PO
        po_mbo = poline_mbo.getOwner()
        if po_mbo is None:
            # From Issues/Transfers, getOwner() may return None
            po_set = poline_mbo.getMboSet("PO")
            po_mbo = po_set.getMbo(0)
            po_set.close()
        
        # Get vendor company info
        vendor = po_mbo.getString("VENDOR")
        company_set = poline_mbo.getMboSet("$COMPANIES", "COMPANIES", 
            "COMPANY='" + vendor + "' and orgid='" + orgid + "'")
        company_mbo = company_set.getMbo(0)
        company_set.close()
        
        # Exit if no vendor (PO created from PR without vendor yet)
        if company_mbo is None:
            return
            
        # Check if FERCSUB is in stock inventory domain
        ferc_sub_is_stk = _is_ferc_sub_stk(poline_mbo)
        
        # Get company account definition
        company_type = company_mbo.getString("TYPE")
        compaccdef_set = poline_mbo.getMboSet("$COMPANYACCDEF", "COMPANYACCDEF", 
            "orgid='" + orgid + "' and type='" + company_type + "'")
        compaccdef_mbo = compaccdef_set.getMbo(0)
        compaccdef_set.close()
        
        tmg_stkinv_rbniacct = compaccdef_mbo.getString("TMG_STKINVRBNIACCT")
        rbni_acc = compaccdef_mbo.getString("RBNIACC")
        
        # Apply accrual logic
        if org_accrue_on_rec:
            # Unset accrual if no storeroom, capitalized, or non-stock FERCSUB
            if (poline_mbo.isNull("STORELOC") or 
                itemorg_mbo.getBoolean("TMG_CAPITALIZED") or 
                not ferc_sub_is_stk) and poline_mbo.getBoolean("TMG_ACCRUEONREC"):
                
                poline_mbo.setValue("TMG_ACCRUEONREC", False, MboConstants.NOACCESSCHECK)
                poline_mbo.setValue("GLCREDITACCT", rbni_acc, MboConstants.NOACCESSCHECK)
                
            # Set accrual if storeroom populated, not capitalized, stock FERCSUB
            elif (not poline_mbo.isNull("STORELOC") and 
                  not itemorg_mbo.getBoolean("TMG_CAPITALIZED") and 
                  ferc_sub_is_stk):
                
                poline_mbo.setValue("TMG_ACCRUEONREC", True, MboConstants.NOACCESSCHECK)
                poline_mbo.setValue("GLCREDITACCT", tmg_stkinv_rbniacct, MboConstants.NOACCESSCHECK)
    
    except Exception as e:
        logger.error("Error in update_accrue_on_receipt: " + str(e))
        raise


def _is_ferc_sub_stk(poline_mbo):
    """
    Check if GLDEBITACCT FERCSUB segment is in TMG_STKINVFERCSUBS domain.
    
    Args:
        poline_mbo: POLINE MboRemote object
        
    Returns:
        True if FERCSUB matches stock inventory domain values
    """
    from psdi.mbo import GLFormat
    
    try:
        # Get stock inventory FERCSUB domain values
        fercsubs_set = poline_mbo.getMboSet("$tmg_stkinvfercsubs", "ALNDOMAIN", 
            "domainid='TMG_STKINVFERCSUBS'")
        
        # Get GL debit account and parse segments
        gl_debit_acct = poline_mbo.getString("GLDEBITACCT")
        orgid = poline_mbo.getOrgForGL("GLDEBITACCT")
        gl_account = GLFormat(gl_debit_acct, orgid)
        segments = gl_account.getSegments()
        
        # Check if first segment starts with any domain prefix
        cnt = 0
        while True:
            fercsub_mbo = fercsubs_set.getMbo(cnt)
            if fercsub_mbo is None:
                fercsubs_set.close()
                return False
                
            prefix = fercsub_mbo.getString("VALUE")
            if segments[0].startswith(prefix):
                fercsubs_set.close()
                return True
                
            cnt += 1
            
    except Exception as e:
        logger.error("Error in _is_ferc_sub_stk: " + str(e))
        raise
