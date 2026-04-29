# ==============================================================================
# SCRIPT:          CRONTASK_SC_MIFAUTOEXPORTDATACRON
# LP:              N/A (CronTask - configured in Maximo Cron Task Setup)
# OBJECT:          CRONTASK
# DESCRIPTION:     Processes manifest .txt files from MEA-GlobalDir/load/autoexport.
#                  Supports two record types:
#                  E (Export) - Exports data via MicServiceRemote.exportData
#                  U (Update) - Updates TMG_ROUTING field on MBOs
#                  Tab-delimited manifest format for E records:
#                    processCode\tsender\tifaceName\twhereClause
#                  Tab-delimited manifest format for U records:
#                    processCode\tmboName\twhereClause\tfieldValue
#                  Supports batch processing with configurable size and wait.
#
# CONVERTED FROM:  tmg.iface.util.TMG_MIFAutoExportDataCron
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20100512   X2SCHOUD   Created.
# 20100518   X2SCHOUD   Delete the manifest file in all the cases.
# 20130517   X2SCHOUD   MX 7.5 Upgrade:  Changed class name, changed class
#                        location, moved source code to new PVCS project,
#                        fixed broken methods, added some more capabilities.
# 20130806   X2VIVSIN   Updated reference of getStackTrace method from
#                        local to tmg.util.TMG_TMGUtil
# 20140709   X2GPARAS   ALM 2704: Receipt Interface Retrigger: Cron Change:
#                        Modify MAE to update TMG_ROUTING to trigger transaction
# 20140711   X2GPARAS   ALM 2704: Receipt Interface Retrigger: Cron Change:
#                        changed TMG_ROUTING from null to NOSEND and changed the
#                        the sequence of save operation for TMG_ROUTING.
# 20151001   X2GPARAS   ALM4443:Adjust MAE and MAI design to remove false
#                        exceptions
# 20180327   X2CJCOUR   PPM 31788 - Improve performance of MIF AutoExport
# 20180504   X2CJCOUR   PPM 31788 - Update to address data type issues.
# 20190705   X2GPARAS   ALM 5781 - Common (MIF) - Added try/catch block
# 20190826   X2GPARAS   ALM 5781: Common (MIF) - Moved meaDir code
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from java.io import BufferedReader
from java.io import File
from java.io import FileInputStream
from java.io import InputStreamReader
from java.util import Date
from java.util.concurrent import TimeUnit

from psdi.iface.mic import MicServiceRemote
from psdi.iface.mic import MicUtil
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException

logger = MicUtil.INTEGRATIONLOGGER
class_name = "CRONTASK_SC_MIFAUTOEXPORTDATACRON"

# Module-level state
file_name = None
max_batch_size = 0
batch_size = 0
batch_wait_seconds = 0
halt_processing = None
records_exported = 0
export_records = 0
update_records = 0
file_count = 0


def get_parameters():
    """Reference documentation for cron task parameters.
    In MAS 9 automation script context, parameters are configured in
    Cron Task Setup, not programmatically.

    Parameters:
        BATCH_SIZE         - Number of records per batch before pausing
        BATCH_WAIT_SECONDS - Seconds to wait between batches
        HALT_PROCESSING    - Set to 1 to halt processing
        MAX_BATCH_SIZE     - Maximum total records allowed in a manifest file
    """
    pass


