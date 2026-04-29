################################################################################
# Script: pluscompitem.itemnum.listfilter.py
# Extension: SC-6.15
# Author: AK
# Date: 2008-07-29
#
# Description:
# Field validation script for PLUSCOMPITEM.ITEMNUM that filters item lookup to
# exclude items in PENDING or OBSOLETE status. Ensures only active items can be
# linked to companies.
#
# Business Logic:
# - Filters item list to exclude:
#   * Items with status PENDING
#   * Items with status OBSOLETE
# - Uses TMG_ITEMSTATUS domain and SYNONYMDOMAIN for status translation
# - Checks ITEMORGINFO for organization-specific status
#
# TR/PPM References:
# - SC-6.15: Item status extension
# - TR004466, TR006318: Various status filtering fixes
#
# Dependencies:
# - PlusFldItemNum (parent class)
# - ITEMORGINFO (item status by org)
# - SYNONYMDOMAIN (status translation)
#
# Launch Point: SCPLUSCOMPITEM_LISTFILTER
# Object: PLUSCOMPITEM
# Event: LISTFILTER
################################################################################

from psdi.mbo import SqlFormat

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# retrieveList - Filter item lookup list
################################################################################
def retrieveList():
    """
    Filters the item lookup list to exclude items in PENDING or OBSOLETE status.
    Only shows active items that can be linked to companies.
    
    Returns:
        MboSetRemote: Filtered item list
    """
    pluscompitem_mbo = mbo_value.getMbo()
    
    # Get item set from parent behavior
    item_set = pluscompitem_mbo.getMboSet("ITEM", "ITEM", "")
    
    # Apply restriction to exclude PENDING and OBSOLETE items
    return restrict_items(item_set, pluscompitem_mbo)


################################################################################
# Helper Functions
################################################################################
def restrict_items(item_set, pluscompitem_mbo):
    """
    Restricts items to exclude PENDING or OBSOLETE status.
    
    Args:
        item_set: The item MboSetRemote
        pluscompitem_mbo: The PLUSCOMPITEM MboRemote object
    
    Returns:
        MboSetRemote: Restricted item set
    """
    # Build where clause to exclude PENDING and OBSOLETE items
    sqf = SqlFormat(pluscompitem_mbo,
        "itemnum in (select itemnum from itemorginfo where orgid=:orgid " +
        "and status not in (select value from synonymdomain " +
        "where domainid='TMG_ITEMSTATUS' and maxvalue in ('PENDING','OBSOLETE')))")
    
    item_set.setWhere(sqf.format())
    return item_set


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.PLUSCOMPITEM.ITEMNUM.LISTFILTER",
    "description": "Filter company item lookup to exclude PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-07-29",
    "references": ["SC-6.15", "TR004466", "TR006318"],
    "launchpoints": [
        {
            "name": "SCPLUSCOMPITEM_LISTFILTER",
            "object": "PLUSCOMPITEM",
            "attribute": "ITEMNUM",
            "event": "LISTFILTER",
            "description": "Filter item list to exclude PENDING/OBSOLETE items"
        }
    ]
}
