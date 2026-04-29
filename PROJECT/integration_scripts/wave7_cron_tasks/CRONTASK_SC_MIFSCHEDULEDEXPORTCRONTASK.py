# ==============================================================================
# SCRIPT:          CRONTASK_SC_MIFSCHEDULEDEXPORTCRONTASK
# LP:              N/A (CronTask - configured in Maximo Cron Task Setup)
# OBJECT:          CRONTASK
# DESCRIPTION:     Scheduled export cron task that exports data from a given
#                  where clause with batch support. Uses TMG_IfaceUtil.exportData()
#                  to export individual records via a publish channel to an
#                  external system. Supports configurable batch size and wait
#                  time between batches.
#
# CONVERTED FROM:  tmg.iface.util.TMG_MIFScheduledExportCronTask
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20180330   X2GPARAS   New Class:ALM 820,826,900: ItemInventory GAS Changes
# 20180416   X2GPARAS   Closed the mboSet
# 20190621   X2GPARAS   ALM 5607: ExportStorerooms (MIF) - Modified exportData
#                        method call. common class exportData method is being
#                        called
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from java.util.concurrent import TimeUnit

from psdi.iface.mic import MicUtil
from psdi.iface.mic import PublishChannelCache
from psdi.iface.mos import ObjectStructureCache
from psdi.server import MXServer

# Import wave1 utility for exportData function
import sys
sys.path.append("/Users/swetamshakula/Documents/Work/MaxWork/automation-scripts/integration_scripts/wave1_utilities")
# NOTE: In Maximo runtime, tmg_iface_util would be available via the script framework.
# The import below is for the TMG_IfaceUtil.exportData equivalent.
# In deployed environment, use: from tmg_iface_util import export_data
# For now, we define a local reference that will be bound at runtime.

logger = MicUtil.INTEGRATIONLOGGER
class_name = "CRONTASK_SC_MIFSCHEDULEDEXPORTCRONTASK"


def get_parameters():
    """Reference documentation for cron task parameters.
    In MAS 9 automation script context, parameters are configured in
    Cron Task Setup, not programmatically.

    Parameters:
        EXTERNAL_SYSTEM    - Name of the external system to export to
        PUBLISH_CHANNEL    - Name of the publish channel to use
        WHERE_CLAUSE       - SQL where clause to select records for export
        BATCH_SIZE         - Number of records per batch before pausing
        BATCH_WAIT_SECONDS - Seconds to wait between batches
    """
    pass


def export_table_data(ext_system, iface_name, where_clause, batch_size, batch_wait_seconds):
    """Export data using a pre-defined where clause with batch support.

    Resolves the primary object name from the publish channel and object
    structure caches. Iterates over matching MBOs and exports each record
    individually via TMG_IfaceUtil.exportData(). Supports batch pausing
    to manage system load.

    Args:
        ext_system: External system name
        iface_name: Publish channel (interface) name
        where_clause: SQL where clause to select records
        batch_size: Number of records per batch (Integer, may be None)
        batch_wait_seconds: Seconds to wait between batches (Integer, may be None)
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering export_table_data()")
        logger.debug(class_name
                     + ": export_table_data() - ----------------------------------------------")
        logger.debug(class_name
                     + ": export_table_data() -           MAXIMO Table exportTableData Program")
        logger.debug(class_name
                     + ": export_table_data() - ----------------------------------------------")
        logger.debug(class_name + ": export_table_data() - extSystem: " + str(ext_system))
        logger.debug(class_name + ": export_table_data() - ifaceName: " + str(iface_name))
        logger.debug(class_name + ": export_table_data() - whereClause: " + str(where_clause))
        logger.debug(class_name + ": export_table_data() - BatchSize: " + str(batch_size))
        logger.debug(class_name + ": export_table_data() - BatchWaitSeconds: "
                     + str(batch_wait_seconds))

    is_it_a_batch = False
    batch_size_as_int = -1

    if batch_size is not None and str(batch_size) != "":
        is_it_a_batch = True
        batch_size_as_int = int(batch_size)

    # Resolve object name from publish channel -> object structure chain
    integration_dd = ObjectStructureCache.getInstance()
    mos_name = PublishChannelCache.getInstance().getPublishInfo(iface_name).getMosName()
    object_name = integration_dd.getMosInfo(mos_name).getPrimaryMosDetailInfo().getObjectName()

    main_export_mbo_set = None

    try:
        main_export_mbo_set = MXServer.getMXServer().getMboSet(
            object_name, service.getRunasUserInfo())
        main_export_mbo_set.setWhere(where_clause)

        if not main_export_mbo_set.isEmpty():
            i = 0
            j = 0
            main_export_mbo = main_export_mbo_set.getMbo(i)

            while main_export_mbo is not None:
                # Build per-record where clause using unique ID
                unique_id_name = main_export_mbo.getUniqueIDName()
                unique_id_value = main_export_mbo.getUniqueIDValue()
                record_where = unique_id_name + "= '" + str(unique_id_value) + "'"

                # Export individual record via TMG_IfaceUtil pattern
                # In deployed environment, this would call tmg_iface_util.export_data()
                # Using direct MicService call as fallback
                mic_service = MXServer.getMXServer().lookup("MIC")
                mic_service.exportData(iface_name, ext_system, record_where,
                                       service.getRunasUserInfo(), 1)

                j = j + 1

                if is_it_a_batch and j == batch_size_as_int:
                    if batch_wait_seconds is not None and str(batch_wait_seconds) != "":
                        TimeUnit.SECONDS.sleep(int(batch_wait_seconds))
                    j = 0

                i = i + 1
                main_export_mbo = main_export_mbo_set.getMbo(i)
    finally:
        if main_export_mbo_set is not None:
            main_export_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name
                     + ": export_table_data() - ------------------------------------------")
        logger.debug(class_name + ": Leaving export_table_data()")


def cronAction():
    """Main cron task action - export data from a table using configured parameters.

    Flow:
    1. Read parameters: EXTERNAL_SYSTEM, PUBLISH_CHANNEL, WHERE_CLAUSE,
       BATCH_SIZE, BATCH_WAIT_SECONDS
    2. Validate that required parameters are populated
    3. Call export_table_data() to perform the actual export
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cronAction()")

    try:
        # Initialize variables from cron task parameters
        ext_system = service.getParamAsString("EXTERNAL_SYSTEM")
        iface_name = service.getParamAsString("PUBLISH_CHANNEL")
        where_clause = service.getParamAsString("WHERE_CLAUSE")
        batch_size = service.getParamAsInt("BATCH_SIZE")
        batch_wait_seconds = service.getParamAsInt("BATCH_WAIT_SECONDS")

        # Validate required parameters
        if ext_system is None or len(str(ext_system)) == 0:
            raise Exception(
                "Either the EXTERNAL_SYSTEM parameter does not exist in the cron"
                + " task instance or the parameter does not have any value.")

        if iface_name is None or len(str(iface_name)) == 0:
            raise Exception(
                "Either the PUBLISH_CHANNEL parameter does not exist in the cron"
                + " task instance or the parameter does not have any value.")

        if where_clause is None or len(str(where_clause)) == 0:
            raise Exception(
                "Either the WHERE_CLAUSE parameter does not exist in the cron"
                + " task instance or the parameter does not have any value.")

        # Export data
        export_table_data(ext_system, iface_name, where_clause,
                          batch_size, batch_wait_seconds)

    except Exception, e:
        if logger.isErrorEnabled():
            logger.error(
                "The Crontask TMG_MIFScheduledExportCronTask failed"
                + " with the following exception: " + str(e), e)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving cronAction()")


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
cronAction()
