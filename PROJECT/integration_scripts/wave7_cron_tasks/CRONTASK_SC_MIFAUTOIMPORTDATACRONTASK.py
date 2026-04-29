# ==============================================================================
# SCRIPT:          CRONTASK_SC_MIFAUTOIMPORTDATACRONTASK
# LP:              N/A (CronTask - configured in Maximo Cron Task Setup)
# OBJECT:          CRONTASK
# DESCRIPTION:     Imports XML files from MEA-GlobalDir/load/autoimport/xml
#                  to Maximo. Reads manifest .txt files from
#                  MEA-GlobalDir/load/autoimport/txt directory. Each manifest
#                  line is tilde-delimited: extsys~serviceName~xmlFileName.
#                  Uses XmlFileLoaderImpl and RecoveryService for XML processing.
#                  Supports ISFILEEXTRACT mode for maxinterrorextract table updates.
#
# CONVERTED FROM:  tmg.iface.util.TMG_MIFAutoImportDataCronTask
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20100415   X2SCHOUD   Created.
# 20130517   X2SCHOUD   MX 7.5 Upgrade:  Changed class name, changed class
#                        location, moved source code to new PVCS project,
#                        and redesigned the class.
# 20151001   X2GPARAS   ALM 4443:Adjust MAE and MAI design to remove false
#                        exceptions & ALM 3050:MIFAutoImport Code Review Cleanup
# 20151022   X2GPARAS   ALM 4443:modified the file locations for manifest and
#                        xml files
# 20190809   X2GPARAS   ALM 5781: Common (MIF) - Added try/catch
# 20190823   X2GPARAS   ALM 5781: Common (MIF) - Moved meaDir code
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

from psdi.iface.load import RecoveryService
from psdi.iface.load import XmlFileLoaderImpl
from psdi.iface.mic import IntegrationContext
from psdi.iface.mic import MicService
from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util import MXFormat
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.integration")
class_name = "CRONTASK_SC_MIFAUTOIMPORTDATACRONTASK"

# Module-level state
is_file_extract = False
extr_clear_stmt = None
recovery_position = 0
recovery_writer = None
is_ok_to_run = True
stop_on_error = True
fl_imp = None
recovery_service = None
login_id = None
qualified_instance_name = None


def get_parameters():
    """Reference documentation for cron task parameters.
    In MAS 9 automation script context, parameters are configured in
    Cron Task Setup, not programmatically.

    Parameters:
        TARGETENABLED  - Whether target is enabled (default: 0).
                         When enabled, checks System property for run permission.
        ISFILEEXTRACT  - Whether this is a file extract mode (default: 0).
                         When enabled, updates maxinterrorextract table via SQL.
    """
    pass


def is_ok_to_run_check():
    """Check if this cron task instance is allowed to run.

    When TARGETENABLED is true, checks the System property named after the
    qualified instance name to determine if execution is permitted.

    Returns:
        True if cron task should execute, False otherwise.
    """
    global is_ok_to_run

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering is_ok_to_run_check()")

    try:
        from java.lang import System
        target_enabled = service.getParamAsBoolean("TARGETENABLED")
        if target_enabled:
            val = System.getProperty(qualified_instance_name)
            if val is not None and MXFormat.stringToBoolean(val):
                is_ok_to_run = True
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": is_ok_to_run = True (target enabled, prop set)")
                return True
            is_ok_to_run = False
            if logger.isDebugEnabled():
                logger.debug(class_name + ": is_ok_to_run = False (target enabled, prop not set)")
            return False
    except Exception, e:
        if logger.isErrorEnabled():
            logger.error(class_name + ": " + str(e.getMessage()), e)

    is_ok_to_run = True
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving is_ok_to_run_check() = True (default)")
    return True


