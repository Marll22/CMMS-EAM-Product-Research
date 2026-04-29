# ==============================================================================
# SCRIPT:          CRONTASK_SC_MIFMAXIMOINTMONCRONTASK
# LP:              N/A (CronTask - configured in Maximo Cron Task Setup)
# OBJECT:          CRONTASK
# DESCRIPTION:     Integration monitor cron task that triggers TMG_MXINTMON
#                  transactions. Supports two trigger methods:
#                  U (Update) - Toggles RECFLAG, increments TRANSMITCOUNTER,
#                               optionally sends email notifications on failures.
#                  E (Export) - Exports data via MicServiceRemote.exportData.
#                  Includes day-of-week and time-range scheduling controls.
#                  Processes records in batches up to TXN_COUNT.
#
# CONVERTED FROM:  tmg.iface.util.TMG_MIFMaximoIntMonCronTask
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20161008   X2SCHOUD   Renamed the java class 'TMG_MXIntMonCron.java' and added
#                        new functionality as described in PPM32264.
# 20160902   X2SCHOUD   PPM32264: Consolidated the multiple emails into one
#                        email. Also added the description for Cron Task
#                        parameters.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from java.text import SimpleDateFormat
from java.util import Calendar
from java.util import Date

from psdi.iface.mic import ExtSystemCache
from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.integration")
class_name = "CRONTASK_SC_MIFMAXIMOINTMONCRONTASK"


def get_parameters():
    """Reference documentation for cron task parameters.
    In MAS 9 automation script context, parameters are configured in
    Cron Task Setup, not programmatically.

    Parameters:
        DAYS_TO_RUN        - Format: toggle,dayList (e.g., '1,0111110' = Mon-Fri)
                             Toggle 0=disabled, 1=enabled. DayList: 7 chars Sun-Sat
        EMAIL_ADDRESS      - Email address for failure notifications
        EMAIL_SEND         - Enable email (0=disabled, 1=enabled)
        EXTSYS_INCLUDE     - Comma-separated list of external system names to monitor
        NOTIFY_MOD         - Notification frequency modulator (integer)
        TIME_RANGE_TO_RUN  - Format: toggle,startHHMM,endHHMM (e.g., '1,0800,1700')
        TRIGGER_METHOD     - 'U' (update MBO) or 'E' (export data)
        TXN_COUNT          - Number of transactions to process per execution
    """
    pass


def get_cron_name():
    """Get the cron task name from the cron task instance.

    Returns:
        The cron task name string.
    """
    try:
        return service.getCrontaskInstance().getString("crontaskname")
    except Exception, ex:
        if logger.isErrorEnabled():
            logger.error(class_name + ": Error getting cron name: " + str(ex), ex)
        return "UNKNOWN"


