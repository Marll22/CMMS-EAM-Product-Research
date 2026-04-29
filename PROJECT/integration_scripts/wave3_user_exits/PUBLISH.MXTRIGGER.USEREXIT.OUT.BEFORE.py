# ==============================================================================
# SCRIPT:          TMG_TRIGGER_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          Generic (Enterprise Channel UserExit)
# DESCRIPTION:     Generic class to export transaction to primary publish
#                  channel and skip current. Calls tmg_iface_util
#                  trigger_export_to_primary_pub_ch and always throws
#                  SKIP_TRANSACTION at the end.
#
# CONVERTED FROM:  tmg.iface.util.TMG_TriggerUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20170406   X2SCHOUD   PPM32793: Created the class.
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
from psdi.util import MXApplicationException
from wave1_utilities.tmg_iface_util import trigger_export_to_primary_pub_ch

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_TRIGGER_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available:
#   irData    - StructureData for the outbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the interface/publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

successful_export = False
irData.breakData()

if logger.isDebugEnabled():
    logger.debug(class_name + ": Calling trigger_export_to_primary_pub_ch()")
    logger.debug(class_name + ": extSystem = " + str(extSystem))
    logger.debug(class_name + ": ifaceName = " + str(ifaceName))

successful_export = trigger_export_to_primary_pub_ch(extSystem, ifaceName, irData, userInfo)

if successful_export:
    if logger.isDebugEnabled():
        record_id = irData.getCurrentMbo().getRecordIdentifer()
        logger.debug(class_name + ": Successfully triggered export from parent "
                     + "publish channel for source publish channel '"
                     + str(ifaceName) + "'. Record identifier: '"
                     + str(record_id) + "'.")
else:
    record_id = irData.getCurrentMbo().getRecordIdentifer()
    logger.error(class_name + ": Failed to trigger export from parent publish "
                 + "channel for source publish channel '"
                 + str(ifaceName) + "'. Record identifier: '"
                 + str(record_id) + "'.")
    raise MXApplicationException("iface", "UNKNOWN_IFACE_EXCEPTION")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut, throwing SKIP_TRANSACTION")

# Always skip the current transaction
raise MXApplicationException("iface", "SKIP_TRANSACTION")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_TRIGGER_USEREXIT",
    "description": "Generic trigger export to primary publish channel and skip current transaction",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
