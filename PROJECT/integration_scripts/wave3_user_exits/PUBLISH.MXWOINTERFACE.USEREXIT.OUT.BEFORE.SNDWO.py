# ==============================================================================
# SCRIPT:          TMG_SNDWO_WORKORDER_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          WORKORDER (Enterprise Channel UserExit)
# DESCRIPTION:     Send WO workorder user exit - populate status history,
#                  deep link, support types, approval date, trim attributes.
#                  Only processes WORKORDER/WOACTIVITY/PLUSPERMIT MBOs.
#                  For ORG1 org: builds TMG_DEEPLINK, TMG_STATUSHISTORY,
#                  TMG_APPROVALDATE, TMG_SUPPORTTYPES. Skips if status history
#                  is ",WAPPR,".
#
# CONVERTED FROM:  tmg.iface.app.workorder.TMG_SndWO_WorkorderUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 11102017   X2SCHOUD   PPM34560: Created the class.
# 11152017   X2SCHOUD   PPM34560: Changed the logic for TMG_STATUSHISTORY.
# 12012017   X2SCHOUD   PPM34560: Added logic to populate TMG_APPROVALDATE.
# 12082017   X2SCHOUD   PPM34560: Closed the MBOSets.
# 11012018   X2GPARAS   PPM37514 - Filter out WOs created before CMISDP
#                        PPM37551/37806 - PP to Maximo Replicated Work Order.
# 20190320   X2CJCOUR   PPM38141 & 38238 MIF: Update Merger
#                        ExportWorkOrders and UpdateWorkorders into
#                        SendWorkorders.
# 20190614   X2CJCOUR   ALM 5671: SendWorkOrder (MIF)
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
from psdi.util import MXApplicationException

from wave1_utilities.tmg_iface_util import build_deep_link
from wave1_utilities.tmg_iface_util import create_comma_delimited
from wave1_utilities.tmg_iface_util import evaluate_trimming_of_attr_values

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDWO_WORKORDER_USEREXIT"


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

wo_status_mbo_set = None
wo_status_appr_mbo_set = None
tmg_support_set = None

try:
    current_object = irData.getCurrentMbo()
    mbo_name = current_object.getName()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": MBO name = " + str(mbo_name))

    # Check only for WORKORDER/WOACTIVITY/PLUSPERMIT
    if mbo_name == "WORKORDER" or mbo_name == "WOACTIVITY" or mbo_name == "PLUSPERMIT":

        org_id = irData.getCurrentDataAsString("ORGID")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": ORGID = " + str(org_id))

        # ORG1-specific processing
        if org_id is not None and org_id.equalsIgnoreCase("ORG1"):
            if logger.isDebugEnabled():
                logger.debug(class_name + ": ORG1 org detected, processing ORG1-specific fields")

            # Populate TMG_DEEPLINK
            workorder_id = irData.getCurrentDataAsLong("WORKORDERID")
            deep_link = build_deep_link("pluswotr", workorder_id)
            irData.setCurrentData("TMG_DEEPLINK", deep_link)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_DEEPLINK = " + str(deep_link))

            # Populate TMG_STATUSHISTORY
            wo_status_mbo_set = irData.getCurrentMbo().getMboSet("WOSTATUS")

            sdt = SimpleDateFormat("yyyy-MM-dd HH:mm:ss")
            reqdate = sdt.format(irData.getCurrentMbo().getDate("STATUSDATE"))

            query = ("wonum='" + irData.getCurrentDataAsString("WONUM") + "' and siteid='"
                     + irData.getCurrentDataAsString("SITEID") + "' and changedate<=to_date('"
                     + reqdate + "','YYYY-MM-DD HH24:MI:SS')"
                     + "and wostatusid=(select min(b.wostatusid) "
                     + "from maximo.wostatus b where"
                     + " b.wonum=wostatus.wonum and b.siteid=wostatus.siteid "
                     + "and b.status=wostatus.status and b.changedate<to_date('"
                     + reqdate + "','YYYY-MM-DD HH24:MI:SS'))")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": WOSTATUS query = " + query)

            wo_status_mbo_set.setWhere(query)
            wo_status_mbo_set.reset()

            status_list = None

            if not wo_status_mbo_set.isEmpty():
                status_list = create_comma_delimited(wo_status_mbo_set, "STATUS", 1000)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": status_list = " + str(status_list))

            current_status = irData.getCurrentData("STATUS")

            if status_list is not None and not status_list.equalsIgnoreCase(""):
                irData.setCurrentData("TMG_STATUSHISTORY", status_list + current_status + ",")
            else:
                irData.setCurrentData("TMG_STATUSHISTORY", "," + current_status + ",")

            status_history = irData.getCurrentDataAsString("TMG_STATUSHISTORY")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_STATUSHISTORY = " + str(status_history))

            # Skip transaction if status history is ",WAPPR,"
            if status_history is not None and status_history.equalsIgnoreCase(",WAPPR,"):
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Skipping transaction as TMG_STATUSHISTORY equals ',WAPPR,'")
                raise MXApplicationException("iface", "SKIP_TRANSACTION")

            # Populate TMG_APPROVALDATE
            wo_status_appr_mbo_set = irData.getCurrentMbo().getMboSet("TMG_APPROVEDWOSTATUS")

            if not wo_status_appr_mbo_set.isEmpty():
                change_date = wo_status_appr_mbo_set.getMbo(0).getDate("CHANGEDATE")
                irData.setCurrentData("TMG_APPROVALDATE", change_date)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_APPROVALDATE = " + str(change_date))
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": No TMG_APPROVEDWOSTATUS records found")

            # Populate TMG_SUPPORTTYPES (only if not PERMIT)
            wo_class = current_object.getString("WOCLASS")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": WOCLASS = " + str(wo_class))

            if wo_class != "PERMIT":
                tmg_support_set = current_object.getMboSet("TMG_WO_SUPPORT")

                if not tmg_support_set.isEmpty():
                    tmg_support_types = create_comma_delimited(tmg_support_set, "TMG_SUPPORTTYPE", 1000)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": TMG_SUPPORTTYPES = " + str(tmg_support_types))
                    irData.setCurrentData("TMG_SUPPORTTYPES", tmg_support_types)
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": TMG_WO_SUPPORT MboSet is empty")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": WOCLASS is PERMIT, skipping TMG_SUPPORTTYPES")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": ORGID is not ORG1, skipping ORG1-specific fields")

        # Trim attribute values (for all orgs)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Calling evaluate_trimming_of_attr_values()")

        evaluate_trimming_of_attr_values(extSystem, irData, userInfo, True)

    else:
        # Skip transaction for non-WORKORDER/WOACTIVITY/PLUSPERMIT
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Skipping transaction as mbo is not WORKORDER/WOACTIVITY/PLUSPERMIT")
        raise MXApplicationException("iface", "SKIP_TRANSACTION")

finally:
    if wo_status_mbo_set is not None:
        wo_status_mbo_set.clear()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Cleared wo_status_mbo_set")
    if wo_status_appr_mbo_set is not None:
        wo_status_appr_mbo_set.clear()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Cleared wo_status_appr_mbo_set")
    if tmg_support_set is not None:
        tmg_support_set.clear()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Cleared tmg_support_set")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDWO_WORKORDER_USEREXIT",
    "description": "Send WO user exit - status history, deep link, support types, approval date, attribute trimming",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
