# ==============================================================================
# SCRIPT:          TMG_IMPCLRNCS_SCCLEARANCE_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          TMG_CLEARANCE (Enterprise Channel UserExit)
# DESCRIPTION:     Set value of TMG_WONUM for clearance imports, handling
#                  legacy work order numbers. If ISLEGACYWONUM is "1", query
#                  WORKORDER by TMG_LEGACYWONUM to get actual WONUM.
#
# CONVERTED FROM:  tmg.iface.app.tmg_clearance.TMG_ImpClrncs_SCClearanceUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20100730   X2CMMAHA   TR019526 - Updated to close open MboSetRemote objects
#                        and improve standards compliance
# 20130411   X2SGJAYE   MX 7.5 Upgrade: Changed class name, changed class
#                        location, and moved source code to new PVCS project;
#                        Updated during Reconciliation of Java. Included
#                        erData.breakData() statement.
# 20190516   X2AKATUK   MX7.6.1 Upgrade ALM:5621 Resolved build errors.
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
class_name = "TMG_IMPCLRNCS_SCCLEARANCE_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn equivalent).
# Implicit variables available:
#   irData    - StructureData for the inbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

irData.breakData()

tmg_clearance_num = irData.getCurrentDataAsString("TMG_CLEARANCENUM")
tmg_is_legacy_wonum = irData.getCurrentDataAsString("ISLEGACYWONUM")
tmg_wonum = irData.getCurrentDataAsString("TMG_WONUM")

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_CLEARANCENUM = " + str(tmg_clearance_num))
    logger.debug(class_name + ": ISLEGACYWONUM = " + str(tmg_is_legacy_wonum))
    logger.debug(class_name + ": TMG_WONUM = " + str(tmg_wonum))

# If dealing with a legacy workorder, query for the actual WONUM
if tmg_is_legacy_wonum is not None and tmg_is_legacy_wonum.equalsIgnoreCase("1"):
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Legacy WONUM detected, querying WORKORDER for actual WONUM")

    mbo_set_legacy = None

    try:
        mbo_set_legacy = MXServer.getMXServer().getMboSet("WORKORDER", userInfo)
        mbo_set_legacy.setQbeExactMatch(True)
        mbo_set_legacy.setQbe("TMG_LEGACYWONUM", tmg_wonum)
        mbo_set_legacy.reset()

        if not mbo_set_legacy.isEmpty():
            mbo_set_legacy.moveFirst()
            tmg_wonum = mbo_set_legacy.getString("WONUM")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": WONUM found via TMG_LEGACYWONUM, matching Maximo WONUM = " + str(tmg_wonum))

            # Set the actual WONUM on the inbound data
            irData.setCurrentData("TMG_WONUM", tmg_wonum)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": Set TMG_WONUM = " + str(tmg_wonum))
        else:
            logger.error(class_name + ": A workorder with TMG_LEGACYWONUM " + str(tmg_wonum) + " could not be found.")
            raise MXApplicationException("iface", "tmg_nolegacywonum")

    finally:
        if mbo_set_legacy is not None:
            mbo_set_legacy.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed WORKORDER MboSet")
else:
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Not a legacy WONUM, no lookup required")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_IMPCLRNCS_SCCLEARANCE_USEREXIT",
    "description": "Set TMG_WONUM for clearance imports handling legacy work order numbers",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
