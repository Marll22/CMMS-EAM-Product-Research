# ==============================================================================
# SCRIPT:          TMG_SNDWO_WORKORDER_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          WORKORDER (Enterprise Service InProcess)
# DESCRIPTION:     SendWorkOrder WORKORDER inbound processing:
#                  Merging of 3 WO inbound interfaces (PRIMAVERA, HIS-20,
#                  USER). Complex Primavera logic: validates WO exists,
#                  checks TMG_PROJECTTYPE, determines schedule type via
#                  TMG_WOUtil, handles ORG1-specific forced/refueling outage
#                  date logic, WBS=UNSCHED field removal. Uses ControlsCache
#                  for TMG_BT_SndWO/TMG_LIPRMVUNSCHDFLDPV. Depends on
#                  wave1_utilities tmg_wo_util.determine_sched_type().
#
# CONVERTED FROM:  tmg.iface.app.workorder.TMG_SndWO_WorkorderInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130724   X2GPARAS   MX 7.5 Upgrade: Integration naming standard rename.
#                        Merged all 3 wo inbound interfaces code into single class
# 20130909   X2GPARAS   Added SKIP_TRANSACTION in catch blocks
# 20130910   X2GPARAS   Removed checkValidate, sendResponse methods
# 20140218   X2GPARAS   ALM 1929: Update inbound WO interface to use
#                        TMG_TRIGGERSYSID replacing EXTERNALREFID
# 20140307   X2GPARAS   ALM 1404: EMR 183838-96478: Merge - specific MWOs
#                        excluded from update by Primavera
# 20141111   X2GPARAS   ALM 3531: Primavera to Maximo Schedule Dates failing
# 20141205   X2GPARAS   ALM 3531: Updated USER logic for exception handling
# 20151203   X2SCHOUD   ALM4513: Added logic to skip transaction
# 20151207   X2SCHOUD   ALM4513: Set data in Structure Data from WO mboset
# 20160111   X2SCHOUD   ALM4513: Added logic for Engineering and null outagetype
# 20160118   X2SCHOUD   ALM4513: Remove SchedTool check for ORG1
# 20160202   X2SCHOUD   ALM4763: Skip transaction if WO status is COMP
# 20160204   X2SCHOUD   Reverted changes done as per ALM4763
# 20160621   X2GPARAS   PPM 30837: Rename UpdateWorkOrder field
# 20160621   X2GPARAS   PPM 30869: P6>MX interface no update when COMP/FNACCEPT
# 20160711   X2GPARAS   PPM 31856: Modify PV/MX Interface to NULL Schedule Dates
# 20170125   X2CJCOUR   PPM 33339 - Add date/time field to response table
# 20170420   X2CJCOUR   PPM 33276 - EWP: Modify MX interfaces from P6
# 20180713   X2SCHOUD   PPM36539: Include use case for Project Type = PROJECT
# 20180718   X2SCHOUD   PPM36539: Added statement to update TMG_PROJID
# 20190320   X2CJCOUR   PPM38141 & 38238: Merge ExportWorkOrders and
#                        UpdateWorkorders into SendWorkorders
# 20190614   X2CJCOUR   ALM 5671: SendWorkOrder (MIF)
# 20190626   X2CJCOUR   ALM 5671: SendWorkOrder (MIF) - Remove unnecessary code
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
from psdi.iface.proc import ControlsCache
from psdi.server import MXServer
from psdi.util import MXApplicationException, MXException
from wave1_utilities.tmg_wo_util import determine_sched_type

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDWO_WORKORDER_INPROCESS"

# --- Constants ---
PRIMAVERA = "PRIMAVERA"