def skip_processing(calendar):
    """Determine whether the current execution should be skipped.

    Checks both day-of-week and time-range constraints from cron task parameters.

    Args:
        calendar: java.util.Calendar instance for the current time.

    Returns:
        True if processing should be skipped, False if it should proceed.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering skip_processing()")

    result = not (is_valid_day(calendar) and is_valid_time_range(calendar))

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving skip_processing() = " + str(result))

    return result


def is_valid_day(calendar):
    """Check if the current day of week is enabled for execution.

    Reads the DAYS_TO_RUN parameter with format 'toggle,dayList'.
    When toggle is '0', all days are valid.
    When toggle is '1', dayList is a 7-character string (Sunday=index 0 through
    Saturday=index 6) where '1' means enabled and '0' means disabled.

    Args:
        calendar: java.util.Calendar instance for the current time.

    Returns:
        True if the cron task should run today, False otherwise.

    Raises:
        Exception: If DAYS_TO_RUN parameter is missing or malformed.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering is_valid_day()")

    cron_name = get_cron_name()
    days_to_run = service.getParamAsString("DAYS_TO_RUN")
    current_day_of_week = calendar.get(Calendar.DAY_OF_WEEK)

    if days_to_run is None:
        raise Exception(
            "The Cron Task parameter DAYS_TO_RUN in the Cron Task '"
            + cron_name + "' does not have any value.")

    days_to_run_array = days_to_run.split(",")

    if len(days_to_run_array) == 0:
        raise Exception(
            "The Cron Task parameter DAYS_TO_RUN in the Cron Task '"
            + cron_name + "' is not set correctly.")

    day_toggle = days_to_run_array[0]

    if day_toggle is None:
        raise Exception(
            "The Cron Task parameter DAYS_TO_RUN in the Cron Task '"
            + cron_name + "' is not set correctly.")

    if day_toggle == "0":
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Day toggle disabled, all days valid")
        return True

    if day_toggle == "1":
        day_list = days_to_run_array[1]
        if day_list is None:
            raise Exception(
                "The Day List in the Cron Task parameter DAYS_TO_RUN in the Cron Task '"
                + cron_name + "' is null.")

        if day_list == "1111111":
            if logger.isDebugEnabled():
                logger.debug(class_name + ": All days enabled")
            return True

        if day_list == "0111110":
            # Weekdays only: Calendar.SUNDAY=1, Calendar.SATURDAY=7
            if current_day_of_week == 1 or current_day_of_week == 7:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Weekend - not valid")
                return False
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Weekday - valid")
            return True

        # General case: check specific day character
        day_value = day_list[current_day_of_week - 1]
        if day_value == "1":
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Day " + str(current_day_of_week) + " is enabled")
            return True
        elif day_value == "0":
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Day " + str(current_day_of_week) + " is disabled")
            return False
        else:
            raise Exception(
                "The Day List in the Cron Task parameter DAYS_TO_RUN in the Cron Task '"
                + cron_name
                + "' has incorrect value. The value can either be 1 or 0.")

    raise Exception(
        "The toggle in the Cron Task parameter DAYS_TO_RUN in the Cron Task '"
        + cron_name + "' is neither 0 nor 1.")


