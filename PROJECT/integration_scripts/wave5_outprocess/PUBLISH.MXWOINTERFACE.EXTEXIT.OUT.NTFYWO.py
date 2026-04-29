# ==============================================================================
# SCRIPT:          PUBLISH.MXWOINTERFACE.EXTEXIT.OUT.NTFYWO
# LP:              N/A (Name-based integration binding)
# OBJECT:          WORKORDER (OutProcess)
# DESCRIPTION:     Allow WAPPR status to be processed if status was ever in a
#                  higher status (APPR, etc). Otherwise record is SKIPPED.
#                  Checks WORKORDER, WOACTIVITY, and PLUSPERMIT MBOs on the
#                  primary table. Uses ControlsCache TMG_BT_NtfyWO/TMG_LSNDGTSTATUS
#                  and queries WOSTATUS table with date-based query to find
#                  historical status records beyond WAPPR.
#
# CONVERTED FROM:  tmg.iface.app.workorder.TMG_NtfyWO_WorkorderOutProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20170410   X2SCHOUD   PPM32793: Created the class.
# 20170417   X2SCHOUD   PPM32793: Improved exception handling and performance.
# 20181031   X2AKATUK   PPM37785: WAPPR Task Work Orders do not trigger NtfyWO
#                        Transactions.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from java.text import SimpleDateFormat
from psdi.iface.mic import MicUtil
from psdi.iface.mos import MosConstants
from psdi.iface.proc import ControlsCache
from psdi.server import MXServer
from psdi.util import MXApplicationException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "PUBLISH.MXWOINTERFACE.EXTEXIT.OUT.NTFYWO"


def check_business_rules(wo_mbo, mos_det_info, ovrd_col_value_map):
    # Determines whether an outbound work order record should be PROCESSED
    # or SKIPPED based on the current status and status history.
    #
    # Logic:
    #   1. Only applies to the primary table in the object structure.
    #   2. Only applies to WORKORDER, WOACTIVITY, and PLUSPERMIT MBOs.
    #   3. If current status is WAPPR:
    #      a. Checks ControlsCache TMG_BT_NtfyWO/TMG_LSNDGTSTATUS exists.
    #      b. Queries WOSTATUS for historical records prior to current
    #         status date with de-duplicated earliest wostatusid per status.
    #      c. If any non-WAPPR status found in the control list -> PROCESS.
    #      d. Otherwise -> SKIP.
    #   4. All other statuses -> PROCESS.
    #
    # Args:
    #   wo_mbo: MboRemote - the current work order MBO being evaluated
    #   mos_det_info: MosDetailInfo - object structure detail metadata
    #   ovrd_col_value_map: Map - override column value map
    #
    # Returns:
    #   int - MosConstants.PROCESS or MosConstants.SKIP

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules()")
        logger.debug(class_name + ": Processing MBO name = " + str(wo_mbo.getName()))

    wo_status_mbo_set = None

    try:
        if mos_det_info.isPrimaryTable():
            # Check only for WORKORDER/TASK/PERMIT
            mbo_name = wo_mbo.getName()
            if mbo_name == "WORKORDER" or mbo_name == "WOACTIVITY" or mbo_name == "PLUSPERMIT":
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Inside MBO comparison to WORKORDER/WOACTIVITY/PLUSPERMIT")

                curr_wo_status = wo_mbo.getString("STATUS")

                if curr_wo_status is not None and curr_wo_status.equalsIgnoreCase("WAPPR"):

                    if ControlsCache.getInstance().isControlExists("TMG_BT_NtfyWO", "TMG_LSNDGTSTATUS"):
                        wo_status_list_control = ControlsCache.getInstance().getListControl(
                            "TMG_BT_NtfyWO", "TMG_LSNDGTSTATUS")

                        if not wo_status_list_control.isEmpty():
                            # If Work Order is currently in WAPPR status and
                            # has been in a higher status earlier, then allow
                            # the Work Order transaction. Otherwise skip.
                            wo_status_mbo_set = MXServer.getMXServer().getMboSet(
                                "WOSTATUS", userInfo)

                            sdt = SimpleDateFormat("yyyy-MM-dd HH:mm:ss")
                            reqdate = sdt.format(wo_mbo.getDate("STATUSDATE"))

                            query = ("wonum='" + wo_mbo.getString("WONUM")
                                + "' and siteid='" + wo_mbo.getString("SITEID")
                                + "' and changedate<=to_date('" + reqdate
                                + "','YYYY-MM-DD HH24:MI:SS')"
                                + "and wostatusid=(select min(b.wostatusid) "
                                + "from maximo.wostatus b where"
                                + " b.wonum=wostatus.wonum and b.siteid=wostatus.siteid "
                                + "and b.status=wostatus.status and b.changedate<to_date('"
                                + reqdate + "','YYYY-MM-DD HH24:MI:SS'))")

                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": WOSTATUS query = " + query)

                            wo_status_mbo_set.setWhere(query)
                            wo_status_mbo_set.reset()

                            i = 0
                            wo_status_mbo = wo_status_mbo_set.getMbo(i)
                            while wo_status_mbo is not None:
                                wo_status = wo_status_mbo.getString("STATUS")
                                if wo_status != "WAPPR":
                                    if wo_status_list_control.contains(wo_status):
                                        if logger.isDebugEnabled():
                                            logger.debug(class_name
                                                + ": Found valid prior status '"
                                                + str(wo_status)
                                                + "' - returning PROCESS")
                                        return MosConstants.PROCESS
                                i = i + 1
                                wo_status_mbo = wo_status_mbo_set.getMbo(i)

                        else:
                            logger.error(class_name
                                + ": There are no values in the List"
                                + " Iface Control 'TMG_LSNDGTSTATUS'.")
                            raise MXApplicationException("iface", "UNKNOWN_IFACE_EXCEPTION")

                    else:
                        logger.error(class_name
                            + ": The List Iface Control 'TMG_LSNDGTSTATUS' "
                            + "does not exist or is not associated to the TMG_BT_NtfyWO "
                            + "integration.")
                        raise MXApplicationException("iface", "UNKNOWN_IFACE_EXCEPTION")

                    # If Work Order is currently in WAPPR status and it is
                    # the only status it has ever been in, then skip.
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Skipping the NotifyWO transaction: "
                            + str(wo_mbo.getRecordIdentifer()))
                    return MosConstants.SKIP

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Leaving check_business_rules()")
        return MosConstants.PROCESS

    finally:
        if wo_status_mbo_set is not None:
            wo_status_mbo_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": WOSTATUS MboSet closed in finally block")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an OutProcess script (MicSetOut.checkBusinessRules equivalent).
