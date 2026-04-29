# ==============================================================================
# SCRIPT:          TMG_NTFYWO_WORKORDER_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          WORKORDER (Enterprise Channel UserExit)
# DESCRIPTION:     UserExit for WorkorderSync between Maximo and Primavera.
#                  Handles:
#                  1) Task relationships (implicit and explicit PLUSVLOGIC)
#                  2) TMG_SCAFINSUL records from LOCOPER data (ORG1 org)
#                  3) TMG_STATUSHISTORY from WOSTATUS with date filtering
#                  4) TMG_EOOSLIST, TMG_KEYWORDLIST (KEYWORD+SCG+ORG1)
#                  5) TMG_SCHEDTYPE via tmg_wo_util.determine_sched_type()
#                  6) TMG_SIIDS via special indicator locations
#                  7) TMG_RELATEDRECWONUMS from related WOs/permits
#                  8) Attribute trimming via tmg_iface_util
#                  9) WO field update checking and task export
#
# CONVERTED FROM:  tmg.iface.app.workorder.TMG_NtfyWO_WorkorderUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20081110   X2MAN      Created
# 20100318   X2WDING    TR16100 - Maximo to Primavera WorkorderSync rewriting
# 20120322   X2CJCOUR   CC4597804-1 - ORG1 TMG_SCAFINSUL record creation
# 20120407   X2CJCOUR   CC4597804-1 - Only create when values populated
# 20120605   X2CJCOUR   CC4991811-1 Byte Length Trim of WORKORDER fields
# 20120612   X2AKATUK   CC5141434-1: Removed setting owner field value
# 20121128   X2GPARAS   Remedy task 152230-45424 - Special Indicators
# 20130829   X2GPARAS   MX 7.5 Upgrade: Changed file name, Added Breakdata
# 20131009   X2GPARAS   Combined WOCommentUserExit code
# 20140820   X2GPARAS   ALM 3164: Unable to issue item against APPR WO
# 20140825   X2GPARAS   ALM 3181: Issues and Transfers
# 20150409   X2GPARAS   ALM 3975: MX to P6 sends multiple Wo Def Type values
# 20150728   X2GPARAS   ALM-4224 - Interface Requirements for Permits
# 20150728   X2GPARAS   ALM-4201 - Restricted supplier access
# 20151015   X2SCHOUD   ALM4171: evaluateTrimmingOfAttrValues
# 20151124   X2SCHOUD   ALM4631: TMG_STATUSHISTORY and TMG_SCHEDTYPE
# 20151209   X2SCHOUD   ALM4631: Null check in method
# 20160114   X2SCHOUD   ALM4631: Check for YORN fields for tasks
# 20160116   X2SCHOUD   ALM4631: Moved method to populate TMG_SCHEDTYPE
# 20160408   X2GPARAS   PPM30812/PPM30726: Comma-delimited and NPE fix
# 20160418   X2SCHOUD   PPM31258: Changed evaluateTrimmingOfAttrValues signature
# 20160707   X2SCHOUD   PPM32030: Removed TMG_MSGDATETIME
# 20160727   X2SCHOUD   PPM32191: Changed TMG_RELATEDRECWONUMS logic
# 20161020   X2SCHOUD   PPM32136_32341_32629: Removed TMG_SCAFINSUL reference
# 20170410   X2SCHOUD   PPM32793: Redesigned the class
# 20170418   X2SCHOUD   PPM32793: Made some changes
# 20170419   X2SCHOUD   PPM32793: Made some changes
# 20170420   X2SCHOUD   PPM32793: Made some changes
# 20171115   X2CJCOUR   PPM34497: Ensure current STATUS in TMG_STATUSHISTORY
# 20180418   X2CJCOUR   PPM34317: Populate TMG_KEYWORDLIST for parent and task
# 20180502   X2CJCOUR   PPM34522: TMG_KEYWORDLIST with KEYWORD+SCG+ORG1
# 20181031   X2AKATUK   PPM37785: WAPPR Task WOs do not trigger NtfyWO
# 20240325   X2VTHAKK   AG-B-58804: Address axis.jar references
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
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