def is_valid_time_range(calendar):
    """Check if the current time falls within the configured time range.

    Reads the TIME_RANGE_TO_RUN parameter with format 'toggle,startHHMM,endHHMM'.
    When toggle is '0', all times are valid.
    When toggle is '1', checks if current time is between start and end times.

    Args:
        calendar: java.util.Calendar instance for the current time.

    Returns:
        True if the current time is within the allowed range, False otherwise.

    Raises:
        Exception: If TIME_RANGE_TO_RUN parameter is missing or malformed.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering is_valid_time_range()")

    cron_name = get_cron_name()
    time_range_to_run = service.getParamAsString("TIME_RANGE_TO_RUN")

    if time_range_to_run is None:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": TIME_RANGE_TO_RUN is null, returning False")
        return False

    time_range_array = time_range_to_run.split(",")

    if len(time_range_array) == 0:
        raise Exception(
            "The Cron Task parameter TIME_RANGE_TO_RUN in the Cron Task '"
            + cron_name + "' is not set correctly.")

    time_toggle = time_range_array[0]
    start_time_range = time_range_array[1]
    end_time_range = time_range_array[2]

    if time_toggle is None or start_time_range is None or end_time_range is None:
        raise Exception(
            "The Cron Task parameter TIME_RANGE_TO_RUN in the Cron Task '"
            + cron_name + "' is not set correctly.")

    if time_toggle == "0":
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Time toggle disabled, all times valid")
        return True

    if time_toggle == "1":
        date_format1 = SimpleDateFormat("M/dd/yyyy")
        date_format2 = SimpleDateFormat("M/dd/yyyy HHmm")
        current_date = calendar.getTime()

        start_date_time = date_format2.parse(
            date_format1.format(current_date) + " " + start_time_range)
        end_date_time = date_format2.parse(
            date_format1.format(current_date) + " " + end_time_range)

        current_time = current_date.getTime()
        start_time = start_date_time.getTime()
        end_time = end_date_time.getTime()

        if (current_time - start_time) >= 0 and (current_time - end_time) <= 0:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Current time is within range")
            return True

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Current time is outside range")
        return False

    raise Exception(
        "The toggle in the Cron Task parameter TIME_RANGE_TO_RUN in the Cron Task '"
        + cron_name + "' is neither 0 nor 1.")


def trigger_int_mon_records(int_mon_mbo_set, txn_processed, break_point,
                            mx_server, ext_sys_list, ntfy_mod, send_email,
                            email_to, email_from, env_name, trigger_method):
    """Process TMG_MXINTMON records to trigger integration monitor transactions.

    For trigger method 'U' (Update):
    - If RECFLAG is true: reset to false, set TRANSMITCOUNTER to 1, save
    - If RECFLAG is false: increment TRANSMITCOUNTER, optionally build email body
      when counter exceeds notification modulator threshold

    For trigger method 'E' (Export):
    - Look up publish channel for the external system
    - Export data via MicServiceRemote.exportData

    At the end, if email body was built, sends consolidated email notification.

    Args:
        int_mon_mbo_set: MboSetRemote for TMG_MXINTMON records
        txn_processed: Count of already processed transactions
        break_point: Maximum records to process in this call
        mx_server: MXServer instance
        ext_sys_list: Comma-separated external system names
        ntfy_mod: Notification modulator value
        send_email: Boolean whether to send email
        email_to: Destination email address
        email_from: Source email address
        env_name: Environment name for email subject
        trigger_method: 'U' for update, 'E' for export

    Returns:
        Updated txn_processed count.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering trigger_int_mon_records()")

    int_mon_mbo = None
    iface_name = None
    email_body = ""
    email_body_exists = False
    max_ext_iface_out_mbo_set = None

    try:
        i = 0
        int_mon_mbo = int_mon_mbo_set.getMbo(i)

        while int_mon_mbo is not None:
            if i >= break_point:
                break

            ext_sys = int_mon_mbo.getString("EXTSYSNAME")
            ext_sys_included = False
            ext_sys_array = ext_sys_list.split("\\s*,\\s*")

            for temp_extsys in ext_sys_array:
                if ext_sys.equalsIgnoreCase(temp_extsys.strip()):
                    ext_sys_included = True
                    break

            if not ext_sys_included:
                if logger.isErrorEnabled():
                    logger.error("The external system '" + ext_sys
                                 + "' is not included in the Cron Task Parameter"
                                 + " EXTSYS_INCLUDE. Can't trigger the data for"
                                 + " this external system.")
                int_mon_mbo = None
                txn_processed = txn_processed + 1
                i = i + 1
                int_mon_mbo = int_mon_mbo_set.getMbo(i)
                continue

            # ---------------------------------------------------------------
            # Trigger Method U: Update RECFLAG and TRANSMITCOUNTER
            # ---------------------------------------------------------------
            if trigger_method.equalsIgnoreCase("U"):
                rec_flag = int_mon_mbo.getBoolean("RECFLAG")

                if rec_flag:
                    # Response received - reset counter
                    int_mon_mbo.setValue("RECFLAG", "0")
                    int_mon_mbo.setValue("TRANSMITCOUNTER", "1")
                    int_mon_mbo.setValue("SENDDATETIMESTAMP", mx_server.getDate())
                    int_mon_mbo_set.save()
                    int_mon_mbo_set.commit()
                else:
                    # No response - increment counter, optionally email
                    tmit_ctr = int_mon_mbo.getInt("TRANSMITCOUNTER")
                    tmit_ctr = tmit_ctr + 1
                    int_mon_mbo.setValue("TRANSMITCOUNTER", tmit_ctr)
                    int_mon_mbo.setValue("SENDDATETIMESTAMP", mx_server.getDate())

                    if send_email:
                        if tmit_ctr < ntfy_mod or (tmit_ctr % ntfy_mod) == 0:
                            ext_sys_info = ExtSystemCache.getInstance().getExtSystemInfo(ext_sys)

                            if ext_sys_info is None:
                                if logger.isErrorEnabled():
                                    logger.error(
                                        "Could not find the external system '"
                                        + ext_sys
                                        + "' in MAXEXTSYSTEM cache."
                                        + " Please check this value in TMG_MXINTMON table.")
                                int_mon_mbo = None
                                txn_processed = txn_processed + 1
                                i = i + 1
                                int_mon_mbo = int_mon_mbo_set.getMbo(i)
                                continue

                            rec_date = int_mon_mbo.getDate("RECDATETIMESTAMP")
                            email_content1 = mx_server.getMessage(
                                "iface", "tmg_intmon_content1", None)
                            email_content2 = mx_server.getMessage(
                                "iface", "tmg_intmon_content2", None)
                            email_content3 = mx_server.getMessage(
                                "iface", "tmg_intmon_content3", None)

                            seqout = ext_sys_info.getQueueNameOut()
                            seqin = ext_sys_info.getQueueNameInSeq()
                            cqin = ext_sys_info.getQueueNameInCont()

                            qin = seqin if seqin is not None and len(seqin) > 0 else cqin

                            email_content1 = email_content1.replace("#1", seqout)
                            email_content2 = email_content2.replace("#1", qin)
                            email_content3 = email_content3.replace("#1", str(rec_date))

                            email_body = (email_body + email_content1 + "\n"
                                          + email_content2 + "\n"
                                          + email_content3 + "\n\n")
                            email_body_exists = True

                    int_mon_mbo_set.save()
                    int_mon_mbo_set.commit()

            # ---------------------------------------------------------------
            # Trigger Method E: Export data
            # ---------------------------------------------------------------
            elif trigger_method.equalsIgnoreCase("E"):
                if iface_name is None or len(iface_name) == 0:
                    max_ext_iface_out_mbo_set = mx_server.getMboSet(
                        "MAXEXTIFACEOUT", service.getRunasUserInfo())
                    max_ext_iface_out_mbo_set.setWhere(
                        "extsysname = '" + ext_sys + "'")

                    if not max_ext_iface_out_mbo_set.isEmpty():
                        iface_name = max_ext_iface_out_mbo_set.getMbo(0).getString("ifacename")
                    else:
                        if logger.isErrorEnabled():
                            logger.error(
                                "There is no publish channel associated with"
                                + " the external system '" + ext_sys + "'.")
                        int_mon_mbo = None
                        txn_processed = txn_processed + 1
                        i = i + 1
                        int_mon_mbo = int_mon_mbo_set.getMbo(i)
                        continue

                mic_service = MXServer.getMXServer().lookup("MIC")
                mic_service.exportData(
                    iface_name, ext_sys,
                    "tmg_mxintmonid = '" + str(int_mon_mbo.getUniqueIDValue()) + "'",
                    service.getRunasUserInfo(), 1)

            int_mon_mbo = None
            txn_processed = txn_processed + 1
            i = i + 1
            int_mon_mbo = int_mon_mbo_set.getMbo(i)

        # Send consolidated email if needed
        if send_email and email_body_exists:
            email_subject = mx_server.getMessage("iface", "tmg_intmon_subject", None)

            if env_name is not None:
                email_subject = email_subject.replace("#1", env_name)
            else:
                email_subject = email_subject.replace("#1", "Unknown Instance")

            MXServer.sendEMail(email_to, email_from, email_subject, email_body)

    finally:
        if int_mon_mbo_set is not None:
            int_mon_mbo_set.cleanup()
        if max_ext_iface_out_mbo_set is not None:
            max_ext_iface_out_mbo_set.cleanup()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving trigger_int_mon_records()")

    return txn_processed