# Implicit variables available in Publish Channel OutProcess scripts:
#   mbo              - MboRemote for the current record being published
#   mosDetInfo       - MosDetailInfo with object structure metadata
#   ovrdColValueMap  - Map of override column values (may be None)
#   userInfo         - UserInfo for the current integration context
#
# Return value is set via the implicit 'responsedata' variable:
#   MosConstants.PROCESS = process this record
#   MosConstants.SKIP    = skip this record
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (checkBusinessRules)")

try:
    result = check_business_rules(mbo, mosDetInfo, ovrdColValueMap)

    if logger.isDebugEnabled():
        if result == MosConstants.SKIP:
            logger.debug(class_name + ": Final decision = SKIP")
        else:
            logger.debug(class_name + ": Final decision = PROCESS")

    # Set the return value for the integration framework
    responsedata = result

except MXApplicationException, e:
    logger.error(class_name + ": MXApplicationException in checkBusinessRules: " + str(e))
    raise
except Exception, e:
    logger.error(class_name + ": Error in checkBusinessRules: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting main execution (checkBusinessRules)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Publish Channel
# 3. Name: [Select the NtfyWO / MXWOINTERFACE Publish Channel]
# 4. Processing Point: OutProcess (checkBusinessRules)
# 5. Script Language: Python
# 6. Paste this script
#
# NOTE: This script replaces the Java class TMG_NtfyWO_WorkorderOutProcess
# which extended MicSetOut. It checks WAPPR work orders against WOSTATUS
# history using a date-based query and ControlsCache TMG_BT_NtfyWO/TMG_LSNDGTSTATUS
# to determine if the WO was ever in a higher status. If so, PROCESS; if not, SKIP.
#
# IMPORTANT: This script uses the implicit 'userInfo' variable which is
# available in integration script context for MXServer.getMboSet() calls.
# ==============================================================================
scriptConfig = {
    "autoscript": "PUBLISH.MXWOINTERFACE.EXTEXIT.OUT.NTFYWO",
    "description": "OutProcess: Skip WAPPR work orders never in a higher status (NtfyWO)",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
