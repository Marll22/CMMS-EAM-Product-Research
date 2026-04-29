################################################################################
#
#  SCRIPT:  invbalances.obj.aftersave.py
#
#  DESCRIPTION:  Process inventory balance updates after save:
#                - Auto-generate lot numbers for lotted items
#                - Copy memo fields to INVTRANS
#                - Clear future review date on balance decrement
#                - Save custom lot fields to INVLOT
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Medium
#  - Status: Converted to Python automation script
#  - Business Area: Inventory Management
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_InvBalances.java save()
#  - Java History:
#    * 20090731 RAD: TR008588 - Auto-generate lot numbers
#    * 20110618 SS: TR22053 - Clear future review on curbal decrement
#    * 20140317 BC: ALM 1919 - Set TMG_PCOUNTMEMO
#
#  BUSINESS REQUIREMENTS:
#  - Auto-generate lot numbers for new lotted items with custom fields
#  - Copy memo fields to INVTRANS for current balance adjustments
#  - Clear future review date on balance decrement (not bin-to-bin)
#  - Save custom lot fields to INVLOT on first save
#
#  TR REFERENCES: TR008588, TR22053, ALM 1919
#
################################################################################

from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat
from psdi.app.inventory import InventoryRemote
from psdi.app.inventory import MatRecTransRemote

# Auto-generate lot number for new lotted items with custom lot data
if mbo.toBeAdded():
    item = None
    
    # Get item from various sources
    inventoryMbo = mbo.getOwner()
    if inventoryMbo and isinstance(inventoryMbo, InventoryRemote):
        itemOwner = inventoryMbo.getOwner()
        if itemOwner:
            from psdi.app.item import ItemRemote
            if isinstance(itemOwner, ItemRemote):
                item = itemOwner
    
    if not item:
        itemSet = mbo.getMboSet("ITEM")
        if not itemSet.isEmpty():
            item = itemSet.getMbo(0)
    
    # If item is lotted and lotnum is null but custom lot fields exist
    if (item and item.isLotted() and mbo.getMboValue("lotnum").isNull() and
        (not mbo.getMboValue("tmg_lotheat").isNull() or 
         not mbo.getMboValue("tmg_lotbatch").isNull() or 
         not mbo.getMboValue("tmg_mfglotnum").isNull())):
        
        sqf = SqlFormat(mbo, "orgid = :1 and autokeyname = :2")
        sqf.setObject(1, "AUTOKEY", "orgid", mbo.getString("orgid"))
        sqf.setObject(2, "AUTOKEY", "autokeyname", "INVLOTNUM")
        
        autokeySet = mbo.getMboSet("$autokeySet", "AUTOKEY", sqf.format())
        try:
            autokeyMbo = autokeySet.getMbo(0)
            seed = autokeyMbo.getInt("seed") + 1
            newlotNum = str(seed)
            
            mbo.setValue("lotnum", newlotNum,
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            autokeyMbo.setValue("seed", seed,
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        finally:
            autokeySet.close()

# Copy memo fields to INVTRANS for current balance adjustments
owner = mbo.getOwner()
if owner and isinstance(owner, InventoryRemote):
    tmg_memo = mbo.getString("tmg_memo")
    tmg_adjustmentmemo = mbo.getString("tmg_adjustmentmemo")
    
    if tmg_memo and tmg_adjustmentmemo:
        invtransSet = mbo.getMboSet("INVTRANS")
        try:
            if not invtransSet.isEmpty():
                invtrans = invtransSet.getMbo(0)
                
                # Check if this is a current balance adjustment
                tr = mbo.getTranslator()
                transtype = invtrans.getString("transtype")
                internalType = tr.toInternalString("ITTYPE", transtype)
                
                if internalType and internalType.upper() == "CURBALADJ":
                    invtrans.setValue("memo", tmg_memo, 2)
                    invtrans.setValue("tmg_adjustmentmemo", tmg_adjustmentmemo, 2)
        finally:
            invtransSet.close()

# Clear future review date when current balance decrements
if mbo.getMboValue("curbal").isModified():
    currentVal = mbo.getMboValue("curbal").getCurrentValue().asFloat()
    previousVal = mbo.getMboValue("curbal").getPreviousValue().asFloat()
    
    if currentVal < previousVal:
        inventoryMbo = mbo.getOwner()
        
        if not inventoryMbo or not isinstance(inventoryMbo, InventoryRemote):
            invSet = mbo.getMboSet("INVENTORY")
            try:
                if not invSet.isEmpty():
                    inventoryMbo = invSet.getMbo(0)
            finally:
                invSet.close()
        
        if inventoryMbo and not inventoryMbo.isNull("tmg_futurereview"):
            # Check if this is bin-to-bin transfer (same storeroom)
            shouldClear = True
            matrecTransMbo = inventoryMbo.getOwner()
            
            if matrecTransMbo and isinstance(matrecTransMbo, MatRecTransRemote):
                fromStoreloc = matrecTransMbo.getString("fromstoreloc")
                toStoreloc = matrecTransMbo.getString("tostoreloc")
                
                # Don't clear if transferring within same storeroom
                if fromStoreloc == toStoreloc:
                    shouldClear = False
            
            if shouldClear:
                inventoryMbo.setValueNull("tmg_futurereview",
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)

# Save custom lot fields to INVLOT on first save
if (mbo.toBeAdded() and
    (not mbo.getMboValue("tmg_lotheat").isNull() or
     not mbo.getMboValue("tmg_lotbatch").isNull() or
     not mbo.getMboValue("tmg_mfglotnum").isNull())):
    
    # Get shared INVLOT set
    sqf = SqlFormat(mbo, "itemnum = :itemnum and location = :location and lotnum = :lotnum and itemsetid = :itemsetid and siteid = :siteid")
    invlotSet = mbo.getThisMboSet().getSharedMboSet("INVLOT", sqf.format())
    
    try:
        if not invlotSet.isEmpty():
            invlot = invlotSet.getMbo(0)
            invlot.setValue("tmg_heat", mbo.getString("tmg_lotheat"),
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invlot.setValue("tmg_batch", mbo.getString("tmg_lotbatch"),
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invlot.setValue("mfglotnum", mbo.getString("tmg_mfglotnum"),
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    finally:
        invlotSet.close()

scriptConfig = {
    "autoscript": "INVBALANCES.OBJ.AFTERSAVE",
    "description": "Process inventory balance updates after save",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "INVBALANCES_OBJ_AFTERSAVE",
        "launchPointType": "OBJECT",
        "objectName": "INVBALANCES",
        "active": True,
        "description": "Auto-generate lot numbers, copy memos, manage future review",
        "save": True,
        "add": True,
        "update": True,
        "delete": False,
        "afterSave": True
    }]
}
