################################################################################
# Script:
# Object Launch Point - BEFORE SAVE
#
# Launch Point: PLUSINVENTORY.OBJ.SAVE
# Object: TMG_PLUSINVENTORY
#
# Author: Converted from Java MBO TMG_PlusInventory
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusInventory.java save() method
#                                         TR5347, CC4932686-1, ALM 3586, PPM 31561/32842/33640/31801/36425
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: High
# - Status: Converted to Python automation script
# - Business Area: Inventory Management
#
################################################################################
#
# DESCRIPTION:
#   Sets new inventory status from organization defaults, creates initial status
#   history record, and auto-creates INVBALANCES records for tool cribs or default bins.
#
# BUSINESS REQUIREMENTS:
#   - Set inventory status from ITEMORGINFO.STATUS on new records
#   - Set statusdate to current date
#   - Create initial status history record
#   - Auto-create INVBALANCES records:
#     * For TOOL items in tool cribs: Create record for each bin in crib
#     * For other items: Create single default bin record if curbal=0 and no lotnum
#   - Validate organization status exists before save
#
# CONVERTED FROM: tmg.plus.app.inventory.TMG_PlusInventory.save(), setNewStatus(), 
#                 createHistoryRecord(), createInvbalances()
#   Original: Java MBO save() and helper methods
#   TR: TR5347, CC4932686-1, ALM 3586, PPM 31561/32842/33640/31801/36425
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat, Mbo
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSINVENTORY")
className = "plusinventory.obj.save"


def set_new_status():
    # Sets inventory status from organization-level item status when newly added.
    #
    # Looks up ITEMORGINFO for the item/org/itemsetid and copies the status
    # to the inventory record. Throws exception if no org status found.
    logger.debug(className + ": Setting new inventory status from organization")
    
    # Build SQL format to find ITEMORGINFO
    sqf_org_stat = SqlFormat(mbo, "itemnum=:itemnum and orgid=:orgid and itemsetid=:itemsetid")
    item_org_info_set = mbo.getMboSet("$invOrgStat", "ITEMORGINFO", sqf_org_stat.format())
    
    if item_org_info_set.isEmpty():
        error_msg = "No organization status found for item"
        logger.error(className + ": " + error_msg)
        item_org_info_set.close()
        service.error("item", "itemOrgStat", [])
        return
    
    # Copy status from ITEMORGINFO
    org_status = item_org_info_set.getMbo(0).getString("status")
    mbo.setValue("status", org_status, MboConstants.NOACCESSCHECK)
    
    # Set statusdate to current date
    current_date = MXServer.getMXServer().getDate()
    mbo.setValue("statusdate", current_date, MboConstants.NOACCESSCHECK)
    
    item_org_info_set.close()
    
    logger.debug(className + ": Set inventory status to: " + str(org_status))


def create_history_record():
    # Creates initial status history record when inventory is first added.
    #
    # Only creates if status history is empty.
    logger.debug(className + ": Creating initial status history record")
    
    status_history = mbo.getStatusHistory()
    
    if status_history.isEmpty():
        logger.debug(className + ": Status history empty, adding initial record")
        status_history.add(MboConstants.NOACCESSCHECK)
    else:
        logger.debug(className + ": Status history already exists")


