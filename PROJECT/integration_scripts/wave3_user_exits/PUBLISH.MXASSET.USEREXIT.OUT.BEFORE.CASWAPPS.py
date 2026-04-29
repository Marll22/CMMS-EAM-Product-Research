# ==============================================================================
# SCRIPT:          TMG_SNDASSET_SCCASWAPPS_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          TMG_CASWAPPS (Enterprise Channel UserExit)
# DESCRIPTION:     Trigger asset event when TMG_CASWAPPS object changes.
#                  Exports asset data via MicServiceRemote and throws
#                  SKIP_TRANSACTION to skip the current transaction.
#
# CONVERTED FROM:  tmg.iface.app.tmg_caswapps.TMG_SndAsset_SCCaswappsUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20151211   X2GPARAS   Created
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
class_name = "TMG_SNDASSET_SCCASWAPPS_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available:
#   irData    - StructureData for the outbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

irData.breakData()

ext_sys_name = "TMG_BT_SndAsset"
iface_name = "TMG_PC_MXASSET"

assetnum = irData.getCurrentDataAsString("TMG_ASSETNUM")
siteid = irData.getCurrentDataAsString("TMG_SITEID")

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_ASSETNUM = " + str(assetnum))
    logger.debug(class_name + ": TMG_SITEID = " + str(siteid))
    logger.debug(class_name + ": ext_sys_name = " + ext_sys_name)
    logger.debug(class_name + ": iface_name = " + iface_name)

where_clause = "ASSETNUM='" + str(assetnum) + "' and SITEID='" + str(siteid) + "'"

if logger.isDebugEnabled():
    logger.debug(class_name + ": where_clause = " + where_clause)

mic_service = MXServer.getMXServer().lookup("MIC")
mic_service.exportData(iface_name, ext_sys_name, where_clause, userInfo, 1)

if logger.isDebugEnabled():
    logger.debug(class_name + ": exportData completed successfully")
    logger.debug(class_name + ": Throwing SKIP_TRANSACTION to skip current transaction")

# Skip the current transaction after triggering the asset export
raise MXApplicationException("iface", "SKIP_TRANSACTION")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDASSET_SCCASWAPPS_USEREXIT",
    "description": "Trigger asset event when TMG_CASWAPPS changes - export via MicService and skip transaction",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
