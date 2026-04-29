# ==============================================================================
# SCRIPT:          TMG_ITMINV_ITEMORGINFO_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          ITEMORGINFO (Publish Channel UserExit)
# DESCRIPTION:     Captures the event from TMG_PC_MXITEMORGINFOTRG publish
#                  channel and triggers the transaction from TMG_PC_MXITEM
#                  publish channel. Always throws SKIP_TRANSACTION after
#                  triggering the export.
#
# CONVERTED FROM:  tmg.iface.app.item.TMG_ItmInv_ItemOrgInfoUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20161205   X2SCHOUD   New Class.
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
from psdi.iface.mic import MicServiceRemote
from psdi.server import MXServer
from psdi.util import MXApplicationException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_ITMINV_ITEMORGINFO_USEREXIT"

# --- Export Configuration ---
EXT_SYS = "TMG_BT_ItmInv"
PUB_CHANNEL = "TMG_PC_MXITEM"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData    - StructureData for the external (outbound) record
#   irData    - StructureData for the internal record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

try:
    erData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": erData.breakData() completed")

    item_num = erData.getCurrentDataAsString("ITEMNUM")
    item_set_id = erData.getCurrentDataAsString("ITEMSETID")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": ITEMNUM = '" + str(item_num) + "'")
        logger.debug(class_name + ": ITEMSETID = '" + str(item_set_id) + "'")

    where_clause = "ITEMNUM = '" + str(item_num) + "' and ITEMSETID = '" + str(item_set_id) + "'"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Export where clause = '" + where_clause + "'")
        logger.debug(class_name + ": Triggering exportData on channel '" + PUB_CHANNEL + "' for extSys '" + EXT_SYS + "'")

    mic_service = MXServer.getMXServer().lookup("MIC")
    mic_service.exportData(PUB_CHANNEL, EXT_SYS, where_clause, userInfo, 1)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": exportData completed successfully")
        logger.debug(class_name + ": Throwing SKIP_TRANSACTION to skip original channel")

    # Skip the original transaction after triggering the export
    raise MXApplicationException("iface", "SKIP_TRANSACTION")

except MXApplicationException:
    raise
except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

# Note: Code below SKIP_TRANSACTION will never execute, but included for completeness
if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_ITMINV_ITEMORGINFO_USEREXIT",
    "description": "Captures event from TMG_PC_MXITEMORGINFOTRG and triggers TMG_PC_MXITEM export, then skips transaction",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
