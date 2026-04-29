# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusFldRFQLineItemNum - RFQ Line Item Number Field Validator
# Launch Point: ATTRIBUTE on RFQLINE.ITEMNUM (ACTION, LISTFILTER events)
# ==========================================================================================
#
# DESCRIPTION:
#   Validates and manages item number selection on RFQ lines. Filters item lookup to exclude
#   items in PENDING or OBSOLETE status. Automatically populates external comment field from
#   selected inventory item.
#
# BUSINESS REQUIREMENTS (SC-6.15, MM-TC-06):
#   - Item Status Extension: Filter out PENDING/OBSOLETE items from RFQ selection
#   - External Comment Extension: Copy inventory external comments to RFQ line
#   - Ensure only valid, active items can be quoted
#
# CONVERTED FROM: tmg.plus.app.rfq.TMG_PlusFldRFQLineItemNum
#   Original: 142 LOC (Medium complexity)
#   TR/PPM: SC-6.15 (Item Status), MM-TC-06 (External Comment)
#   TRs: TR004466, TR006318
#
# ==========================================================================================

from psdi.mbo import MboConstants

def action(mbo, launchPointName):
    """
    ACTION event - Triggered when itemnum is selected on RFQ line.
    Copies external comment from inventory to RFQ line.
    """
    
    itemnum_value = mbo.getString("itemnum")
    
    if itemnum_value and itemnum_value != "":
        # Get INVENTORY relationship for this item
        inventory_set = mbo.getMboSet("INVENTORY")
        
        if not inventory_set.isEmpty():
            inventory_mbo = inventory_set.getMbo(0)
            inv_ext_comment = inventory_mbo.getString("tmg_externalcomment")
            
            # Set external comment on RFQ line (flags 11L = NOVALIDATION_AND_NOACTION)
            mbo.setValue("tmg_externalcomment", inv_ext_comment, 
                        MboConstants.NOVALIDATION_AND_NOACTION | MboConstants.NOACCESSCHECK)
        
        inventory_set.close()


def listfilter(mbo, launchPointName):
    """
    LISTFILTER event - Restricts item lookup to exclude PENDING and OBSOLETE items.
    
    Uses SYNONYMDOMAIN to translate status maxvalues to internal values,
    then filters ITEMORGINFO for the current organization.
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
    "autoscript": "TMG.PLUSFLDRFQLINEITEMNUM",
    "description": "RFQ Line Item Number Validator - Filters items and sets comments",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "RFQLINE",
            "attribute": "ITEMNUM",
            "events": ["ACTION", "LISTFILTER"]
        }
    ],
    "references": {
        "extension": "SC-6.15 Item Status, MM-TC-06 External Comment",
        "javaClass": "tmg.plus.app.rfq.TMG_PlusFldRFQLineItemNum",
        "priority": "Medium",
        "complexity": "Medium",
        "trs": ["TR004466", "TR006318"]
    }
}
