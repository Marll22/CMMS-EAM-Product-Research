# ==============================================================================
# SCRIPT:          TMG_SNDINVBAL_INVBALANCES_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          INVBALANCES (Enterprise Channel UserExit)
# DESCRIPTION:     Retrieve the primary binnum for the itemnum being passed in
#                  from INVENTORY.BINNUM. This retrieved binnum is then assigned
#                  to INVBALANCES.BINNUM. Also fixes CURBAL field issue.
#
# CONVERTED FROM:  tmg.iface.app.invbalances.TMG_SndInvBal_InvbalancesUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130425   X2GPARAS   ES Maximo 7.5 Baseline
# 20130425   X2GPARAS   MX 7.5 Upgrade and Integration naming standard rename.
#                        Removed the setUserValueOut() method and added the IR
#                        breakdata method and removed if debug statements
# 20170703   X2GPARAS   PPM33881 - Correct class name for SendInventoryBalance
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util import MXApplicationException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDINVBAL_INVBALANCES_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn equivalent).
# Implicit variables available in Enterprise Channel User Exit scripts:
#   irData    - StructureData for the inbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

inventory_set = None
inv_bal_set = None

try:
    irData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": irData.breakData() completed")

    item_num = irData.getCurrentDataAsString("ITEMNUM")
    location = irData.getCurrentDataAsString("LOCATION")
    site_id = irData.getCurrentDataAsString("SITEID")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": ITEMNUM = '" + str(item_num) + "'")
        logger.debug(class_name + ": LOCATION = '" + str(location) + "'")
        logger.debug(class_name + ": SITEID = '" + str(site_id) + "'")

    try:
        # Create where clause to retrieve the primary binnum from INVENTORY
        inventory_where = "itemnum = '" + str(item_num) + "' and location = '" + str(location) + "' and siteid = '" + str(site_id) + "'"
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Inventory where clause = '" + inventory_where + "'")

        inventory_set = MXServer.getMXServer().getMboSet("INVENTORY", userInfo)
        inventory_set.setWhere(inventory_where)
        inventory_control = inventory_set.moveFirst()

        inventory_bin_num = inventory_control.getString("BINNUM")
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Retrieved INVENTORY.BINNUM = '" + str(inventory_bin_num) + "'")

        # Set INVBALANCES.BINNUM to the primary bin
        irData.setCurrentData("BINNUM", inventory_bin_num)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Set BINNUM = '" + str(inventory_bin_num) + "' on irData")

        inventory_set.close()
        inventory_set = None

        # Fix to CURBAL field issue - query INVBALANCES for existing record
        inv_bal_where = "itemnum = '" + str(item_num) + "' and location = '" + str(location) + "' and binnum = '" + str(inventory_bin_num) + "'"
        if logger.isDebugEnabled():
            logger.debug(class_name + ": INVBALANCES where clause = '" + inv_bal_where + "'")

        inv_bal_set = MXServer.getMXServer().getMboSet("INVBALANCES", userInfo)
        inv_bal_set.setWhere(inv_bal_where)
        inv_bal = inv_bal_set.moveFirst()

        if inv_bal is not None:
            cur_bal = inv_bal.getInt("CURBAL")
            irData.setCurrentData("CURBAL", cur_bal)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Set CURBAL = " + str(cur_bal) + " from existing INVBALANCES record")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": No existing INVBALANCES record found for CURBAL fix")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": setUserValueIn completed successfully")

    except MXApplicationException, mxe:
        error_params = [irData.getCurrentDataAsString("ITEMNUM"), irData.getCurrentDataAsString("LOCATION")]
        if logger.isDebugEnabled():
            logger.debug(class_name + ": MXApplicationException caught - ITEMNUM='" + str(error_params[0]) + "', LOCATION='" + str(error_params[1]) + "'")
        logger.error(class_name + ": Inventory not found for ITEMNUM/LOCATION combination")
        raise MXApplicationException("workorder", "InventoryNotFound", error_params)

except MXApplicationException:
    raise
except Exception, e:
    logger.error(class_name + ": Error in setUserValueIn: " + str(e))
    raise
finally:
    if inventory_set is not None:
        inventory_set.close()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Closed inventory_set in finally")
    if inv_bal_set is not None:
        inv_bal_set.close()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Closed inv_bal_set in finally")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDINVBAL_INVBALANCES_USEREXIT",
    "description": "Retrieve primary binnum from INVENTORY and assign to INVBALANCES.BINNUM, fix CURBAL",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
