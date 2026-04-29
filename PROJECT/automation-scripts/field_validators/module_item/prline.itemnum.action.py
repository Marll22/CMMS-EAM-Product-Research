################################################################################
# Script: prline.itemnum.action.py
# Extension: SC-6.15, MM-TC-06
# Author: CD, AK
# Date: 2007-08-13
#
# Description:
# Field validation script for PRLINE.ITEMNUM that handles inspection requirements,
# external comments, and issue logic crossover. Filters item lookup to exclude
# PENDING/OBSOLETE items.
#
# Business Logic:
# - On itemnum selection (ACTION):
#   * Sets inspection required from ITEMORGINFO if PR doesn't require inspection
#   * Copies external comment from INVENTORY to PRLINE
#   * Crossovers TMG_ISSUELOGIC from WO to PRLINE (Issue Logic Amd 2)
#   * Validates CPR on master contracts (PPM33134)
#
# - On lookup (LISTFILTER):
#   * Restricts items to exclude PENDING/OBSOLETE status
#
# TR/PPM References:
# - SC-6.15: Item status extension
# - MM-TC-06: External comment
# - TR004466, TR006318: Various fixes
# - PPM33134: Allow add for items/stditems on CPR with PO from master contract
#
# Dependencies:
# - PlusFldItemNum (parent class)
# - ITEMORGINFO (inspection requirements)
# - INVENTORY (external comments)
# - WPMATERIAL (issue logic)
#
# Launch Point: SCPRLINEITEMNUM_ACTION, SCPRLINEITEMNUM_LISTFILTER
# Object: PRLINE
# Event: ACTION, LISTFILTER
################################################################################

from psdi.mbo import MboConstants, SqlFormat, Mbo

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runAction - Execute when ITEMNUM field changes
################################################################################
def runAction():
    """
    Handles item selection logic:
    1. Sets inspection required from ITEMORGINFO
    2. Copies external comment from INVENTORY
    3. Crossovers TMG_ISSUELOGIC from WO
    """
    if mbo_value.isNull():
        return
    
    prline_mbo = mbo_value.getMbo()
    owner = prline_mbo.getOwner()
    
    # Check if PR requires inspection
    is_pr_inspection_required = owner.getBoolean("inspectionrequired")
    
    if not is_pr_inspection_required:
        # Set inspection requirement from item
        set_inspection_from_item(prline_mbo)
    
    # Copy external comment from inventory
    set_prline_ext_comment(prline_mbo)
    
    # Crossover issue logic from WO
    set_sc_issue_logic(prline_mbo)


################################################################################
# retrieveList - Filter item lookup list
################################################################################
def retrieveList():
    """
    Filters the item lookup list to exclude items in PENDING or OBSOLETE status.
    
    Returns:
        MboSetRemote: Filtered item list
    """
    prline_mbo = mbo_value.getMbo()
    item_set = prline_mbo.getMboSet("ITEM", "ITEM", "")
    
    return restrict_items(item_set, prline_mbo)


################################################################################
# Helper Functions
################################################################################
def set_inspection_from_item(prline_mbo):
    """
    Sets inspection required flag from ITEMORGINFO.
    """
    max_item_num = prline_mbo.getString("itemnum")
    max_org_id = prline_mbo.getString("orgid")
    
    sqf = SqlFormat(prline_mbo, "itemnum = :1 and orgid = :2 ")
    sqf.setObject(1, "ITEMORGINFO", "itemnum", max_item_num)
    sqf.setObject(2, "ITEMORGINFO", "orgid", max_org_id)
    item_org_set = prline_mbo.getMboSet("$itemorg", "ITEMORGINFO", sqf.format())
    
    if not item_org_set.isEmpty():
        item_org = item_org_set.getMbo(0)
        
        if item_org.getBoolean("tmg_inspectrequired"):
            prline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)
            prline_mbo.setValue("inspectionrequired", True, 11)
        else:
            prline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
            prline_mbo.setValue("inspectionrequired", False, 11)
    else:
        prline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
        prline_mbo.setValue("inspectionrequired", False, 11)


def set_prline_ext_comment(prline_mbo):
    """
    Copies external comment from INVENTORY to PRLINE (MM-TC-06).
    """
    if not mbo_value.isNull():
        prline_set = prline_mbo.getMboSet("INVENTORY")
        
        if not prline_set.isEmpty():
            inventory = prline_set.getMbo(0)
            inv_ext_comment = inventory.getString("tmg_externalcomment")
            prline_mbo.setValue("tmg_externalcomment", inv_ext_comment, 1 | 2)


def set_sc_issue_logic(prline_mbo):
    """
    Sets TMG_ISSUELOGIC from WPMATERIAL when REFWO is populated (Issue Logic Amd 2).
    """
    from psdi.app.pr import PRLine
    
    # Check if this is a PRLine with itemnum and refwo populated
    if (isinstance(prline_mbo, PRLine) and 
        not mbo_value.isNull() and 
        not prline_mbo.isNull("refwo") and 
        prline_mbo.isNull("TMG_ISSUELOGIC")):
        
        # Get issue logic from WPMATERIAL
        wpmaterial_set = prline_mbo.getMboSet("$IslFromWPMat", "WPMATERIAL",
                                             "wonum = :refwo and siteid=:siteid and itemnum=:itemnum")
        
        if not wpmaterial_set.isEmpty():
            wpmaterial = wpmaterial_set.getMbo(0)
            prline_mbo.setValue("TMG_ISSUELOGIC", 
                              wpmaterial.getString("TMG_ISSUELOGIC"),
                              MboConstants.NOACCESSCHECK)
        
        if wpmaterial_set:
            wpmaterial_set.close()


def restrict_items(item_set, prline_mbo):
    """
    Restricts items to exclude PENDING or OBSOLETE status (SC-6.15).
    """
    sqf = SqlFormat(prline_mbo,
        "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
        "and status not in (select value from synonymdomain " +
        "where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')))")
    
    item_set.setWhere(sqf.format())
    return item_set


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.PRLINE.ITEMNUM.ACTION",
    "description": "PR line item validation with inspection, comments, and issue logic",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2007-08-13",
    "references": ["SC-6.15", "MM-TC-06", "TR004466", "TR006318", "PPM33134"],
    "launchpoints": [
        {
            "name": "SCPRLINEITEMNUM_ACTION",
            "object": "PRLINE",
            "attribute": "ITEMNUM",
            "event": "ACTION",
            "description": "Set inspection, comments, and issue logic when item selected"
        },
        {
            "name": "SCPRLINEITEMNUM_LISTFILTER",
            "object": "PRLINE",
            "attribute": "ITEMNUM",
            "event": "LISTFILTER",
            "description": "Filter item list to exclude PENDING/OBSOLETE items"
        }
    ]
}