from wave1_utilities.tmg_iface_util import create_comma_delimited
from wave1_utilities.tmg_iface_util import evaluate_trimming_of_attr_values
from wave1_utilities.tmg_iface_util import export_data
from wave1_utilities.tmg_wo_util import determine_sched_type

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_NTFYWO_WORKORDER_USEREXIT"


def set_implicit_relationships(data, org_id, site_id):
    # Sets "implicit" relationships between tasks. These relationships are
    # calculated here and attached to data as PLUSVLOGIC mbos.
    #
    # Args:
    #   data: StructureData (irData) - the outbound record data
    #   org_id: String - organization ID
    #   site_id: String - site ID
    #
    # Returns:
    #   StructureData - modified data with PLUSVLOGIC children

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_implicit_relationships()")

    mbo_set_rmt = None
    mbo_set_loe = None

    try:
        # If the task does not have WOSEQUENCE, add dummy value
        wo_seq = data.getCurrentDataAsString("WOSEQUENCE")
        if wo_seq is None:
            wo_seq = "9999999"

        if logger.isDebugEnabled():
            logger.debug(class_name + ": WOSEQUENCE = " + str(wo_seq))

        # Find predecessor siblings for the current task
        wo_seq_clause = ""
        if wo_seq == "9999999":
            wo_seq_clause = "or ( wosequence is null and taskid<:5 )"

        sqlf = SqlFormat(userInfo,
            "ISTASK=1 AND PARENT =:1 AND ORGID=:2 AND SITEID=:3 AND "
            + "(WOSEQUENCE<:4 or (WOSEQUENCE=:4 and taskid<:5 )"
            + wo_seq_clause + ")")
        sqlf.setObject(1, "WorkOrder", "PARENT", str(data.getCurrentDataAsString("PARENT")))
        sqlf.setObject(2, "WorkOrder", "ORGID", org_id)
        sqlf.setObject(3, "WorkOrder", "SITEID", site_id)
        sqlf.setObject(4, "WorkOrder", "WOSEQUENCE", wo_seq)
        sqlf.setObject(5, "WorkOrder", "TASKID", str(data.getCurrentDataAsString("TASKID")))

        from psdi.server import MXServer
        mbo_set_rmt = MXServer.getMXServer().getMboSet("WORKORDER", userInfo)
        mbo_set_rmt.setWhere(sqlf.format())
        mbo_set_rmt.setOrderBy("WOSEQUENCE, TASKID")
        mbo_set_rmt.reset()

        # Check for predecessor siblings
        b_empty = mbo_set_rmt.isEmpty()
        b_add_fs = False
        predecessor_count = 0
        predecessor_wo = ""

        if not b_empty:
            mbo_set_rmt.moveLast()
            predecessor_count = mbo_set_rmt.getSize()
            predecessor_wo = mbo_set_rmt.getString("WONUM")
            b_add_fs = True
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Predecessor found: WONUM=" + str(predecessor_wo)
                             + " count=" + str(predecessor_count))
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": No predecessor siblings found")

        # Check LOE activity type
        mbo_set_loe = data.getCurrentMbo().getMboSet("PARENT")
        mbo_set_loe.reset()

        parent_activity_type = mbo_set_loe.getMbo(0).getString("PLUSVACTIVITYTYPE")
        child_activity_type = data.getCurrentDataAsString("PLUSVACTIVITYTYPE")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": parentActivityType = " + str(parent_activity_type))
            logger.debug(class_name + ": childActivityType = " + str(child_activity_type))

        is_loe = (parent_activity_type is not None and parent_activity_type.equalsIgnoreCase("LOE")) \
            or (child_activity_type is not None and child_activity_type.equalsIgnoreCase("LOE"))

        if is_loe:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": LOE activity type detected")

            # Re-query all siblings for LOE logic
            sqlf2 = SqlFormat(userInfo,
                "ISTASK=1 AND PARENT =:1 AND ORGID=:2 AND SITEID=:3")
            sqlf2.setObject(1, "WorkOrder", "PARENT", str(data.getCurrentDataAsString("PARENT")))
            sqlf2.setObject(2, "WorkOrder", "ORGID", org_id)
            sqlf2.setObject(3, "WorkOrder", "SITEID", site_id)

            mbo_set_rmt.setWhere(sqlf2.format())
            mbo_set_rmt.setOrderBy("WOSEQUENCE, TASKID")
            mbo_set_rmt.reset()

            curr_wonum = data.getCurrentDataAsString("WONUM")
            parent_wonum = data.getCurrentDataAsString("PARENT")

            if mbo_set_rmt.getSize() == 1:
                # Sole task
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": LOE sole task - creating SS and FF relationships")
                data = create_pv_relationship(data, parent_wonum, curr_wonum, "SS", "LOE", "")
                data = create_pv_relationship(data, parent_wonum, curr_wonum, "FF", "LOE", "")
            elif b_empty:
                # First task (no predecessors)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": LOE first task - creating SS relationship")
                data = create_pv_relationship(data, parent_wonum, curr_wonum, "SS", "LOE", "")
            else:
                # Middle or last task
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": LOE middle/last task - creating FS relationship")
                data = create_pv_relationship(data, predecessor_wo, curr_wonum, "FS", "Implicit", "")

                if mbo_set_rmt.getSize() == (predecessor_count + 1):
                    # Last task
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": LOE last task - creating FF relationship")
                    data = create_pv_relationship(data, parent_wonum, curr_wonum, "FF", "LOE", "")

        elif b_add_fs:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Non-LOE - creating FS implicit relationship")
            data = create_pv_relationship(data, predecessor_wo,
                data.getCurrentDataAsString("WONUM"), "FS", "Implicit", "")

    finally:
        if mbo_set_rmt is not None:
            mbo_set_rmt.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed mbo_set_rmt")
        if mbo_set_loe is not None:
            mbo_set_loe.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed mbo_set_loe")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_implicit_relationships()")
    return data


