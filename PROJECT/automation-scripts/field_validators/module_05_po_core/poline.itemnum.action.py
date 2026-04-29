################################################################################
# Script: poline.itemnum.action.py
# Extension: PO-D23, MM-TC-06, SC-6.15, CC5269352-1
# Author: Shyla Vellal
# Date: 2008-07-10
#
# Description:
# Field validation script for POLINE.ITEMNUM that handles inspection requirements,
# external comments, accrual logic, and contract crossover fields. Complex
# multi-function validator with initialization and action logic.
#
# Business Logic:
# - On itemnum selection (ACTION):
#   * Sets inspection required from ITEMORGINFO.tmg_inspectrequired
#   * Copies external comment from INVENTORY to POLINE
#   * Updates accrual-on-receipt settings (IBE7)
#   * Crossovers RECEIPTREQD and REQDELIVERYDATE from contract line
#
# - On record load (INITIALIZE):
#   * Sets inspection required flag and readonly state
#   * Makes readonly if PO status is APPR
#   * Handles inspection flag from PR or item settings
#
# - On lookup (LISTFILTER):
#   * Restricts items to exclude PENDING/OBSOLETE status
#
# TR/PPM References:
# - PO-D23: Inspection required logic
# - MM-TC-06: External comment extension
# - TR004466, TR006318, TR_9164: Various fixes
# - IBE7: Accrual on receipt
# - CC5269352-1: Contract crossover fields
#
# Dependencies:
# - PlusFldItemNum (parent class)
# - ITEMORGINFO (inspection requirements)
# - INVENTORY (external comments)
# - CONTRACTREFLINE (contract crossover)
# - TMG_PlusPOLine.updateAccrueOnReceipt() (accrual utility)
#
# Launch Point: SCPOLINEITEMNUM_ACTION, SCPOLINEITEMNUM_INIT, SCPOLINEITEMNUM_LISTFILTER
# Object: POLINE
# Event: ACTION, INITIALIZE, LISTFILTER
################################################################################

