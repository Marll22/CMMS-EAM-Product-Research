# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusCFldToolTransItemnum - Tool Transaction Item Number Field Validator
# Launch Point: ATTRIBUTE on TOOLTRANS.ITEMNUM (LISTFILTER event)
# ==========================================================================================
#
# DESCRIPTION:
#   Validates item number field on tool transactions. Filters item lookup to exclude items
#   in PENDING or OBSOLETE status for the current organization. Extends base tool transaction
#   item validation with custom item status filtering.
#
# BUSINESS REQUIREMENTS (SC-6.15, ALM Defect 2546):
#   - Item Status Extension: Filter out PENDING/OBSOLETE items from tool transaction selection
#   - Ensure only valid, active items can be used in tool transactions
#   - Support base TOOL app (7.5+) instead of deprecated PLUSCTOOL app
#
# CONVERTED FROM: tmg.plusc.app.tool.TMG_PlusCFldToolTransItemnum
#   Original: 125 LOC (Medium complexity)
#   TR/PPM: SC-6.15 (Item Status Extension)
#   TRs: TR004466, TR006318, ALM Defect 2546
#
# ==========================================================================================

from psdi.mbo import MboConstants

def listfilter(mbo, launchPointName):
    """
    LISTFILTER event - Restricts item lookup to exclude PENDING and OBSOLETE items.
    
    Uses SYNONYMDOMAIN to translate status maxvalues to internal values,
    then filters ITEMORGINFO for the current organization.
    
    Same filtering logic as RFQ line item validator.
    """
    
    from psdi.mbo import SqlFormat
    
    # Filter: itemnum must be in ITEMORGINFO for this org, excluding PENDING/OBSOLETE status
    sqf = SqlFormat(mbo, 
        "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
        "and status not in (select value from synonymdomain " +
        "where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')))")
    
    return sqf.format()


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.PLUSCFLDTOOLTRANSITEMNUM",
    "description": "Tool Transaction Item Number Validator - Filters out PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TOOLTRANS_ITEMNUM_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TOOLTRANS",
            "attributeName": "ITEMNUM",
            "description": "Filter tool transaction items to exclude PENDING/OBSOLETE status",
            "retrieveList": True
        }
    ]
}