def set_explicit_relationships(data, org_id, site_id):
    # Sets "explicit" relationships between tasks. These relationships are
    # created and stored in Maximo as PLUSVLOGIC mbos. Retrieves PLUSVLOGIC
    # records from the parent and attaches them to irData.
    #
    # Args:
    #   data: StructureData (irData) - the outbound record data
    #   org_id: String - organization ID
    #   site_id: String - site ID
    #
    # Returns:
    #   StructureData - modified data with explicit PLUSVLOGIC children

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_explicit_relationships()")

    mbo_set_rmt = None

    try:
        sqlf = SqlFormat(userInfo,
            "MXROOTID =:1 AND ORGID=:2 AND SITEID=:3 AND MXOBJTYPE='WO'")
        sqlf.setObject(1, "PLUSVLOGIC", "MXROOTID", str(data.getCurrentDataAsString("PARENT")))
        sqlf.setObject(2, "PLUSVLOGIC", "ORGID", org_id)
        sqlf.setObject(3, "PLUSVLOGIC", "SITEID", site_id)

        from psdi.server import MXServer
        mbo_set_rmt = MXServer.getMXServer().getMboSet("PLUSVLOGIC", userInfo)
        mbo_set_rmt.setWhere(sqlf.format())
        mbo_set_rmt.reset()

        record_count = mbo_set_rmt.getSize()

        if logger.isDebugEnabled():
            logger.debug(class_name + ": PLUSVLOGIC records found = " + str(record_count))

        if record_count > 0:
            mbo_set_rmt.moveFirst()
            for i in range(record_count):
                mbo = mbo_set_rmt.getMbo(i)
                f_lag = mbo.getFloat("PVLAG")
                pred_id = mbo.getString("MXPREDID")
                succ_id = mbo.getString("MXSUCCID")
                link_type = mbo.getString("PVLINKTYPE")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Explicit[" + str(i) + "] pred=" + str(pred_id)
                                 + " succ=" + str(succ_id) + " type=" + str(link_type)
                                 + " lag=" + str(f_lag))

                data = create_pv_relationship(data, pred_id, succ_id,
                    link_type, "Explicit", str(f_lag))
    finally:
        if mbo_set_rmt is not None:
            mbo_set_rmt.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed PLUSVLOGIC MboSet")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_explicit_relationships()")
    return data