def process_data():
    """Read manifest files and import corresponding XML files into Maximo.

    Flow:
    1. Determine autoimport, txt, and xml directory paths from MEA-GlobalDir
    2. Ensure directories exist (create if needed)
    3. If ISFILEEXTRACT, update maxinterrorextract table via SQL
    4. Create IntegrationContext with RUNASLOGINID
    5. For each manifest file in txt directory:
       a. Read each tilde-delimited line (extsys~serviceName~xmlFileName)
       b. Locate the XML file in the xml directory
       c. Process via XmlFileLoaderImpl
       d. On success, end recovery; on failure, log and continue
    6. Delete each manifest file after processing
    """
    global is_file_extract, extr_clear_stmt, recovery_service

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_data()")

    created = False

    from java.lang import System
    user_dir = System.getProperty("user.dir")
    mea_dir = MicUtil.getMeaGlobalDir()
    base_dir = mea_dir if mea_dir is not None else user_dir

    auto_import_dir = base_dir + File.separator + "load" + File.separator + "autoimport"
    manifest_dir = (base_dir + File.separator + "load" + File.separator + "autoimport"
                    + File.separator + "txt")
    xml_dir = (base_dir + File.separator + "load" + File.separator + "autoimport"
               + File.separator + "xml")

    try:
        # Create or retrieve IntegrationContext
        if IntegrationContext.getCurrentContext() is None:
            IntegrationContext.createCurrentContext()
            created = True
        IntegrationContext.getCurrentContext().setProperty("RUNASLOGINID", login_id)

        # Handle ISFILEEXTRACT mode - update maxinterrorextract
        if is_file_extract and extr_clear_stmt is None:
            cron_conn = None
            user_info = None
            try:
                user_info = MXServer.getMXServer().lookup("MIC").getNewUserInfo()
                cron_conn = MXServer.getMXServer().getDBManager().getConnection(
                    user_info.getConnectionKey())
                sql_stmt = ("update maxinterrorextract set filetoqueue = 1"
                            + " where crontaskowner = '"
                            + qualified_instance_name
                            + "' and filetoqueue is null")
                extr_clear_stmt = cron_conn.createStatement()
                extr_clear_stmt.execute(sql_stmt)
            except Exception, e:
                if extr_clear_stmt is not None:
                    extr_clear_stmt.close()
                    extr_clear_stmt = None
                    if logger.isErrorEnabled():
                        logger.error(class_name + ": " + str(e.getMessage()), e)
            finally:
                if extr_clear_stmt is not None:
                    try:
                        extr_clear_stmt.close()
                    except Exception, ee:
                        extr_clear_stmt = None
                        if logger.isErrorEnabled():
                            logger.error(class_name + ": " + str(ee.getMessage()), ee)

                if user_info is not None and cron_conn is not None:
                    MXServer.getMXServer().getDBManager().freeConnection(
                        user_info.getConnectionKey())

        # Ensure directories exist
        auto_import_file_dir = File(auto_import_dir)
        if not auto_import_file_dir.exists():
            auto_import_file_dir.mkdirs()

        manifest_file_dir = File(manifest_dir)
        if not manifest_file_dir.exists():
            manifest_file_dir.mkdirs()

        xml_file_dir = File(xml_dir)
        if not xml_file_dir.exists():
            xml_file_dir.mkdirs()

        man_files = manifest_file_dir.listFiles()

        if man_files is None or len(man_files) == 0:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": No manifest files found. Returning.")
            return

        # Process each manifest file
        for man_file in man_files:
            reader_info = None
            buffered_info = None

            try:
                if not man_file.isFile():
                    if logger.isErrorEnabled():
                        logger.error(class_name + ": " + man_file.getName()
                                     + " is not a file")
                    continue

                reader_info = InputStreamReader(FileInputStream(man_file))
                buffered_info = BufferedReader(reader_info)
                line = buffered_info.readLine()

                while line is not None:
                    if line.strip() == "":
                        if logger.isErrorEnabled():
                            logger.error(class_name + ": The manifest file '"
                                         + man_file.getName()
                                         + "' has an empty line."
                                         + " Skipped processing the empty line.")
                        line = buffered_info.readLine()
                        continue

                    chopped_string = line.split("~")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": choppedString length: "
                                     + str(len(chopped_string)))

                    extsys = chopped_string[0]
                    service_name = chopped_string[1]
                    xml_file_name = chopped_string[2]

                    xml_file = File(xml_dir + File.separator + xml_file_name)

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": extsys: " + extsys)
                        logger.debug(class_name + ": serviceName: " + service_name)
                        logger.debug(class_name + ": xml file name: " + xml_file.getName())

                    if not xml_file.exists():
                        if logger.isErrorEnabled():
                            logger.error(class_name + ": " + xml_file_name
                                         + " does not exist in source directory "
                                         + xml_dir)
                        line = buffered_info.readLine()
                        continue

                    if not xml_file.isFile():
                        if logger.isErrorEnabled():
                            logger.error(class_name + ": " + xml_file_name
                                         + " is not a file.")
                        line = buffered_info.readLine()
                        continue

                    fi_stream = FileInputStream(xml_file)
                    recovery_service = RecoveryService(xml_file)
                    success = False

                    try:
                        fl_loader = XmlFileLoaderImpl(
                            False, False, is_file_extract,
                            xml_file.getName(), qualified_instance_name)

                        fl_loader.processXMLData(
                            fi_stream, extsys, service_name,
                            recovery_service, None)

                        success = True
                        logger.info(class_name + ": Imported the xml file '"
                                    + xml_file_name + "' from the manifest file '"
                                    + man_file.getName() + "' successfully.")
                    except Exception, e1:
                        if logger.isErrorEnabled():
                            logger.error(class_name
                                         + ": Could not process the xml file '"
                                         + xml_file_name
                                         + "' from the manifest file '"
                                         + man_file.getName()
                                         + "'.\n" + str(e1.getMessage()), e1)
                        line = buffered_info.readLine()
                        continue
                    finally:
                        if fi_stream is not None:
                            fi_stream.close()

                    if success:
                        recovery_service.endRecovery()

                    line = buffered_info.readLine()

                if reader_info is not None:
                    reader_info.close()
                if buffered_info is not None:
                    buffered_info.close()

            except Exception, e3:
                if logger.isErrorEnabled():
                    logger.error(class_name
                                 + ": Exception while processing the manifest '"
                                 + man_file.getName() + "'.\n"
                                 + str(e3.getMessage()), e3)
                continue
            finally:
                if reader_info is not None:
                    reader_info.close()
                if buffered_info is not None:
                    buffered_info.close()

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Deleting the file '"
                                 + man_file.getName() + "'.")
                delete = man_file.delete()
                if not delete:
                    if logger.isErrorEnabled():
                        logger.error(class_name + ": Cannot delete the file '"
                                     + man_file.getName()
                                     + "'. Please delete it manually.")

    finally:
        if created and IntegrationContext.getCurrentContext() is not None:
            IntegrationContext.destroyCurrentContext()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_data()")