def get_current_parameter_value(cron_task_name, parameter_name):
    """Read the live value of a cron task parameter from the CRONTASKPARAM MBO.

    This reads directly from the database to get the current value, allowing
    real-time control of cron task behavior (e.g., halt processing mid-run).

    Args:
        cron_task_name: Name of the cron task (e.g., 'TMG_MIFAutoExportDataCron')
        parameter_name: Name of the parameter to read

    Returns:
        String value of the parameter, or None if not found.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering get_current_parameter_value()")

    parameter_mbo_set = None
    parameter_value = None

    try:
        where_clause = ("crontaskname ='" + cron_task_name
                        + "' and parameter = '" + parameter_name + "'")

        parameter_mbo_set = MXServer.getMXServer().getMboSet(
            "CRONTASKPARAM", service.getRunasUserInfo())
        parameter_mbo_set.setWhere(where_clause)

        if not parameter_mbo_set.isEmpty():
            parameter_mbo = parameter_mbo_set.moveNext()
            parameter_value = parameter_mbo.getString("VALUE")
    finally:
        if parameter_mbo_set is not None:
            parameter_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving get_current_parameter_value()"
                     + " value=" + str(parameter_value))

    return parameter_value


def tmg_export_data(file_obj):
    """Process a single manifest file and perform exports or updates.

    First pass: counts total lines and validates against MAX_BATCH_SIZE.
    Second pass: processes each line based on process code (E or U).

    For E records: calls MicServiceRemote.exportData()
    For U records: sets TMG_ROUTING to NOSEND, saves, then sets to target value, saves.

    Args:
        file_obj: java.io.File object for the manifest file to process.
    """
    global halt_processing, export_records, update_records

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering tmg_export_data()")

    reader_info = None
    buffered_info = None
    export_mbo_set = None
    export_mbo_set2 = None
    tot_line_count = 0
    loop_line_count = 1

    curr_server = MXServer.getMXServer()
    export_remote_set = None
    ui = service.getRunasUserInfo()

    # -------------------------------------------------------------------
    # First pass: count lines and validate against MAX_BATCH_SIZE
    # -------------------------------------------------------------------
    try:
        reader_info = InputStreamReader(FileInputStream(file_obj))
        buffered_info = BufferedReader(reader_info)

        if not halt_processing.equalsIgnoreCase("1") and file_count > 0:
            start_date = Date()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": File Count Start Time: " + str(start_date))

            line = buffered_info.readLine()
            while line is not None:
                tot_line_count = tot_line_count + 1
                line = buffered_info.readLine()

            end_date = Date()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": File Total Line Count: " + str(tot_line_count))
                logger.debug(class_name + ": File Count End Time: " + str(end_date))
                logger.debug(class_name + ": --                                          --")

            if tot_line_count > max_batch_size:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": File export count of " + str(tot_line_count)
                                 + " exceeds the allowable total export count of "
                                 + str(max_batch_size)
                                 + ".  The export job has been cancelled.")
                    logger.debug(class_name
                                 + ": --                                          --")

                buffered_info.close()
                reader_info.close()

                if logger.isDebugEnabled():
                    logger.debug("Deleting the file " + file_obj.getName())
                delete = file_obj.delete()
                if not delete:
                    if logger.isDebugEnabled():
                        logger.debug("Cannot delete the file")

                par = [str(max_batch_size), str(file_name)]
                raise MXApplicationException("crontask", "MaxExportSizeExceeded", par)

    finally:
        if buffered_info is not None:
            buffered_info.close()
        if reader_info is not None:
            reader_info.close()

    # -------------------------------------------------------------------
    # Second pass: process each manifest line
    # -------------------------------------------------------------------
    export_remote_set = curr_server.lookup("MIC")

    try:
        start_date = Date()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Batch Export Start Time: " + str(start_date))

        reader_info = InputStreamReader(FileInputStream(file_obj))
        buffered_info = BufferedReader(reader_info)

        halt_processing = get_current_parameter_value(
            "TMG_MIFAutoExportDataCron", "HALT_PROCESSING")

        if not halt_processing.equalsIgnoreCase("1"):
            line = buffered_info.readLine()

            while line is not None and not halt_processing.equalsIgnoreCase("1"):

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Batch Loop Count: " + str(loop_line_count))

                chopped_string = line.split("\t")
                process_code = chopped_string[0]

                # -------------------------------------------------------
                # E = Export record via publish channel
                # -------------------------------------------------------
                if process_code.equalsIgnoreCase("E"):
                    sender = chopped_string[1]
                    iface_name = chopped_string[2]
                    where_clause = chopped_string[3]

                    if logger.isDebugEnabled():
                        logger.debug("sender: " + sender)
                        logger.debug("ifaceName: " + iface_name)
                        logger.debug("whereClause for E: " + where_clause)

                    export_remote_set.exportData(iface_name, sender, where_clause, ui, 1)
                    export_records = export_records + 1

                # -------------------------------------------------------
                # U = Update TMG_ROUTING field on MBO
                # First set to NOSEND, save, then set to target value, save
                # -------------------------------------------------------
                if process_code.equalsIgnoreCase("U"):
                    mbo_name = chopped_string[1]
                    where_clause = chopped_string[2]
                    field_value = chopped_string[3]

                    if logger.isDebugEnabled():
                        logger.debug("mboName: " + mbo_name)
                        logger.debug("whereClause: " + where_clause)
                        logger.debug("fieldValue: " + field_value)

                    # Step 1: Set TMG_ROUTING to NOSEND
                    export_mbo_set = None
                    try:
                        export_mbo_set = MXServer.getMXServer().getMboSet(mbo_name, ui)
                        export_mbo_set.setWhere(where_clause)
                        if not export_mbo_set.isEmpty():
                            export_mbo = export_mbo_set.moveNext()
                            if export_mbo is not None:
                                export_mbo.setFlag(MboConstants.READONLY, False)
                                export_mbo.setValue("TMG_ROUTING", "NOSEND",
                                                    MboConstants.NOACCESSCHECK
                                                    | MboConstants.NOVALIDATION_AND_NOACTION)
                                export_mbo_set.save()
                    finally:
                        if export_mbo_set is not None:
                            export_mbo_set.close()

                    # Step 2: Set TMG_ROUTING to target fieldValue
                    export_mbo_set2 = None
                    try:
                        export_mbo_set2 = MXServer.getMXServer().getMboSet(mbo_name, ui)
                        export_mbo_set2.setWhere(where_clause)
                        if not export_mbo_set2.isEmpty():
                            export_mbo2 = export_mbo_set2.moveNext()
                            if export_mbo2 is not None:
                                export_mbo2.setFlag(MboConstants.READONLY, False)
                                export_mbo2.setValue("TMG_ROUTING", field_value,
                                                     MboConstants.NOACCESSCHECK
                                                     | MboConstants.NOVALIDATION_AND_NOACTION)
                                export_mbo_set2.save()
                                update_records = update_records + 1
                    finally:
                        if export_mbo_set2 is not None:
                            export_mbo_set2.close()

                # -------------------------------------------------------
                # Batch wait logic
                # -------------------------------------------------------
                if loop_line_count == batch_size:
                    halt_processing = get_current_parameter_value(
                        "TMG_MIFAutoExportDataCron", "HALT_PROCESSING")
                    loop_line_count = 0
                    TimeUnit.SECONDS.sleep(batch_wait_seconds)

                    end_date = Date()
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Batch Export End Time: " + str(end_date))

                    start_date = Date()
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Batch Export Start Time: " + str(start_date))

                loop_line_count = loop_line_count + 1
                line = buffered_info.readLine()

        end_date = Date()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Batch Export End Time: " + str(end_date))
            logger.debug(class_name + ": --                                          --")

    except InterruptedException, e:
        if logger.isDebugEnabled():
            logger.debug("Error during batch export wait.  Error: " + str(e))
    finally:
        if buffered_info is not None:
            buffered_info.close()
        if reader_info is not None:
            reader_info.close()
        if logger.isDebugEnabled():
            logger.debug("Deleting the file " + file_obj.getName())
        delete = file_obj.delete()
        if not delete:
            if logger.isDebugEnabled():
                logger.debug("Cannot delete the file")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving tmg_export_data()")


def cronAction():
    """Main cron task action - process manifest files from autoexport directory.

    Flow:
    1. Determine the autoexport directory from MEA-GlobalDir
    2. Read cron task parameters (batch sizes, halt flag)
    3. Iterate over .txt manifest files in the directory
    4. Delete non-.txt files
    5. Call tmg_export_data() for each valid manifest file
    6. Log summary of export and update record counts
    """
    global file_name, max_batch_size, batch_size, batch_wait_seconds
    global halt_processing, records_exported, export_records, update_records, file_count

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cronAction()")

    try:
        from java.lang import System
        user_dir = System.getProperty("user.dir")
        mea_dir = MicUtil.getMeaGlobalDir()
        base_dir = mea_dir if mea_dir is not None else user_dir
        export_dir = base_dir + File.separator + "load" + File.separator + "autoexport"

        if logger.isDebugEnabled():
            logger.debug(class_name + ": ----------------------------------------------")
            logger.debug(class_name + ":         MAXIMO MIF Auto Export Program        ")
            logger.debug(class_name + ": ----------------------------------------------")

        # Retrieve current crontask parameter values
        max_batch_size = service.getParamAsInt("MAX_BATCH_SIZE")
        batch_size = service.getParamAsInt("BATCH_SIZE")
        batch_wait_seconds = service.getParamAsInt("BATCH_WAIT_SECONDS")
        halt_processing = get_current_parameter_value(
            "TMG_MIFAutoExportDataCron", "HALT_PROCESSING")
        records_exported = 0
        export_records = 0
        update_records = 0

        if logger.isDebugEnabled():
            logger.debug(class_name + ": MaxBatchSize: " + str(max_batch_size))
            logger.debug(class_name + ": BatchSize: " + str(batch_size))
            logger.debug(class_name + ": BatchWaitSeconds: " + str(batch_wait_seconds))
            logger.debug(class_name + ": HaltProcessing: " + str(halt_processing))
            logger.debug(class_name + ": --                                          --")

        if not halt_processing.equalsIgnoreCase("1"):
            start_date = Date()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Export Start Time: " + str(start_date))
                logger.debug(class_name + ": --                                          --")

            dir_file = File(export_dir)
            if not dir_file.exists():
                dir_file.mkdirs()

            if dir_file is not None:
                files = dir_file.listFiles()
                if files is not None:
                    file_count = len(files)

                    for j in range(file_count):
                        if not files[j].isFile():
                            continue

                        file_name = str(files[j])
                        if file_name is not None and len(file_name) > 0:
                            dot_pos = file_name.rfind(".")
                            file_extension = file_name[dot_pos + 1:]

                            if not file_extension.lower() == "txt":
                                if logger.isDebugEnabled():
                                    logger.debug(class_name
                                                 + ": cronAction() - The file " + file_name
                                                 + " is not a text file. Deleting the file "
                                                 + file_name)
                                files[j].delete()
                                continue

                            logger.info(class_name + ": fileName: " + file_name)
                            tmg_export_data(files[j])

                    end_date = Date()
                    records_exported = export_records + update_records
                    logger.info(class_name + ": Export records processed: "
                                + str(export_records))
                    logger.info(class_name + ": Update records processed: "
                                + str(update_records))
                    logger.info(class_name + ": Total records processed: "
                                + str(records_exported))
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Export End Time: " + str(end_date))
                        logger.debug(class_name
                                     + ": ----------------------------------------------")
                else:
                    raise Exception(
                        "The Crontask did not find any manifest files to process"
                        + " in the following directory: "
                        + "\\MEA-GlobalDir\\load\\autoexport")

    except Exception, e:
        if logger.isErrorEnabled():
            logger.error("The Crontask TMG_MIFAutoExportDataCron failed"
                         + " with the following exception: " + str(e), e)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving cronAction()")


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
cronAction()