def create_pv_relationship(data, pred_id, succ_id, s_type, s_source_type, s_lag):
    # Helper method to create a PLUSVLOGIC XML child structure.
    #
    # Args:
    #   data: StructureData
    #   pred_id: String - predecessor WONUM
    #   succ_id: String - successor WONUM
    #   s_type: String - relationship type (FS, SS, FF)
    #   s_source_type: String - source type (Implicit, Explicit, LOE)
    #   s_lag: String - lag value
    #
    # Returns:
    #   StructureData - modified data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering create_pv_relationship()")
        logger.debug(class_name + ": pred=" + str(pred_id) + " succ=" + str(succ_id)
                     + " type=" + str(s_type) + " source=" + str(s_source_type)
                     + " lag=" + str(s_lag))

    data.createChildrenData("PLUSVLOGIC", True)

    if s_lag is None:
        s_lag = ""

    data.setCurrentData("PVLAG", s_lag)
    data.setCurrentData("MXPREDID", pred_id)
    data.setCurrentData("MXSUCCID", succ_id)
    data.setCurrentData("PVLINKTYPE", s_type)
    data.setCurrentData("TMG_PVSOURCETYPE", s_source_type)
    data.setParentAsCurrent()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving create_pv_relationship()")
    return data


def check_wo_field_updates(data):
    # Check TMG_LSNDTASKONPARCHG list control for changed fields.
    #
    # Args:
    #   data: StructureData - the outbound record data
    #
    # Returns:
    #   boolean - True if any field in the list has changed

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_wo_field_updates()")

    field_updated = False
    list_control = data.getMaxIfaceControl().getListControl(extSystem, "TMG_LSNDTASKONPARCHG")
    list_size = list_control.size()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_LSNDTASKONPARCHG list size = " + str(list_size))

    for i in range(list_size):
        field_name = str(list_control.get(i))
        if data.isCurrentDataChanged(field_name):
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Field changed: " + field_name)
            field_updated = True
            return field_updated

    if logger.isDebugEnabled():
        logger.debug(class_name + ": No fields changed in list control")
        logger.debug(class_name + ": Leaving check_wo_field_updates()")
    return field_updated


def export_wo_task(data):
    # Export all WO tasks associated to a work order that are not CLOSE/CAN.
    #
    # Args:
    #   data: StructureData - the outbound record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering export_wo_task()")

    wo_task_mbo_set = None

    try:
        wo_task_mbo_set = data.getCurrentMbo().getMboSet("WO_TASKS")

        if not wo_task_mbo_set.isEmpty():
            wo_task_mbo = wo_task_mbo_set.moveFirst()

            while wo_task_mbo is not None:
                wo_task_status = wo_task_mbo.getString("STATUS")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Task WONUM=" + wo_task_mbo.getString("WONUM")
                                 + " STATUS=" + str(wo_task_status))

                if wo_task_status != "CLOSE" and wo_task_status != "CAN":
                    if data.isCurrentDataChanged("STATUS"):
                        if not wo_task_mbo.getBoolean("PARENTCHGSSTATUS"):
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Exporting task (STATUS changed, PARENTCHGSSTATUS=false)")
                            export_data(ifaceName, extSystem,
                                "workorderid = '" + str(wo_task_mbo.getUniqueIDValue()) + "'",
                                userInfo, None, False, 0)
                    else:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Exporting task (STATUS not changed)")
                        export_data(ifaceName, extSystem,
                            "workorderid = '" + str(wo_task_mbo.getUniqueIDValue()) + "'",
                            userInfo, None, False, 0)
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Skipping task with STATUS=" + str(wo_task_status))

                wo_task_mbo = wo_task_mbo_set.moveNext()
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": No WO_TASKS found")
    finally:
        if wo_task_mbo_set is not None:
            wo_task_mbo_set.clear()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Cleared wo_task_mbo_set")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving export_wo_task()")


