# ==============================================================================
# SCRIPT:          TMG_IMPTS_SCTS_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          TMG_TS (Enterprise Service InProcess)
# DESCRIPTION:     ImportTimeSheet TMG_TS inbound processing:
#                  Complex timesheet validation - validates TMG_TSLINELAB/
#                  TMG_TSLINEEXTRA children, sends success/failure emails
#                  with detailed line data, handles MRC transactions with
#                  PO lookup, sets TMG_DESCRIPTION from vendor. Uses
#                  ControlsCache for TMG_BT_ImpTS/TMG_IPSKPEMAIL skip email
#                  list. Has MXServer.sendEMail() calls.
#
# CONVERTED FROM:  tmg.iface.app.tmg_ts.TMG_ImpTS_SCTSInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20110708   X2AKATUK   Copied the file from project pvcs
# 20100206   X2FAWLEY   ES Maximo Production Baseline
# 20120405   X2SCHOUD   CC5044982-13: Redesign the timesheet interface
# 20120417   X2SCHOUD   CC5044982-13: Fixed code to set TMG_DESCRIPTION correctly
# 20130416   X2SGJAYE   MX 7.5 Upgrade: Changed class name, location, updated
#                        processExternalData method signature
# 20130529   X2SCHOUD   MX7.5 Upgrade: Removed the javadoc tags
# 20130801   X2SCHOUD   MX7.5 Upgrade: Cleaned up the code
# 20160108   X2CJCOUR   ALM 4601 - ImportTimeSheet Unknown error. Invalid/Unknown
#                        SMTP host
# 20171026   X2CJCOUR   PPM 34427 - MIF: LRC EXTRA LOAD
# 20210212   X2CJCOUR   PPM 40986 - Enterprise Foundations: MIF: Time Sheets
# 20210604   X2CJCOUR   PPM 40986 - Enterprise Foundations: MIF: Time Sheets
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
from psdi.mbo import SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException, MXSystemException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_IMPTS_SCTS_INPROCESS"

# --- Module-Level State ---
u_info = None


def get_stack_trace(throwable):
    # Converts a Java/Jython exception to a string representation.
    #
    # Args:
    #   throwable: Throwable - the exception to convert
    #
    # Returns:
    #   String - stack trace as string

    import java.io.StringWriter as StringWriter
    import java.io.PrintWriter as PrintWriter
    sw = StringWriter()
    pw = PrintWriter(sw)
    throwable.printStackTrace(pw)
    return sw.toString()


def gather_failure_data():
    # Gathers data for failed timesheets. Returns a list of detail strings
    # about the failing line(s).
    #
    # Returns:
    #   List - list of line detail strings, or None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering gather_failure_data()")

    from java.util import ArrayList
    failure_list = ArrayList()
    owner_mbo = None

    if mbo is not None:
        if mbo.getName().equalsIgnoreCase("TMG_TS"):
            failure_list = None
        elif mbo.getName().equalsIgnoreCase("TMG_TSLINELAB"):
            failure_list.add(
                "CRAFT: " + mbo.getString("TMG_CRAFT")
                + ", LABORCODE: " + mbo.getString("TMG_LABORCODE")
                + ", LINETYPE: " + mbo.getString("TMG_LINETYPE")
                + ", MATERIALTYPE: " + mbo.getString("TMG_MATERIALTYPE")
                + ", PO: " + mbo.getString("TMG_PONUM")
                + ", POLine number: " + str(mbo.getInt("TMG_POLINENUM"))
                + ", WORK ORDER: " + mbo.getString("TMG_REFWO")
                + ", Regular Hrs: " + mbo.getString("TMG_REGULARHRS")
                + ", SKILL LEVEL: " + mbo.getString("TMG_SKILLLEVEL")
                + ", START DATE: " + str(mbo.getDate("TMG_STARTDATE")))
        elif mbo.getName().equalsIgnoreCase("TMG_TSADDR"):
            owner_mbo = mbo.getOwner()

            if owner_mbo.getName().equalsIgnoreCase("TMG_TSLINELAB"):
                failure_list.add(
                    "ADDER TYPE: " + mbo.getString("TMG_ADDRTYPE")
                    + ", QUANTITY: " + mbo.getString("TMG_QTY")
                    + ", CRAFT: " + owner_mbo.getString("TMG_CRAFT")
                    + ", LABORCODE: " + owner_mbo.getString("TMG_LABORCODE")
                    + ", LINETYPE: " + owner_mbo.getString("TMG_LINETYPE")
                    + ", MATERIALTYPE: " + owner_mbo.getString("TMG_MATERIALTYPE")
                    + ", PO: " + owner_mbo.getString("TMG_PONUM")
                    + ", POLine number: " + str(owner_mbo.getInt("TMG_POLINENUM"))
                    + ", WORK ORDER: " + owner_mbo.getString("TMG_REFWO")
                    + ", Regular Hrs: " + owner_mbo.getString("TMG_REGULARHRS")
                    + ", SKILL LEVEL: " + owner_mbo.getString("TMG_SKILLLEVEL")
                    + ", START DATE: " + str(owner_mbo.getDate("TMG_STARTDATE")))
            else:
                failure_list.add(
                    "ADDER TYPE: " + mbo.getString("TMG_ADDRTYPE")
                    + ", QUANTITY: " + mbo.getString("TMG_QTY"))
    else:
        failure_list = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving gather_failure_data()")

    return failure_list