def process_external_data(data):
    # Main processing method. Processes inbound WO data from PRIMAVERA,
    # HIS-20, or USER interfaces. For PRIMAVERA: validates WO exists,
    # checks project type, determines schedule type, handles ORG1-specific
    # forced/refueling outage date logic, and WBS=UNSCHED field removal.
    #
    # Args:
    #   data: StructureData - the inbound structure data

    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".process_external_data()")

    s_trigger_sys_id = data.getCurrentDataAsString("TMG_TRIGGERSYSID")

    if logger.isDebugEnabled():
        logger.debug("tmg_triggersysid is :" + str(s_trigger_sys_id))

    # ------------------------------------------------------------------
    # Logic for Primavera
    # ------------------------------------------------------------------
    if s_trigger_sys_id == PRIMAVERA:
        site_mbo_set = None
        primavera_wo_mbo_set = None
        primavera_wo_parent_mbo_set = None

        try:
            project_type = data.getCurrentDataAsString("TMG_PROJECTTYPE")
            if logger.isDebugEnabled():
                logger.debug("TMG_PROJECTTYPE: = " + str(project_type))

            s_wo_num = data.getCurrentDataAsString("WONUM")
            if logger.isDebugEnabled():
                logger.debug("WONUM = " + str(s_wo_num))

            s_site_id = data.getCurrentDataAsString("SITEID")
            if logger.isDebugEnabled():
                logger.debug("SITEID = " + str(s_site_id))

            # Flag whether scheduled dates have been removed
            b_sched_dates_removed = False

            primavera_wo_mbo_set = MXServer.getMXServer().getMboSet(
                "WORKORDER", userInfo)
            primavera_wo_mbo_set.setQbeExactMatch(True)
            primavera_wo_mbo_set.setQbe("WONUM", s_wo_num)
            primavera_wo_mbo_set.setQbe("SITEID", s_site_id)
            primavera_wo_mbo_set.reset()

            current_wo = None

            # If no WO found, throw an error
            if primavera_wo_mbo_set.isEmpty():
                logger.error("WONUM " + str(s_wo_num)
                    + " rec not found *************")
                err_string1 = "The WORKORDER "
                error_params = [err_string1, s_wo_num]
                raise MXApplicationException("iface",
                    "doesnotexist_for_int", error_params)

            # Retrieve current WORKORDER field values
            current_wo = primavera_wo_mbo_set.getMbo(0)
            s_parent_wo = current_wo.getString("PARENT")
            s_pv_daily = current_wo.getString("TMG_PVDAILY")
            s_wo_class = current_wo.getString("WOCLASS")
            s_org_id = current_wo.getString("ORGID")
            s_wo_current_status = current_wo.getString("STATUS")
            s_forced_outage = current_wo.getString("TMG_FORCEDOUTAGE")
            s_refueling_outage = current_wo.getString("TMG_REFUELOUTAGE")

            if logger.isDebugEnabled():
                logger.debug("ORGID = " + str(s_org_id))

            # Set ORGID, TMG_OUTAGEID, TMG_UNITCOND, TMG_PROJID
            data.setCurrentData("ORGID", s_org_id)

            if not data.isInCurrentData("TMG_OUTAGEID"):
                data.setCurrentData("TMG_OUTAGEID",
                    current_wo.getString("TMG_OUTAGEID"))

            if not data.isInCurrentData("TMG_UNITCOND"):
                data.setCurrentData("TMG_UNITCOND",
                    current_wo.getString("TMG_UNITCOND"))

            if not data.isInCurrentData("TMG_PROJID"):
                data.setCurrentData("TMG_PROJID",
                    current_wo.getString("TMG_PROJID"))

            # If the project type is null, skip the transaction
            if project_type is None or len(project_type.strip()) == 0:
                raise MXApplicationException("iface", "SKIP_TRANSACTION")

            # Don't do the SchedTool check for ORG1 Engineering WOs
            if not s_org_id.equalsIgnoreCase("ORG1"):
                if not project_type.equalsIgnoreCase("ENGINEERING"):
                    # Skip the transaction in certain conditions
                    site_mbo_set = MXServer.getMXServer().getMboSet(
                        "SITE", userInfo)
                    site_mbo_set.setQbeExactMatch(True)
                    site_mbo_set.setQbe("SITEID", s_site_id)
                    site_mbo_set.setQbe("ORGID", s_org_id)
                    site_mbo_set.reset()

                    if not site_mbo_set.isEmpty():
                        daily_sched_tool = site_mbo_set.getMbo(0).getString(
                            "TMG_DAILYSCHEDTOOL")
                        outage_sched_tool = site_mbo_set.getMbo(0).getString(
                            "TMG_OUTAGESCHEDTOOL")

                        sched_type = determine_sched_type(data)

                        if sched_type.equalsIgnoreCase("DAILY"):
                            if project_type.equalsIgnoreCase("DAILY"):
                                if not daily_sched_tool.equalsIgnoreCase(
                                        PRIMAVERA):
                                    raise MXApplicationException("iface",
                                        "SKIP_TRANSACTION")
                            else:
                                raise MXApplicationException("iface",
                                    "SKIP_TRANSACTION")
                        elif sched_type.equalsIgnoreCase("OUTAGE"):
                            if project_type.equalsIgnoreCase("OUTAGE") \
                                    or project_type.equalsIgnoreCase("PROJECT"):
                                if not outage_sched_tool.equalsIgnoreCase(
                                        PRIMAVERA):
                                    raise MXApplicationException("iface",
                                        "SKIP_TRANSACTION")
                            else:
                                raise MXApplicationException("iface",
                                    "SKIP_TRANSACTION")

            if logger.isDebugEnabled():
                logger.debug("TMG_FORCEDOUTAGE = " + str(s_forced_outage))
                logger.debug("TMG_REFUELOUTAGE = " + str(s_refueling_outage))

            # Retrieve parent WO details for non-daily tasks
            if s_pv_daily == "N" and s_parent_wo != "" \
                    and s_wo_class == "ACTIVITY":

                parent_wo = None

                primavera_wo_parent_mbo_set = MXServer.getMXServer().getMboSet(
                    "WORKORDER", userInfo)
                primavera_wo_parent_mbo_set.setQbeExactMatch(True)
                primavera_wo_parent_mbo_set.setQbe("WONUM", s_parent_wo)
                primavera_wo_parent_mbo_set.setQbe("SITEID", s_site_id)
                primavera_wo_parent_mbo_set.reset()

                if not primavera_wo_parent_mbo_set.isEmpty():
                    parent_wo = primavera_wo_parent_mbo_set.getMbo(0)
                    s_forced_outage = parent_wo.getString("TMG_FORCEDOUTAGE")
                    if logger.isDebugEnabled():
                        logger.debug("TMG_FORCEDOUTAGE of Parent = "
                            + str(s_forced_outage))
                    s_refueling_outage = parent_wo.getString("TMG_REFUELOUTAGE")
                    if logger.isDebugEnabled():
                        logger.debug("TMG_REFUELOUTAGE of Parent= "
                            + str(s_refueling_outage))
                else:
                    err_string1 = "Parent WORKORDER " + str(s_parent_wo)
                    err_string2 = "WORKORDER table for Task " + str(s_wo_num)
                    error_params = [err_string1, err_string2]
                    raise MXApplicationException("mnet", "doesnotexist",
                        error_params)

            # ORG1-specific rules (nuclear plants)
            if s_org_id.equalsIgnoreCase("ORG1"):
                # Remove actual dates - never accepted for ORG1 from Primavera
                data.removeFromCurrentData("ACTSTART")
                data.removeFromCurrentData("ACTFINISH")

                if project_type is not None \
                        and len(project_type.strip()) > 0:

                    # If Forced Outage populated, only accept Sched Dates
                    # if Project Type is FORCED
                    if s_forced_outage is not None \
                            and len(s_forced_outage.strip()) > 0:
                        if not project_type.equalsIgnoreCase("FORCED"):
                            if logger.isDebugEnabled():
                                logger.debug("---- Skipping update of "
                                    + "SCHEDSTART and SCHEDFINISH 1 ")
                            b_sched_dates_removed = True
                    else:
                        # If only Refueling Outage populated, only accept
                        # Sched Dates if Project Type is REFUELING
                        if s_refueling_outage is not None \
                                and len(s_refueling_outage.strip()) > 0 \
                                and not project_type.equalsIgnoreCase(
                                    "REFUELING"):
                            if logger.isDebugEnabled():
                                logger.debug("---- Skipping update of "
                                    + "SCHEDSTART and SCHEDFINISH 2 ")
                            b_sched_dates_removed = True
                        # If no Refueling Outage, only accept Sched Dates
                        # if Project Type is DAILY
                        elif s_refueling_outage is None \
                                or len(s_refueling_outage.strip()) == 0:
                            if not project_type.equalsIgnoreCase("DAILY"):
                                if logger.isDebugEnabled():
                                    logger.debug("---- Skipping update of "
                                        + "SCHEDSTART and SCHEDFINISH 3 ")
                                b_sched_dates_removed = True

                    if b_sched_dates_removed:
                        data.removeFromCurrentData("SCHEDSTART")
                        data.removeFromCurrentData("SCHEDFINISH")

            # Make sure we don't put through null scheduled dates.
            # Added logic for TMG_WBS to remove Schedule dates when
            # TMG_WBS='UNSCHED'
            wbs = data.getCurrentDataAsString("TMG_WBS")
            if not b_sched_dates_removed:
                sched_start = data.getCurrentDataAsString("SCHEDSTART")
                if sched_start is None or len(sched_start.strip()) == 0:
                    if wbs is not None and len(wbs.strip()) > 0 \
                            and wbs != "UNSCHED":
                        data.removeFromCurrentData("SCHEDSTART")

                sched_finish = data.getCurrentDataAsString("SCHEDFINISH")
                if sched_finish is None or len(sched_finish.strip()) == 0:
                    if wbs is not None and len(wbs.strip()) > 0 \
                            and wbs != "UNSCHED":
                        data.removeFromCurrentData("SCHEDFINISH")

            # If TMG_WBS = UNSCHED, null the Schedule dates and remove
            # remaining fields from data record per iface control list
            if wbs is not None and len(wbs.strip()) > 0 \
                    and wbs == "UNSCHED":
                data.setCurrentDataNull("SCHEDSTART")
                data.setCurrentDataNull("SCHEDFINISH")

                unsched_fields_list = ControlsCache.getInstance() \
                    .getListControl("TMG_BT_SndWO", "TMG_LIPRMVUNSCHDFLDPV")
                for i in range(unsched_fields_list.size()):
                    field_name = str(unsched_fields_list.get(i))
                    if field_name is not None and len(field_name.strip()) > 0:
                        data.removeFromCurrentData(field_name)

            # If Primavera sends null ACTSTART/ACTFINISH, remove from
            # inbound data when ORGID is not ORG1
            if not s_org_id.equalsIgnoreCase("ORG1"):
                if s_wo_current_status.equalsIgnoreCase("INPRG") \
                        or s_wo_current_status.equalsIgnoreCase("WKCOMP") \
                        or s_wo_current_status.equalsIgnoreCase("COMP"):
                    act_start = data.getCurrentDataAsString("ACTSTART")
                    if act_start is None or len(act_start.strip()) == 0:
                        if current_wo.getDate("ACTSTART") is not None:
                            data.removeFromCurrentData("ACTSTART")

                if s_wo_current_status.equalsIgnoreCase("WKCOMP") \
                        or s_wo_current_status.equalsIgnoreCase("COMP"):
                    act_finish = data.getCurrentDataAsString("ACTFINISH")
                    if act_finish is None or len(act_finish.strip()) == 0:
                        if current_wo.getDate("ACTFINISH") is not None:
                            data.removeFromCurrentData("ACTFINISH")

            # If status not greater than PLANNED, ignore PERSONGROUP
            if s_wo_current_status.equalsIgnoreCase("WAPPR") \
                    or s_wo_current_status.equalsIgnoreCase("WPLAN") \
                    or s_wo_current_status.equalsIgnoreCase("WMATL") \
                    or s_wo_current_status.equalsIgnoreCase("PLANNED") \
                    or s_wo_current_status.equalsIgnoreCase("APPR"):
                if logger.isDebugEnabled():
                    logger.debug("---- Skipping update of PERSONGROUP")
                data.removeFromCurrentData("PERSONGROUP")

        finally:
            if primavera_wo_mbo_set is not None:
                primavera_wo_mbo_set.close()
            if primavera_wo_parent_mbo_set is not None:
                primavera_wo_parent_mbo_set.close()

    # Base stateful processing is handled by the framework after this script

    if logger.isDebugEnabled():
        logger.debug("Exiting " + class_name + ".process_external_data()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a StatefulMicSetIn InProcess script (processExternalData equivalent).
# Implicit variables available in Enterprise Service InProcess scripts:
#   irData      - StructureData for the inbound record (processExternalData)
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   mxTrans     - MXTransaction for the current processing
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # breakData is called before processing
    irData.breakData()

    # Phase 1: processExternalData - PRIMAVERA/HIS-20/USER WO validation
    process_external_data(irData)

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException raised - group = '"
            + error_group + "', key = '" + error_key + "'")
    raise

except MXException, me:
    if logger.isDebugEnabled():
        logger.debug(class_name + ".processExternalData() Error: " + str(me))
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error in InProcess execution: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting main execution (InProcess)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Enterprise Service
# 3. Name: SendWorkOrder (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData)
# 5. Object Structure: MXWOINTERFACE
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.workorder.TMG_SndWO_WorkorderInProcess
# which extended StatefulMicSetIn.
#
# The processExternalData logic handles PRIMAVERA, HIS-20, and USER WO
# inbound interfaces. For PRIMAVERA: validates WO exists, checks project
# type, determines schedule type, handles ORG1 forced/refueling outage
# date logic, WBS=UNSCHED field removal, null ACTSTART/ACTFINISH handling,
# and PERSONGROUP suppression for pre-PLANNED statuses.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDWO_WORKORDER_INPROCESS",
    "description": "SendWorkOrder WORKORDER inbound InProcess - PRIMAVERA/HIS-20/USER WO processing",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