def create_invbalances():
    # Auto-creates INVBALANCES records for new inventory.
    #
    # Logic:
    # 1. Check if INVBALANCES already exists for bin/lot/condition
    # 2. If TOOL item in tool crib: Create INVBALANCES for all bins in crib
    # 3. If other item with no lotnum and curbal=0: Create default INVBALANCES
    logger.debug(className + ": Auto-creating INVBALANCES records")
    
    invbalance_set = mbo.getMboSet("INVBALANCES")
    
    # Build where clause to check existing INVBALANCES
    where_parts = []
    
    binnum = mbo.getString("binnum")
    if binnum is not None and binnum.strip() != "":
        where_parts.append("binnum = '" + binnum + "'")
    
    lotnum = mbo.getString("lotnum")
    if lotnum is not None and lotnum.strip() != "":
        where_parts.append("AND lotnum = '" + lotnum + "'")
    
    conditioncode = mbo.getString("conditioncode")
    if conditioncode is not None and conditioncode.strip() != "":
        where_parts.append("AND conditioncode = '" + conditioncode + "'")
    
    where_clause = " ".join(where_parts)
    invbalance_set.setWhere(where_clause)
    invbalance_set.reset()
    
    if not invbalance_set.isEmpty():
        logger.debug(className + ": INVBALANCES already exists, skipping auto-create")
        return
    
    logger.debug(className + ": No existing INVBALANCES found")
    
    # Check if this is a TOOL item in a tool crib location
    crib_store_set = mbo.getMboSet("$alndomain", "ALNDOMAIN",
                                     "domainid='TMG_TOOLCRIBS' and value='" + mbo.getString("location") + 
                                     "' and siteid='" + mbo.getString("siteid") + "'")
    
    itemtype = mbo.getString("itemtype")
    
    if itemtype is not None and itemtype.upper() == "TOOL" and not crib_store_set.isEmpty():
        # TOOL in crib - create INVBALANCES for all bins in crib
        logger.debug(className + ": TOOL item in crib, creating INVBALANCES for all bins")
        
        crib_set = mbo.getMboSet("$binmain", "TMG_BINS",
                                  "siteid='" + mbo.getString("siteid") + 
                                  "' and tmg_storeroom='" + mbo.getString("location") + "'")
        
        if crib_set is not None:
            for i in range(crib_set.count()):
                curr_mbo = crib_set.getMbo(i)
                if curr_mbo is None:
                    break
                
                inv_bal_rec = invbalance_set.add()
                inv_bal_rec.setValue("itemnum", mbo.getString("itemnum"), MboConstants.NOACCESSCHECK)
                inv_bal_rec.setValue("location", mbo.getString("location"), MboConstants.NOACCESSCHECK)
                inv_bal_rec.setValue("binnum", curr_mbo.getString("tmg_binnum"), MboConstants.NOACCESSCHECK)
                inv_bal_rec.setValue("siteid", mbo.getString("siteid"), MboConstants.NOACCESSCHECK)
                inv_bal_rec.setValue("orgid", mbo.getString("orgid"), MboConstants.NOACCESSCHECK)
                inv_bal_rec.setValue("itemsetid", mbo.getString("itemsetid"), MboConstants.NOACCESSCHECK)
                
                logger.debug(className + ": Created INVBALANCES for bin: " + curr_mbo.getString("tmg_binnum"))
        
        crib_set.close()
        crib_store_set.close()
    else:
        # Not a tool crib - create single default INVBALANCES if conditions met
        logger.debug(className + ": Non-crib item, checking if default INVBALANCES needed")
        
        lotnum_val = mbo.getString("lotnum")
        curbal = mbo.getDouble("curbal")
        
        if ((lotnum_val is None or lotnum_val.strip() == "") and curbal == 0.0):
            logger.debug(className + ": Creating default INVBALANCES record")
            
            inv_bal_rec = invbalance_set.add()
            inv_bal_rec.setValue("itemnum", mbo.getString("itemnum"), MboConstants.NOACCESSCHECK)
            inv_bal_rec.setValue("location", mbo.getString("location"), MboConstants.NOACCESSCHECK)
            inv_bal_rec.setValue("binnum", mbo.getString("binnum"), MboConstants.NOACCESSCHECK)
            inv_bal_rec.setValue("siteid", mbo.getString("siteid"), MboConstants.NOACCESSCHECK)
            inv_bal_rec.setValue("orgid", mbo.getString("orgid"), MboConstants.NOACCESSCHECK)
            inv_bal_rec.setValue("itemsetid", mbo.getString("itemsetid"), MboConstants.NOACCESSCHECK)
        else:
            logger.debug(className + ": Conditions not met for default INVBALANCES (lotnum or curbal)")


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing inventory save")
    
    # Set new status from organization defaults
    if mbo.isNew():
        set_new_status()
    
    # Create initial status history record
    create_history_record()
    
    # Auto-create INVBALANCES records for new inventory
    if mbo.toBeAdded():
        create_invbalances()
    
    logger.debug(className + ": Inventory save processing completed")

except Exception as e:
    logger.error(className + ": Error during inventory save", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSINVENTORY.OBJ.SAVE",
    "description": "TMG_PLUSINVENTORY beforeSave - Set status from org, create history, auto-create INVBALANCES (PPM 31801/32842)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSINVENTORY_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set inventory status from org defaults and auto-create INVBALANCES for tools/cribs",
            "objectName": "TMG_PLUSINVENTORY",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "beforeSave": True
        }
    ]
}