def send_email(message, msg_details, data, ts_num, failure_list):
    # Sends email at the email id sent in the transaction.
    # Sends success or failure email with detailed transaction data.
    #
    # Args:
    #   message: String - status message (SUCCESS or error description)
    #   msg_details: String - additional failure details
    #   data: StructureData - the inbound structure data
    #   ts_num: String - timesheet number (for success)
    #   failure_list: List - list of failure line details (for failure)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_email()")

    po_num = None
    site_id = None
    org_id = None
    contr_inv_num = None
    job_num = None
    email_subject = None
    url = None
    file_name = None
    trigger_sys_id = None
    lines = 0
    adders = 0
    skip_email_list = ControlsCache.getInstance().getListControl(
        "TMG_BT_ImpTS", "TMG_IPSKPEMAIL")

    # Navigate to parent if current is a child record
    if data.getCurrentData().getName().equalsIgnoreCase("TMG_TSLINELAB"):
        data.setParentAsCurrent()
    elif data.getCurrentData().getName().equalsIgnoreCase("TMG_TSLINEEXTRA"):
        data.setParentAsCurrent()
    elif data.getCurrentData().getName().equalsIgnoreCase("TMG_TSADDR"):
        data.setParentAsCurrent()
        data.setParentAsCurrent()

    to = data.getCurrentDataAsString("TMG_EMAIL")
    from_addr = MicUtil.getFromEmail()
    trigger_sys_id = data.getCurrentDataAsString("TMG_TRIGGERSYSID")

    if not skip_email_list.contains(trigger_sys_id):

        if not data.isCurrentDataNull("TMG_PONUM"):
            po_num = data.getCurrentDataAsString("TMG_PONUM")
        if not data.isCurrentDataNull("SITEID"):
            site_id = data.getCurrentDataAsString("SITEID")
        if not data.isCurrentDataNull("ORGID"):
            org_id = data.getCurrentDataAsString("ORGID")
        if not data.isCurrentDataNull("TMG_CONTRINVOICENUM"):
            contr_inv_num = data.getCurrentDataAsString("TMG_CONTRINVOICENUM")
        if not data.isCurrentDataNull("TMG_JOBNUM"):
            job_num = data.getCurrentDataAsString("TMG_JOBNUM")
        if not data.isCurrentDataNull("TMG_URL"):
            url = data.getCurrentDataAsString("TMG_URL")
            # Extract filename from path (replaceAll(".*\\\\", ""))
            import re
            file_name = re.sub(r'.*\\\\', '', str(url))

        email_body = ""

        if message.equalsIgnoreCase("SUCCESS"):
            email_subject = "Timesheet created successfully " \
                + "in Maximo for the file '" + str(file_name) + "'"

            ts_adders_set = primaryMbo.getMboSet("TMG_TS_TSADDR")
            if not ts_adders_set.isEmpty():
                adders = ts_adders_set.count()
            if ts_adders_set is not None:
                ts_adders_set.close()

            ts_lines_set = primaryMbo.getMboSet("TMG_TSLINE")
            if not ts_lines_set.isEmpty():
                lines = ts_lines_set.count()
            if ts_lines_set is not None:
                ts_lines_set.close()

            email_body += "Timesheet '" + str(ts_num) + "' with '" \
                + str(lines) + "' line(s)"
            if adders == 0:
                email_body += " created successfully in Maximo for the" \
                    + " following transaction: \n\n"
            else:
                email_body += " and '" + str(adders) \
                    + "' adder(s) created successfully in Maximo for" \
                    + " the following transaction: \n\n"

            email_body += "File = " + str(url) + "\n"
            email_body += "PO = " + str(po_num) + ", "
            email_body += "SITE = " + str(site_id) + ", "
            email_body += "ORG = " + str(org_id) + ", "
            email_body += "CONTRACTOR INVOICE = " + str(contr_inv_num) + ", "
            email_body += "JOB = " + str(job_num)
        else:
            email_subject = "Failed to create the timesheet " \
                + "in Maximo for the file '" + str(file_name) + "'"
            email_body += "Failed to create the timesheet in Maximo " \
                + "for the following transaction: \n\n"
            email_body += "File = " + str(url) + "\n"
            email_body += "PO = " + str(po_num) + ", "
            email_body += "SITE = " + str(site_id) + ", "
            email_body += "ORG = " + str(org_id) + ", "
            email_body += "CONTRACTOR INVOICE = " + str(contr_inv_num) + ", "
            email_body += "JOB = " + str(job_num)

            if failure_list is not None and failure_list.size() > 0:
                email_body += "\n\n"
                email_body += "The error occured at the following line(s): \n"
                for i in range(failure_list.size()):
                    email_body += str(failure_list.get(i))
                    email_body += "\n"

            email_body += "\n\n"
            email_body += "Please look at the failure reason below," \
                + " fix the data, and resubmit the whole file."
            email_body += "\n\nFailure reason: \n"
            email_body += str(message)
            email_body += "\n\nAdditional failure details: \n"
            email_body += str(msg_details)

        MXServer.sendEMail(to, from_addr, email_subject, email_body)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving send_email()")