def get_work_order_spec(data, asset_attr_id):
    # Fetch WORKORDERSPECCLASS records for a given asset attribute and return
    # as comma-delimited ALNVALUE string.
    #
    # Args:
    #   data: StructureData
    #   asset_attr_id: String - the ASSETATTRID to filter on
    #
    # Returns:
    #   String - comma-delimited ALNVALUE or None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering get_work_order_spec() assetAttrId=" + str(asset_attr_id))

    aln_values = None
    workorderspec_set = None

    try:
        workorderspec_set = data.getCurrentMbo().getMboSet("WORKORDERSPECCLASS")
        if not workorderspec_set.isEmpty():
            workorderspec_set.setQbeExactMatch(True)
            workorderspec_set.setQbe("ASSETATTRID", asset_attr_id)
            workorderspec_set.setOrderBy("DISPLAYSEQUENCE")
            workorderspec_set.reset()
            aln_values = create_comma_delimited(workorderspec_set, "ALNVALUE", 256)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": get_work_order_spec result for " + str(asset_attr_id)
                             + " = " + str(aln_values))
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": WORKORDERSPECCLASS is empty")
    finally:
        if workorderspec_set is not None:
            workorderspec_set.clear()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Cleared workorderspec_set")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving get_work_order_spec()")
    return aln_values


def set_related_wonums(data):
    # Fetch related WO numbers (permits or workorders) and return as
    # comma-delimited string.
    #
    # Args:
    #   data: StructureData
    #
    # Returns:
    #   String - comma-delimited related record keys or None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_related_wonums()")

    related_wo_list = None
    wo_mbo_set = None
    wo_mbo = None
    related_wo_set = None

    try:
        # If task, get parent WO; otherwise get current MBO
        if data.getCurrentDataAsBoolean("ISTASK"):
            wo_mbo_set = data.getCurrentMbo().getMboSet("PARENT")

            if not wo_mbo_set.isEmpty():
                wo_mbo = wo_mbo_set.getMbo(0)
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": PARENT MboSet is empty, returning empty string")
                return ""
        else:
            wo_mbo = data.getCurrentMbo()

        wo_class = wo_mbo.getString("WOCLASS")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": WOCLASS = " + str(wo_class))

        if wo_class is not None:
            if wo_class.equalsIgnoreCase("PERMIT"):
                related_wo_set = wo_mbo.getMboSet("TMG_RELATEDWOS")
                related_wo_set.setOrderBy("RELATEDRECORDID")
                related_wo_set.reset()
            elif wo_class.equalsIgnoreCase("WORKORDER"):
                related_wo_set = wo_mbo.getMboSet("TMG_RELATEDPERMITS")
                related_wo_set.setOrderBy("RELATEDRECORDID")
                related_wo_set.reset()
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": WOCLASS '" + str(wo_class) + "' not PERMIT or WORKORDER")
                return ""
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": WOCLASS is null, returning empty string")
            return ""

        if related_wo_set is not None and not related_wo_set.isEmpty():
            related_wo_list = create_comma_delimited(related_wo_set, "RELATEDRECKEY", 255)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Related WO list = " + str(related_wo_list))

    finally:
        if wo_mbo_set is not None:
            wo_mbo_set.clear()
        if related_wo_set is not None:
            related_wo_set.clear()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_related_wonums()")
    return related_wo_list


def set_special_ind_location_siids(data, site_id):
    # Fetch TMG_SIIDS from TMG_SPECIALINDLOCS where TMG_EVALUATIONSTAT=YES.
    #
    # Args:
    #   data: StructureData
    #   site_id: String - site ID
    #
    # Returns:
    #   String - comma-delimited TMG_SIID values or None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_special_ind_location_siids()")

    wo_location = data.getCurrentDataAsString("LOCATION")
    special_ind_siids = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": LOCATION = " + str(wo_location))

    if wo_location is not None and len(wo_location) > 0:
        special_ind_locs_set = None

        try:
            from psdi.server import MXServer
            special_ind_locs_set = MXServer.getMXServer().getMboSet("TMG_SPECIALINDLOCS", userInfo)
            sqf = SqlFormat(userInfo,
                "TMG_LOCATION=:1 AND SITEID=:2 AND TMG_EVALUATIONSTAT=:3")
            sqf.setObject(1, "TMG_SPECIALINDLOCS", "TMG_LOCATION", wo_location)
            sqf.setObject(2, "TMG_SPECIALINDLOCS", "SITEID", data.getCurrentData("SITEID"))
            sqf.setObject(3, "TMG_SPECIALINDLOCS", "TMG_EVALUATIONSTAT", "YES")
            special_ind_locs_set.setWhere(sqf.format())
            special_ind_locs_set.reset()

            if not special_ind_locs_set.isEmpty():
                special_ind_siids = create_comma_delimited(special_ind_locs_set, "TMG_SIID", 1000)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_SIIDS = " + str(special_ind_siids))
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": No TMG_SPECIALINDLOCS found with TMG_EVALUATIONSTAT=YES")
        finally:
            if special_ind_locs_set is not None:
                special_ind_locs_set.cleanup()
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Cleaned up special_ind_locs_set")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": LOCATION is null or empty, skipping SIIDS")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_special_ind_location_siids()")
    return special_ind_siids


