# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_FldTransferCurItemToStoreloc - Transfer Current Item To Store Location Validator
# Launch Point: ATTRIBUTE on TRANSFERCURITEM.TOSTORELOC (ACTION, VALIDATE, LISTFILTER events)
# ==========================================================================================
#
# DESCRIPTION:
#   Virtual field validator for transfer destination store location (tostoreloc). Validates
#   and manages item transfers with special handling for tool inventory. Prevents transfer
#   of consigned items (SC-9.23), validates destination location, and sets GL debit account
#   for tool transfers.
#
# BUSINESS REQUIREMENTS (SC-9.23, TR 13190):
#   - Validate destination store location exists and is valid for target site
#   - Handle TMG_PlusToolInv transfers with special GL account updates
#   - Set gldebitacct from location's toolcontrolacc for tool transfers
#   - Filter store location lookup to show only locations with ACTIVE/PENDOBS items
#   - Prevent transfer of consigned items (commented out - no longer used)
#
# CONVERTED FROM: tmg.app.inventory.virtual.TMG_FldTransferCurItemToStoreloc
#   Original: 155 LOC (Medium complexity)
#   TR/PPM: SC-9.23 (Consignment Items), TR 13190 (Tool Inventory type change), TR5139, ALM 1932
#
# ==========================================================================================

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

def action(mbo, launchPointName):
    """
    ACTION event - Validates destination location and sets GL account for tool transfers.
    
    Special handling for TMG_PlusToolInv:
    - Validates tositeid is not null
    - Ensures destination location exists and is valid for site
    - Sets gldebitacct from location's toolcontrolacc
    """
    
    owner = mbo.getOwner()
    
    # TR 13190: Check if owner is a tool inventory object (type changed from ToolInv to TMG_PlusToolInv)
    if owner is not None:
        owner_name = owner.getName()
        
        # Check if this is a tool transfer (owner would be tool inventory)
        if "TOOL" in owner_name.upper():
            location_value = mbo.getString("tostoreloc")
            tositeid = mbo.getString("tositeid")
            
            # Validate tositeid is not null
            if not tositeid or tositeid == "":
                raise MXApplicationException("inventory", "siteundefined")
            
            # Validate destination location exists and is valid for target site
            from psdi.mbo import SqlFormat
            sqf = SqlFormat(mbo, "location=:tostoreloc and siteid = :tositeid")
            dest_loc_set = mbo.getMboSet("$TransferCurItem_ToStorelocSet", "LOCATIONS", sqf.format())
            
            if dest_loc_set.isEmpty():
                params = [location_value, tositeid]
                raise MXApplicationException("locations", "invalidlocationsite", params)
            
            # Get destination location and set GL debit account from toolcontrolacc
            dest_loc_mbo = dest_loc_set.getMbo(0)
            toolcontrolacc = dest_loc_mbo.getString("toolcontrolacc")
            
            mbo.setValue("gldebitacct", toolcontrolacc, 
                        MboConstants.NOVALIDATION_AND_NOACTION | MboConstants.NOACCESSCHECK)
            
            dest_loc_set.close()


def validate(mbo, launchPointName):
    """
    VALIDATE event - Validates consignment transfer restrictions (currently disabled).
    
    SC-9.23 Extension (commented out in original):
    Originally prevented transfer of consigned items to consignment storerooms.
    This validation is no longer used per comments in original Java code.
    """
    
    # Original consignment validation logic is commented out in Java source
    # Keeping this as placeholder for documentation
    pass


def listfilter(mbo, launchPointName):
    """
    LISTFILTER event - Filters store location lookup to show only locations with active items.
    
    TR5139 / ALM 1932: Shows only storerooms where this item/tool is in status 'ACTIVE' or 'PENDOBS'
    """
    
    itemnum_value = mbo.getString("itemnum")
    
    if not itemnum_value or itemnum_value == "":
        return None  # No filtering if no item selected
    
    tositeid = mbo.getString("tositeid")
    orgid = mbo.getString("orgid")
    
    # Build where clause based on whether tositeid is populated
    from psdi.mbo import SqlFormat
    
    if not tositeid or tositeid == "":
        # Filter by orgid only
        sqf = SqlFormat(mbo, "itemnum = :1 and orgid=:2")
        sqf.setObject(1, "INVENTORY", "itemnum", itemnum_value)
        sqf.setObject(2, "INVENTORY", "orgid", orgid)
    else:
        # Filter by itemnum, siteid, and orgid
        sqf = SqlFormat(mbo, "itemnum = :1 and siteid=:2 and orgid=:3")
        sqf.setObject(1, "INVENTORY", "itemnum", itemnum_value)
        sqf.setObject(2, "INVENTORY", "siteid", tositeid)
        sqf.setObject(3, "INVENTORY", "orgid", orgid)
    
    inv_set = mbo.getMboSet("$invSet", "INVENTORY", sqf.format())
    
    # Build list of valid store locations (those with ACTIVE or PENDOBS items)
    valid_locations = []
    for i in range(inv_set.count()):
        inv_mbo = inv_set.getMbo(i)
        if inv_mbo is not None:
            # Use internal status check
            from psdi.util import Translator
            translator = Translator(mbo.getUserInfo())
            status_internal = translator.toInternalString("ITEMSTATUS", inv_mbo.getString("status"))
            
            if status_internal in ["ACTIVE", "PENDOBS"]:
                location = inv_mbo.getString("location")
                if location not in valid_locations:
                    valid_locations.append(location)
    
    inv_set.close()
    
    # Return filter for valid locations
    if len(valid_locations) > 0:
        location_list = "','".join(valid_locations)
        return "location in ('" + location_list + "')"
    else:
        return "1=0"  # No valid locations - return empty result


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.FLDTRANSFERCURITEMTOSTORELOC",
    "description": "Transfer Current Item To Store Location Validator - Handles tool transfers and location validation",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "TRANSFERCURITEM",
            "attribute": "TOSTORELOC",
            "events": ["ACTION", "VALIDATE", "LISTFILTER"]
        }
    ],
    "references": {
        "extension": "SC-9.23 Consignment Items, TR 13190 Tool Inventory",
        "javaClass": "tmg.app.inventory.virtual.TMG_FldTransferCurItemToStoreloc",
        "priority": "Medium",
        "complexity": "Medium",
        "trs": ["TR5139", "TR 13190", "ALM 1932"]
    }
}