def check_additional_rules():
    # Updates the TMG_DESCRIPTION field. If description is null in
    # incoming data, sets TMG_DESCRIPTION with vendor name from
    # TMG_TSCOMP relationship.

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_additional_rules()")

    vendor_mbo_set = None

    if struc.isCurrentDataNull("DESCRIPTION") \
            and not struc.isCurrentDataNull("TMG_PONUM"):
        if primaryMbo is not None:
            vendor_mbo_set = primaryMbo.getMboSet("TMG_TSCOMP")
            if not vendor_mbo_set.isEmpty():
                primaryMbo.setValue("TMG_DESCRIPTION",
                    vendor_mbo_set.getMbo(0).getString("NAME"))

        if vendor_mbo_set is not None:
            vendor_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_additional_rules()")


def process_external_data(data):
    # Main processing method. Validates timesheet children exist,
    # checks email requirements, handles MRC PO lookups, calls
    # base processing, and sends success/failure emails.
    #
    # Args:
    #   data: StructureData - the inbound structure data

    global u_info

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    u_info = userInfo
    skip_email_list = ControlsCache.getInstance().getListControl(
        "TMG_BT_ImpTS", "TMG_IPSKPEMAIL")
    should_send_email = False

    try:
        if data.getChildrenData("TMG_TSLINELAB").isEmpty() \
                and data.getChildrenData("TMG_TSLINEEXTRA").isEmpty():
            raise Exception("Timesheet with 0 lines is not allowed")

        if not data.isCurrentDataNull("TMG_TRIGGERSYSID") \
                and not skip_email_list.contains(
                    data.getCurrentDataAsString("TMG_TRIGGERSYSID")) \
                and data.isCurrentDataNull("TMG_EMAIL"):
            raise MXApplicationException("iface", "timesheetnullemailid")

        if not data.isCurrentDataNull("TMG_TRIGGERSYSID") \
                and not skip_email_list.contains(
                    data.getCurrentDataAsString("TMG_TRIGGERSYSID")) \
                and not data.isCurrentDataNull("TMG_EMAIL"):
            should_send_email = True

        # MRC transaction processing - PO lookup
        if not data.isCurrentDataNull("TMG_TRIGGERSYSID") \
                and data.getCurrentDataAsString("TMG_TRIGGERSYSID") \
                    .equalsIgnoreCase("MRC"):

            str_site_id = data.getCurrentDataAsString("SITEID")
            str_order_unit = None
            str_po_line_num = None
            po_mbo_set = MXServer.getMXServer().getMboSet("PO", u_info)

            sqlf = SqlFormat(u_info, "ponum=:1 and siteid=:2 and status = 'APPR'")
            sqlf.setObject(1, "PO", "ponum",
                data.getCurrentDataAsString("TMG_PONUM"))
            sqlf.setObject(2, "PO", "siteid", str_site_id)
            po_mbo_set.setWhere(sqlf.format())
            po_mbo = po_mbo_set.moveFirst()

            po_line_mbo_set = None
            po_line_mbo = None

            if po_mbo is not None:
                data.setCurrentData("TMG_WFPERSON", po_mbo.getString("PO1"))

                # For MRC transactions there is only 1 POLINE for a given PONUM
                po_line_mbo_set = po_mbo.getMboSet("POLINE")
                po_line_mbo = po_line_mbo_set.moveFirst()

                if po_line_mbo is not None:
                    str_order_unit = po_line_mbo.getString("ORDERUNIT")
                    str_po_line_num = po_line_mbo.getString("POLINENUM")

            if not data.getChildrenData("TMG_TSLINEEXTRA").isEmpty():
                extra_lines = data.getChildrenData("TMG_TSLINEEXTRA")

                for i in range(extra_lines.size()):
                    data.setAsCurrent(extra_lines, i)
                    data.setCurrentData("TMG_ORDERUNIT", str_order_unit)
                    data.setCurrentData("TMG_POLINENUM", str_po_line_num)

            if po_mbo_set is not None:
                po_mbo_set.close()
            if po_line_mbo_set is not None:
                po_line_mbo_set.close()

        # Base processing is handled by the framework after this script
        # On success, send success email
        if should_send_email:
            ts_num = ""
            if primaryMbo is not None:
                ts_num = primaryMbo.getString("TMG_TSNUM")
            send_email("SUCCESS", "", data, ts_num, None)

    except Exception, e1:
        if logger.isDebugEnabled():
            logger.debug("Validation Error captured in " + class_name
                + ".process_external_data()")
        exception_msg = str(e1).replace("Exception: ", "", 1)

        try:
            failure_list = gather_failure_data()
            if should_send_email:
                send_email(exception_msg, get_stack_trace(e1), data, "",
                    failure_list)
        except Exception, e2:
            msg = str(e2)
            if "Could not conect to SMTP host" in msg \
                    or "Unknown SMTP host" in msg:
                params = [msg]
                raise MXApplicationException("iface", "MailServerError", params)

            if isinstance(e2, MXApplicationException):
                raise

            raise MXSystemException("system", "unknownerror", e2)

        if isinstance(e1, MXApplicationException):
            raise

        if mxTrans is not None:
            mxTrans.clear()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_external_data()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a MicSetIn InProcess script (processExternalData +
# checkAdditionalRules equivalent).
# Implicit variables available in Enterprise Service InProcess scripts:
#   irData      - StructureData for the inbound record (processExternalData)
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   mxTrans     - MXTransaction for the current processing
#   mbo         - The current MBO being processed
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # Phase 1: processExternalData - validation, MRC PO lookup, email
    process_external_data(irData)

    # Phase 2: checkAdditionalRules - set TMG_DESCRIPTION from vendor
    check_additional_rules()

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException raised - group = '"
            + error_group + "', key = '" + error_key + "'")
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
# 3. Name: ImportTimeSheet (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData + checkAdditionalRules)
# 5. Object Structure: MXSCTS
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.tmg_ts.TMG_ImpTS_SCTSInProcess
# which extended MicSetIn.
#
# The processExternalData logic validates timesheet children, checks email
# requirements, handles MRC PO lookups, and sends success/failure emails.
# The checkAdditionalRules sets TMG_DESCRIPTION from vendor name.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_IMPTS_SCTS_INPROCESS",
    "description": "ImportTimeSheet TMG_TS inbound InProcess - timesheet validation, MRC PO lookup, email",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