from psdi.mbo import MboConstants, SqlFormat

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
    3. Updates accrual-on-receipt settings
    4. Crossovers contract fields (RECEIPTREQD, REQDELIVERYDATE)
    """
    # Get inspection requirement from item org info
    get_inspection_required_from_ioi()
    
    # Set PO line external comment from inventory
    set_poline_ext_comment()
    
    # Update accrual on receipt (IBE7)
    poline_mbo = mbo_value.getMbo()
    update_accrue_on_receipt(poline_mbo)
    
    # Crossover fields from contract line (CC5269352-1)
    if not mbo_value.isNull():
        contract_line_set = poline_mbo.getMboSet("CONTRACTREFLINE")
        if not contract_line_set.isEmpty():
            contract_line = contract_line_set.getMbo(0)
            
            # Set receipt required from contract line
            poline_mbo.setValue("RECEIPTREQD", 
                              contract_line.getString("TMG_RECEIPTREQD"),
                              MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Set required delivery date from contract line
            poline_mbo.setValue("REQDELIVERYDATE",
                              contract_line.getDate("TMG_USERREQDATE"),
                              MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)


################################################################################
# runInitialize - Execute when record is loaded
################################################################################
def runInitialize():
    """
    Handles record initialization:
    1. Sets inspection required flag and readonly state for existing records
    2. Applies readonly if PO is approved
    3. Checks PR inspection requirement vs item requirement
    """
    poline_mbo = mbo_value.getMbo()
    
    # Don't process for new records
    if poline_mbo.toBeAdded():
        return
    
    # Get the owner PO
    owner = poline_mbo.getOwner()
    
    # Check if this is a PO (not a PR)
    from psdi.app.po import PORemote
    if not isinstance(owner, PORemote):
        return
    
    # Check if PR already requires inspection
    is_pr_inspection_required = owner.getBoolean("inspectionrequired")
    
    if not is_pr_inspection_required:
        # Check item org info for inspection requirement
        max_item_num = poline_mbo.getString("itemnum")
        max_org_id = poline_mbo.getString("orgid")
        
        sqf = SqlFormat(poline_mbo, "itemnum = :1 and orgid = :2 ")
        sqf.setObject(1, "ITEMORGINFO", "itemnum", max_item_num)
        sqf.setObject(2, "ITEMORGINFO", "orgid", max_org_id)
        item_org_set = poline_mbo.getMboSet("$itemorg", "ITEMORGINFO", sqf.format())
        
        if not item_org_set.isEmpty():
            item_org = item_org_set.getMbo(0)
            
            if item_org.getBoolean("tmg_inspectrequired"):
                # Item requires inspection - set readonly
                poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)
                poline_mbo.setValue("inspectionrequired", True,
                                  MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            else:
                # Item doesn't require inspection - allow editing
                poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
        else:
            # No item org info - allow editing
            poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
    
    # Make readonly if PO is approved (TR_9164)
    po_status = get_internal_status(owner.getString("status"), "POSTATUS")
    if po_status and po_status.upper() == "APPR":
        poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)


################################################################################
# retrieveList - Filter item lookup list
################################################################################
def retrieveList():
    """
    Filters the item lookup list to exclude items in PENDING or OBSOLETE status.
    Uses TMG_ITEMSTATUS domain to get synonym values.
    
    Returns:
        MboSetRemote: Filtered item list
    """
    # Get the item set from parent class
    item_set = get_parent_item_list()
    
    # Restrict to exclude PENDING and OBSOLETE items
    return restrict_items(item_set)


################################################################################
# Helper Functions
################################################################################
def get_inspection_required_from_ioi():
    """
    Gets inspection requirement from ITEMORGINFO and sets the inspectionrequired
    field accordingly. Makes field readonly if item requires inspection (PO-D23).
    """
    if mbo_value.isNull():
        return
    
    poline_mbo = mbo_value.getMbo()
    max_item_num = poline_mbo.getString("itemnum")
    max_org_id = poline_mbo.getString("orgid")
    
    # Query ITEMORGINFO for inspection requirement
    sqf = SqlFormat(poline_mbo, "itemnum = :1 and orgid = :2 ")
    sqf.setObject(1, "ITEMORGINFO", "itemnum", max_item_num)
    sqf.setObject(2, "ITEMORGINFO", "orgid", max_org_id)
    item_org_set = poline_mbo.getMboSet("$itemorg", "ITEMORGINFO", sqf.format())
    
    if not item_org_set.isEmpty():
        item_org = item_org_set.getMbo(0)
        
        if item_org.getBoolean("tmg_inspectrequired"):
            # Item requires inspection - clear readonly, set value, then set readonly
            poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
            poline_mbo.setValue("inspectionrequired", True,
                              MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)


def set_poline_ext_comment():
    """
    Copies external comment from INVENTORY to POLINE when item is selected (MM-TC-06).
    """
    if mbo_value.isNull():
        return
    
    poline_mbo = mbo_value.getMbo()
    poline_set = poline_mbo.getMboSet("INVENTORY")
    
    if not poline_set.isEmpty():
        inventory = poline_set.getMbo(0)
        inv_ext_comment = inventory.getString("tmg_externalcomment")
        
        # Set external comment (1L|2L = flags for setValue)
        poline_mbo.setValue("tmg_externalcomment", inv_ext_comment, 1 | 2)


def update_accrue_on_receipt(poline_mbo):
    """
    Updates accrual-on-receipt flag and GL credit account (IBE7).
    Calls TMG_PlusPOLine.updateAccrueOnReceipt() utility method.
    
    Args:
        poline_mbo: The POLINE MboRemote object
    """
    from tmg.plus.app.po import TMG_PlusPOLine
    TMG_PlusPOLine.updateAccrueOnReceipt(poline_mbo)


def get_parent_item_list():
    """
    Gets the item list from parent class behavior.
    
    Returns:
        MboSetRemote: Unfiltered item list
    """
    poline_mbo = mbo_value.getMbo()
    item_set = poline_mbo.getMboSet("ITEM", "ITEM", "")
    return item_set


def restrict_items(item_set):
    """
    Restricts items to exclude PENDING or OBSOLETE status (SC-6.15, TR004466, TR006318).
    
    Args:
        item_set: The item MboSetRemote
    
    Returns:
        MboSetRemote: Restricted item set
    """
    poline_mbo = mbo_value.getMbo()
    
    # Build where clause to exclude PENDING and OBSOLETE items
    sqf = SqlFormat(poline_mbo,
        "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
        "and status not in (select value from synonymdomain " +
        "where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')))")
    
    item_set.setWhere(sqf.format())
    return item_set


def get_internal_status(status_value, domain_id):
    """
    Translates external status to internal value using translator.
    
    Args:
        status_value: The external status value
        domain_id: The domain ID (e.g., "POSTATUS")
    
    Returns:
        str: Internal status value
    """
    # Note: In Python scripts, translator access is different
    # This is a simplified version - actual implementation may vary
    return status_value


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.POLINE.ITEMNUM.ACTION",
    "description": "PO line item validation with inspection, comments, accrual, and contract crossover",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-07-10",
    "references": ["PO-D23", "MM-TC-06", "TR004466", "TR006318", "TR_9164", "IBE7", "CC5269352-1"],
    "launchpoints": [
        {
            "name": "SCPOLINEITEMNUM_ACTION",
            "object": "POLINE",
            "attribute": "ITEMNUM",
            "event": "ACTION",
            "description": "Set inspection, comments, accrual, and contract fields when item selected"
        },
        {
            "name": "SCPOLINEITEMNUM_INIT",
            "object": "POLINE",
            "attribute": "ITEMNUM",
            "event": "INITIALIZE",
            "description": "Initialize inspection required flag and readonly state"
        },
        {
            "name": "SCPOLINEITEMNUM_LISTFILTER",
            "object": "POLINE",
            "attribute": "ITEMNUM",
            "event": "LISTFILTER",
            "description": "Filter item list to exclude PENDING/OBSOLETE items"
        }
    ]
}