def cronAction():
    """Main cron task action - import XML files based on manifest definitions.

    Flow:
    1. Capture qualified instance name from cron task instance
    2. Check isOKToRun (TARGETENABLED + System property)
    3. Get login ID from runas user info
    4. Read ISFILEEXTRACT parameter
    5. Call process_data() to perform the actual import
    """
    global qualified_instance_name, login_id, is_file_extract, is_ok_to_run

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cronAction()")

    # Capture qualified instance name
    try:
        cron_inst = service.getCrontaskInstance()
        qualified_instance_name = (str(cron_inst.getString("crontaskname"))
                                   + "." + str(cron_inst.getString("instancename")))
    except Exception, ex:
        if logger.isErrorEnabled():
            logger.error(class_name + ": Error getting instance name: " + str(ex), ex)

    logger.info(class_name + ": The crontask:" + str(qualified_instance_name) + " started.")

    try:
        # Check if OK to run
        if not is_ok_to_run_check():
            if logger.isDebugEnabled():
                logger.debug(class_name + ": isOKToRun returned False. Skipping.")
            return

        login_id = service.getRunasUserInfo().getLoginID()
        is_file_extract = service.getParamAsBoolean("ISFILEEXTRACT")

        process_data()
    except Exception, e:
        if logger.isErrorEnabled():
            logger.error(class_name + ": The crontask failed to execute. "
                         + str(e.getMessage()), e)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving cronAction()")


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
cronAction()
