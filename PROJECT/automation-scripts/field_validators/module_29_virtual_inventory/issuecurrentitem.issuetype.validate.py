# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_FldIssueCurrentItemIssueType - Issue Current Item Issue Type Validator
# Launch Point: ATTRIBUTE on ISSUECURRENTITEM.ISSUETYPE (VALIDATE event)
# ==========================================================================================
#
# DESCRIPTION:
#   Virtual field validator for issue type on current item issue dialog. Prevents returning
#   consigned items from storerooms where they are consigned. Validates that when issue type
#   is changed to RETURN, the item is not consigned at the current store location.
#
# BUSINESS REQUIREMENTS (SC-9.23):
#   - Consignment Item Payment Extension
#   - Prevent RETURN of consigned items from consignment storerooms
#   - Validates TMG_CONSIGNED flag on INVENTORY when issue type changes to RETURN
#   - Throws exception if attempting to return consigned item
#
# CONVERTED FROM: tmg.app.inventory.virtual.TMG_FldIssueCurrentItemIssueType
#   Original: 51 LOC (Medium complexity)
#   TR/PPM: SC-9.23 (Payment of Consignment Items)
#
# ==========================================================================================

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

def validate(mbo, launchPointName):
    """
    VALIDATE event - Prevents return of consigned items from consignment storerooms.
    
    Validation Logic:
    1. Check if issue type is RETURN
    2. If RETURN and itemnum + storeloc are populated:
       - Query INVENTORY for this item/location combination
       - Check TMG_CONSIGNED flag
       - Throw exception if item is consigned at this location
    
    Business Rule: Cannot return consigned items from storerooms where they are consigned
    """
    
    # Get issue type and translate to internal value
    issue_type = mbo.getString("ISSUETYPE")
    
    from psdi.util import Translator
    translator = Translator(mbo.getUserInfo())
    issue_type_internal = translator.toInternalString("ISSUETYP", issue_type)
    
    # Only validate for RETURN issue type
    if issue_type_internal.upper() == "RETURN":
        itemnum_value = mbo.getString("itemnum")
        storeloc_value = mbo.getString("storeloc")
        
        # Both itemnum and storeloc must be populated
        if itemnum_value and itemnum_value != "" and storeloc_value and storeloc_value != "":
            # Check if item is consigned at this location
            from psdi.mbo import SqlFormat
            sqf = SqlFormat(mbo, "itemnum = :1 and location = :2 and siteid=:3 and orgid=:4")
            sqf.setObject(1, "INVENTORY", "itemnum", itemnum_value)
            sqf.setObject(2, "INVENTORY", "location", storeloc_value)
            sqf.setObject(3, "INVENTORY", "siteid", mbo.getString("siteid"))
            sqf.setObject(4, "INVENTORY", "orgid", mbo.getString("orgid"))
            
            inv_set = mbo.getMboSet("$inventory", "INVENTORY", sqf.format())
            
            if not inv_set.isEmpty():
                inv_mbo = inv_set.getMbo(0)
                
                # Check TMG_CONSIGNED flag
                is_consigned = inv_mbo.getBoolean("TMG_CONSIGNED")
                
                if is_consigned:
                    # Cannot return consigned item from this storeroom
                    raise MXApplicationException("inventory", "TMG_ConsignItemNoReturn")
            
            inv_set.close()


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.FLDISSUECURRENTITEMISSUETYPE",
    "description": "Issue Current Item Issue Type Validator - Prevents return of consigned items",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "ISSUECURRENTITEM",
            "attribute": "ISSUETYPE",
            "events": ["VALIDATE"]
        }
    ],
    "references": {
        "extension": "SC-9.23",
        "description": "Payment of Consignment Items",
        "javaClass": "tmg.app.inventory.virtual.TMG_FldIssueCurrentItemIssueType",
        "priority": "Medium",
        "complexity": "Medium"
    }
}