def create_scaf_insul_child_records(data, org_id):
    # For ORG1 org, if no TMG_SCAFINSUL records exist, create one from
    # LOCOPER TMG_BUILDING/TMG_ELEVATION/TMG_ROOM data.
    #
    # Args:
    #   data: StructureData
    #   org_id: String - organization ID
    #
    # Returns:
    #   StructureData - modified data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering create_scaf_insul_child_records()")
        logger.debug(class_name + ": ORGID = " + str(org_id))

    if org_id is not None and org_id.equalsIgnoreCase("ORG1"):
        scaf_insul_list = data.getChildrenData("TMG_SCAFINSUL")

        if scaf_insul_list is None or scaf_insul_list.size() == 0:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": No TMG_SCAFINSUL records, checking LOCOPER")

            locoper_mbo_set = None

            try:
                locoper_mbo_set = data.getCurrentMbo().getMboSet("TMG_LOCOPER")

                if not locoper_mbo_set.isEmpty():
                    locoper_mbo = locoper_mbo_set.getMbo(0)
                    bldg = locoper_mbo.getString("TMG_BUILDING")
                    elevation = locoper_mbo.getString("TMG_ELEVATION")
                    room = locoper_mbo.getString("TMG_ROOM")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": LOCOPER TMG_BUILDING=" + str(bldg)
                                     + " TMG_ELEVATION=" + str(elevation)
                                     + " TMG_ROOM=" + str(room))

                    # Create only if at least one value is populated
                    has_bldg = bldg is not None and bldg != ""
                    has_elev = elevation is not None and elevation != ""
                    has_room = room is not None and room != ""

                    if has_bldg or has_elev or has_room:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Creating TMG_SCAFINSUL child record")

                        data.createChildrenData("TMG_SCAFINSUL", True)
                        data.setCurrentDataNull("TMG_SCAFINSULID")
                        data.setCurrentData("TMG_SCAFINSBLDG", bldg)
                        data.setCurrentData("TMG_SCAFINSELEV", elevation)
                        data.setCurrentData("TMG_SCAFINSROOM", room)
                        data.setParentAsCurrent()
                    else:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": All LOCOPER values empty, skipping TMG_SCAFINSUL creation")
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": TMG_LOCOPER MboSet is empty")
            finally:
                if locoper_mbo_set is not None:
                    locoper_mbo_set.clear()
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Cleared locoper_mbo_set")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_SCAFINSUL records already exist, count = "
                             + str(scaf_insul_list.size()))
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": ORGID is not ORG1, skipping TMG_SCAFINSUL")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving create_scaf_insul_child_records()")
    return data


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

irData.breakData()

site_id = irData.getCurrentDataAsString("SITEID")
org_id = irData.getCurrentDataAsString("ORGID")
wo_loc = irData.getCurrentDataAsString("LOCATION")

if logger.isDebugEnabled():
    logger.debug(class_name + ": SITEID = " + str(site_id))
    logger.debug(class_name + ": ORGID = " + str(org_id))
    logger.debug(class_name + ": LOCATION = " + str(wo_loc))

# --- TASK work order processing ---
if irData.getCurrentDataAsBoolean("ISTASK"):
    if logger.isDebugEnabled():
        logger.debug(class_name + ": ISTASK=true, processing implicit and explicit relationships")
    irData = set_implicit_relationships(irData, org_id, site_id)
    irData = set_explicit_relationships(irData, org_id, site_id)

