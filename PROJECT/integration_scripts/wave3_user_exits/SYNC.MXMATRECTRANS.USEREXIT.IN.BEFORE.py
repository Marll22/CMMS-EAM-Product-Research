# ==============================================================================
# SCRIPT:          TMG_SNDISSXFERS_MATRECTRANS_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          MATRECTRANS (Enterprise Channel UserExit)
# DESCRIPTION:     Sets the FROMBIN attribute from INVENTORY.BINNUM,
#                  sets the SITEID from POLINE.TOSITEID, and sets the
#                  TRANSDATE to the current system date.
#
# CONVERTED FROM:  tmg.iface.app.inventory.TMG_SndIssXfers_MatrectransUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20090409   X2CJCOUR   Created
# 20130620   X2KMOHAN   Updated MX 7.5 Upgrade and Rename
# 20130905   X2SCHOUD   Removed unnecessary else statements
# 20151005   X2GPARAS   ALM 4321: Correct SendIssuesTransfers class file names
# 20151005   X2GPARAS   ALM 3048: SendIssuesTransfers Code Review Cleanup items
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
from java.util import Date

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDISSXFERS_MATRECTRANS_USEREXIT"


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

poline_set = None
inventory_set = None

try:
    irData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": irData.breakData() completed")

    # --- Step 1: Retrieve POLINE.TOSITEID for SITEID ---
    po_num = irData.getCurrentDataAsString("PONUM")
    po_line_num = irData.getCurrentDataAsString("POLINENUM")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": PONUM = '" + str(po_num) + "'")
        logger.debug(class_name + ": POLINENUM = '" + str(po_line_num) + "'")

    poline_where = "ponum = '" + str(po_num) + "' and polinenum = '" + str(po_line_num) + "'"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": POLINE where clause = '" + poline_where + "'")

    poline_set = MXServer.getMXServer().getMboSet("POLINE", userInfo)
    poline_set.setWhere(poline_where)
    poline_control = poline_set.moveFirst()

    # Validate PONUM/POLINENUM combination
    if poline_set.isEmpty():
        if logger.isDebugEnabled():
            logger.debug(class_name + ": No record found to validate POLINE/POLINENUM combination")
            logger.debug(class_name + ": Throwing invalidPOInfo exception")
        po_info = [str(po_num), str(po_line_num)]
        raise MXApplicationException("iface", "invalidPOInfo", po_info)

    to_site_id = poline_control.getString("TOSITEID")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": PONUM = '" + str(poline_control.getString("PONUM")) + "'")
        logger.debug(class_name + ": POLINENUM = '" + str(poline_control.getString("POLINENUM")) + "'")
        logger.debug(class_name + ": TOSITEID = '" + str(to_site_id) + "'")

    irData.setCurrentData("SITEID", to_site_id)
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Set SITEID = '" + str(to_site_id) + "'")

    # --- Step 2: Retrieve INVENTORY.BINNUM for FROMBIN ---
    item_num = irData.getCurrentDataAsString("ITEMNUM")
    from_store_loc = irData.getCurrentDataAsString("FROMSTORELOC")
    from_site_id = irData.getCurrentDataAsString("FROMSITEID")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": ITEMNUM = '" + str(item_num) + "'")
        logger.debug(class_name + ": FROMSTORELOC = '" + str(from_store_loc) + "'")
        logger.debug(class_name + ": FROMSITEID = '" + str(from_site_id) + "'")

    inventory_where = "itemnum = '" + str(item_num) + "' and location = '" + str(from_store_loc) + "' and siteid = '" + str(from_site_id) + "'"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": INVENTORY where clause = '" + inventory_where + "'")

    inventory_set = MXServer.getMXServer().getMboSet("INVENTORY", userInfo)
    inventory_set.setWhere(inventory_where)
    inventory_control = inventory_set.moveFirst()

    # Validate ITEMNUM/FROMSTORELOC/FROMSITEID combination
    if inventory_set.isEmpty():
        if logger.isDebugEnabled():
            logger.debug(class_name + ": No record found to validate ITEMNUM/STORELOC/TOSITEID combination")
            logger.debug(class_name + ": Throwing invaliditem exception")
        inventory_set.close()
        inventory_set = None
        raise MXApplicationException("locations", "invaliditem")

    bin_num = inventory_control.getString("BINNUM")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": BINNUM = '" + str(bin_num) + "'")

    irData.setCurrentData("FROMBIN", bin_num)
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Set FROMBIN = '" + str(bin_num) + "'")

    # --- Step 3: Set TRANSDATE to current system date ---
    current_date = Date()
    irData.setCurrentData("TRANSDATE", current_date)
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Set TRANSDATE = '" + str(irData.getCurrentDataAsString("TRANSDATE")) + "'")

except MXApplicationException:
    raise
except Exception, e:
    logger.error(class_name + ": Error in setUserValueIn: " + str(e))
    raise
finally:
    if poline_set is not None:
        poline_set.close()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Closed poline_set")
    if inventory_set is not None:
        inventory_set.close()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Closed inventory_set")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDISSXFERS_MATRECTRANS_USEREXIT",
    "description": "Sets FROMBIN from INVENTORY.BINNUM, SITEID from POLINE.TOSITEID, and TRANSDATE",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