def cronAction():
    """Main cron task action - trigger TMG_MXINTMON integration monitor transactions.

    Flow:
    1. Check day/time scheduling constraints (skipProcessing)
    2. Read cron task parameters (TXN_COUNT, NOTIFY_MOD, email settings, etc.)
    3. Validate required parameters (EXTSYS_INCLUDE, TRIGGER_METHOD)
    4. Loop processing TMG_MXINTMON records until TXN_COUNT is reached:
       a. Fetch TMG_MXINTMON ordered by ID ascending
       b. Calculate breakPoint based on remaining transactions needed
       c. Call trigger_int_mon_records() to process batch
       d. Cleanup MboSet and repeat if more transactions needed
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cronAction()")

    calendar = None
    int_mon_mbo_set = None
    mbo_count = 0
    txn_needed = 0
    email_to = None
    email_from = None
    ext_sys_list = None
    mea_global_dir = None
    env_name = None
    ntfy_mod = 0
    send_email = False
    trigger_method = None
    txn_processed = 0
    break_point = 0

    try:
        mx_server = MXServer.getMXServer()
        calendar = Calendar.getInstance()
        cron_name = get_cron_name()

        # Check scheduling constraints
        if skip_processing(calendar):
            if logger.isDebugEnabled():
                logger.debug("The current run of the Cron Task '"
                             + cron_name
                             + "' will be skipped as per the criteria defined"
                             + " in the Cron Task")
                logger.debug(class_name + ": Leaving cronAction()")
            return

        txn_needed = service.getParamAsInt("TXN_COUNT")
        ntfy_mod = service.getParamAsInt("NOTIFY_MOD")
        send_email = service.getParamAsBoolean("EMAIL_SEND")
        ext_sys_list = service.getParamAsString("EXTSYS_INCLUDE")
        email_from = mx_server.getConfig().getProperty("mxe.int.adminfromemail")
        email_to = service.getParamAsString("EMAIL_ADDRESS")
        trigger_method = service.getParamAsString("TRIGGER_METHOD")
        mea_global_dir = mx_server.getConfig().getProperty("mxe.int.globaldir")

        # Get environment name from meaglobaldir
        if mea_global_dir is not None and len(mea_global_dir) > 0:
            # Extract environment name by removing path components
            from java.lang import String
            env_name = String(mea_global_dir).replaceAll(
                "\\/.*(maxapps\\/)|\\/mea\\-globaldir.*", "")

        # Validate required parameters
        if ext_sys_list is None or len(ext_sys_list) == 0:
            raise Exception(
                "The Cron Task parameter EXTSYS_INCLUDE in the Cron Task '"
                + cron_name + "' does not have any value.")

        if trigger_method is None or len(trigger_method) == 0:
            raise Exception(
                "The Cron Task parameter TRIGGER_METHOD in the Cron Task '"
                + cron_name + "' does not have any value.")

        # Process records in loop until TXN_COUNT is reached
        while True:
            if int_mon_mbo_set is not None:
                int_mon_mbo_set.cleanup()

            int_mon_mbo_set = mx_server.getMboSet(
                "TMG_MXINTMON", service.getRunasUserInfo())
            int_mon_mbo_set.setOrderBy("TMG_MXINTMONID asc")
            mbo_count = int_mon_mbo_set.count()
            break_point = 0

            if (txn_needed - txn_processed) > mbo_count:
                break_point = mbo_count
            else:
                break_point = txn_needed - txn_processed

            txn_processed = trigger_int_mon_records(
                int_mon_mbo_set, txn_processed, break_point, mx_server,
                ext_sys_list, ntfy_mod, send_email, email_to, email_from,
                env_name, trigger_method)

            if int_mon_mbo_set is not None:
                int_mon_mbo_set.cleanup()

            if txn_processed >= txn_needed:
                break

    except Exception, e:
        if logger.isErrorEnabled():
            logger.error("The Cron Task '" + str(get_cron_name())
                         + "' failed with the following exception: " + str(e), e)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving cronAction()")


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
cronAction()