# --- Non-TASK (parent) work order processing ---
if irData.getCurrentDataAsInt("ISTASK") == 0:
    if logger.isDebugEnabled():
        logger.debug(class_name + ": ISTASK=false, processing parent WO logic")

    if check_wo_field_updates(irData):
        if logger.isDebugEnabled():
            logger.debug(class_name + ": WO fields updated, exporting tasks")
        export_wo_task(irData)

    # Create TMG_SCAFINSUL child records for ORG1 org
    irData = create_scaf_insul_child_records(irData, org_id)

    # Populate TMG_WODEFTYPELIST
    wo_def_type_list = get_work_order_spec(irData, "WODEFTYPE")
    irData.setCurrentData("TMG_WODEFTYPELIST", wo_def_type_list)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_WODEFTYPELIST = " + str(wo_def_type_list))

# --- Populate TMG_STATUSHISTORY (both parent and task) ---
if logger.isDebugEnabled():
    logger.debug(class_name + ": Populating TMG_STATUSHISTORY")

wo_status_set = irData.getCurrentMbo().getMboSet("WOSTATUS")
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

wo_status_set.setWhere(query)
wo_status_set.reset()
status_list = None

if not wo_status_set.isEmpty():
    status_list = create_comma_delimited(wo_status_set, "STATUS", 1000)

if logger.isDebugEnabled():
    logger.debug(class_name + ": status_list = " + str(status_list))

current_status = irData.getCurrentData("STATUS")

if status_list is not None and not status_list.equalsIgnoreCase(""):
    irData.setCurrentData("TMG_STATUSHISTORY", status_list + current_status + ",")
else:
    irData.setCurrentData("TMG_STATUSHISTORY", "," + current_status + ",")

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_STATUSHISTORY = " + irData.getCurrentDataAsString("TMG_STATUSHISTORY"))

# --- Populate TMG_EOOSLIST ---
eoos_list = get_work_order_spec(irData, "EOOS")
irData.setCurrentData("TMG_EOOSLIST", eoos_list)

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_EOOSLIST = " + str(eoos_list))

# --- Populate TMG_KEYWORDLIST (KEYWORD + ORG3_KEYWORDS + SNC_KEYWORDS) ---
str_keyword = ""

keyword_temp1 = get_work_order_spec(irData, "KEYWORD")
keyword_temp2 = get_work_order_spec(irData, "ORG3_KEYWORDS")
keyword_temp3 = get_work_order_spec(irData, "SNC_KEYWORDS")

if logger.isDebugEnabled():
    logger.debug(class_name + ": KEYWORD = " + str(keyword_temp1))
    logger.debug(class_name + ": ORG3_KEYWORDS = " + str(keyword_temp2))
    logger.debug(class_name + ": SNC_KEYWORDS = " + str(keyword_temp3))

if keyword_temp1 is not None and len(keyword_temp1) > 0:
    str_keyword = str_keyword + keyword_temp1

if keyword_temp2 is not None and len(keyword_temp2) > 0:
    str_keyword = str_keyword + keyword_temp2

if keyword_temp3 is not None and len(keyword_temp3) > 0:
    str_keyword = str_keyword + keyword_temp3

str_keyword = str_keyword.replace(",,", ",")
irData.setCurrentData("TMG_KEYWORDLIST", str_keyword)

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_KEYWORDLIST = " + str_keyword)

# --- Populate TMG_SCHEDTYPE ---
sched_type = determine_sched_type(irData)
irData.setCurrentData("TMG_SCHEDTYPE", sched_type)

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_SCHEDTYPE = " + str(sched_type))

# --- Populate TMG_SIIDS ---
siids = set_special_ind_location_siids(irData, site_id)
irData.setCurrentData("TMG_SIIDS", siids)

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_SIIDS = " + str(siids))

# --- Populate TMG_RELATEDRECWONUMS ---
related_wonums = set_related_wonums(irData)
irData.setCurrentData("TMG_RELATEDRECWONUMS", related_wonums)

if logger.isDebugEnabled():
    logger.debug(class_name + ": TMG_RELATEDRECWONUMS = " + str(related_wonums))

# --- Trim attribute values ---
if logger.isDebugEnabled():
    logger.debug(class_name + ": Calling evaluate_trimming_of_attr_values()")

evaluate_trimming_of_attr_values(extSystem, irData, userInfo, True)

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_NTFYWO_WORKORDER_USEREXIT",
    "description": "WorkorderSync UserExit for Maximo/Primavera - tasks, relationships, status history, attributes",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
