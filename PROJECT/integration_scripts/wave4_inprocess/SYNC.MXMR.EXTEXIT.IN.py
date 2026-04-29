# ==============================================================================
# SCRIPT:          TMG_MR_MRINPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          MR (Enterprise Service InProcess)
# DESCRIPTION:     SndMR MR inbound processing:
#                  Complex MR processing - sets MR status to APPR when
#                  conditions met, sends email notifications for errors,
#                  validates item/storeroom/site combinations. Has response
#                  table TMG_MR_RETURN_MSG (TMG_SMMRRESPONSE). Uses
#                  StatefulMicSetIn (stateful processing). Contains email
#                  sending via MXServer.sendEMail(). Handles JETS/TEAMS
#                  material request transactions with Add/Refresh/Cancel
#                  action codes.
#
# CONVERTED FROM:  tmg.iface.app.mr.TMG_MR_MRInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20081014   X2WDING    Created
# 20100414   X2MANORT   Added return message
# 20100426   X2MANORT   Commented out skip trans as per Shay Thompson
# 20100428   X2WDING    TR018040 - Sending email notification to MEA Admin once
#                        there's an error due to sqout not working when using cqin
# 20100509   X2DCKING   TR018288 - Invalid data still posting
# 20100624   X2WDING    TR019237 - need to add TEAMS/JETS email address
# 20100721   X2GPARAS   TR019497 (CC4499666-1) - JETS interface data problem
# 20110620   X2SCHOUD   CC4699620-1: Moved code from TMG_MXSMRUser
# 20110804   X2SCHOUD   TR022056/CC4699620-1: Modified for refresh transaction
# 20120601   X2SCHOUD   5236064-1: Reject refresh for PRIYA status MR
# 20130426   X2SGJAYE   MX 7.5 Upgrade: Changed class name, location
# 20130607   X2RKGUPT   MX7.5 Upgrade: Removed javadoc tags, changed SCInvUtil
# 20130725   X2SCHOUD   Removed compilation error related to else statement
# 20140324   X2GPARAS   ALM-2058: JETS MR for item not set-up at storeroom
# 20141009   X2GPARAS   ALM3257: MX7.5 JETS to Maximo MR Integration Errors
# 20160325   X2CJCOUR   PPM 30881 - Update TEAMs to MAXIMO Interface
# 20161025   X2SCHOUD   PPM30734: Changes to exception handling logic
# 20170125   X2CJCOUR   PPM 33338 - Update TMG_MESSAGEDATETIME
# 20171009   X2CJCOUR   PPM 34324 - Add Logic to Legacy Item Translation
# 20200911   X2AKATUK   PPM 40990 - Removed ORGID from GLACCT logic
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
from psdi.mbo import SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException, MXException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_MR_MRINPROCESS"

# --- Module-Level State ---
org_id = None
loc = None
trigger_sys_id = None
job_id = None
action_code = None
requested_for = None
requested_by = None
inv_order_unit = None
item_issue_unit = None
s_err = None
site_id = None
cancel_mr_during_refresh = False
mr_set_ref = None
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


def send_email(error, stack_trace):
    # Sends error email notification to JETS/TEAMS email box.
    #
    # Args:
    #   error: String - error message
    #   stack_trace: String - exception stack trace

    global job_id, org_id, requested_by

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_email()")

    to = None
    from_addr = None
    email_subject = "MaterialRequest failed"

    try:
        to = MicUtil.getMaxVar("MAINTEMAIL", org_id, None)
        from_addr = MicUtil.getFromEmail()

        email_body = "The following Material Request interface " \
            + "transaction failed in Maximo: \n"
        email_body += "JOBID = " + str(job_id)
        email_body += ", "
        email_body += "ORGID = " + str(org_id)
        email_body += ", "
        email_body += "REQUESTEDBY = " + str(requested_by)
        email_body += "\n\nThe reason for failure is: \n"
        email_body += str(error)
        email_body += "\n\nAdditional details: \n"
        email_body += str(stack_trace)

        MXServer.sendEMail(to, from_addr, email_subject, email_body)
    except Exception, exception1:
        msg = str(exception1)
        if "MessagingException" in msg or "Could not" in msg or "Unknown SMTP" in msg:
            logger.info("Could not send email to JETS/TEAMS email box for "
                + "jobId '" + str(job_id) + "'. Following exception received: \n"
                + msg)
        elif isinstance(exception1, MXException):
            raise MXApplicationException("iface", "tmg_mxsmr-error_email", exception1)
        else:
            logger.info("Could not send email to JETS/TEAMS email box for "
                + "jobId '" + str(job_id) + "'. Following exception received: \n"
                + msg)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting send_email()")


def send_special_email(items_list, email_type):
    # Sends email either to storeroom person or JETS/TEAMS email box
    # depending on the type of invalid item condition.
    #
    # Args:
    #   items_list: List - list of item detail strings
    #   email_type: String - type indicator (BADITEM, OBSINVITEM, INVALIDINVITEM, BADQTY)

    global job_id, org_id, requested_by, requested_for, loc, site_id, u_info

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_special_email()")

    to = None
    from_addr = MicUtil.getFromEmail()
    email_subject = "MaterialRequest failed: "
    email_content1 = None
    email_content2 = None

    try:
        email_body = "The following Material Request interface " \
            + "transaction failed in Maximo: \n"
        email_body += "JOBID = " + str(job_id)
        email_body += ", "
        email_body += "ORGID = " + str(org_id)
        email_body += ", "
        email_body += "REQUESTEDBY = " + str(requested_by)
        email_body += "\n\nThe reason for failure is: \n"

        if email_type == "INVALIDINVITEM":
            to = get_email_addr_from_storeloc(loc, site_id, u_info)
            if to is None:
                to = MicUtil.getMaxVar("CENTRALSTOREEMAIL", None, None)
        else:
            to = MicUtil.getMaxVar("MAINTEMAIL", org_id, None)

        if email_type == "INVALIDINVITEM":
            email_subject = email_subject + "Invalid inventory item(s) requested"
            email_content1 = "Some requested item(s) are not set-up to be " \
                + "stocked at Storeroom '" + str(loc) + "'. The requested " \
                + "item(s) that are not stocked at Storeroom are as following :: "
            email_content2 = "These items need to be ordered to complete this " \
                + "job. Please add these items to your storeroom " \
                + "and order, or contact '" + str(requested_for) \
                + "' for further instructions."

        if email_type == "OBSINVITEM":
            email_subject = email_subject + "Obsolete inventory item(s) requested"
            email_content1 = "This material request has been rejected because " \
                + "the following item(s) are obsolete in Maximo Inventory:: "

        if email_type == "BADITEM":
            email_subject = email_subject + "Invalid/Obsolete item(s) requested"
            email_content1 = "This material request has been rejected because " \
                + "the following item(s) are invalid/obsolete in Maximo Item Master:: "

        if email_type == "BADQTY":
            email_subject = email_subject \
                + "Requested quantity less than already issued quantity"
            email_content1 = "The refresh attempt for this material " \
                + "request was not successful for some/all of the line items " \
                + "included in the material request.  The following line item " \
                + "quantities are equal to or less than the already issued " \
                + "quantities for these line items in Maximo:: "

        email_body += str(email_content1)
        email_body += "\n\n"

        for i in range(items_list.size()):
            email_body += str(items_list.get(i))
            email_body += "\n"
        email_body += "\n"

        if email_content2 is not None:
            email_body += str(email_content2)

        MXServer.sendEMail(to, from_addr, email_subject, email_body)
    except Exception, exception1:
        msg = str(exception1)
        if "MessagingException" in msg or "Could not" in msg or "Unknown SMTP" in msg:
            logger.info("Could not send email to JETS/TEAMS email box for "
                + "jobId '" + str(job_id) + "'. Following exception received: \n"
                + msg)
        elif isinstance(exception1, MXException):
            raise MXApplicationException("iface", "tmg_mxsmr-error_email", exception1)
        else:
            logger.info("Could not send email to JETS/TEAMS email box for "
                + "jobId '" + str(job_id) + "'. Following exception received: \n"
                + msg)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting send_special_email()")


def send_back_response(message):
    # Inserts response record into TMG_MR_RETURN_MSG table for JETS/TEAMS.
    #
    # Args:
    #   message: String - the response message to record

    global job_id, org_id, requested_by, u_info

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_back_response()")

    ms = None
    try:
        ms = MXServer.getMXServer().getMboSet("TMG_MR_RETURN_MSG", u_info)
        m = ms.add()
        m.setValue("TMG_JOBID", job_id)
        m.setValue("ORGID", org_id)
        m.setValue("TMG_REQUESTEDBY", requested_by)
        m.setValue("TMG_MESSAGE", message)
        m.setValue("TMG_MESSAGEID", "")
        m.setValue("TMG_MESSAGEDATETIME", MXServer.getMXServer().getDate())
        ms.save()
        ms.commit()
    except MXException, exception:
        send_email(str(exception), get_stack_trace(exception))
        raise MXApplicationException("iface", "tmg_mxsmr-error_table", exception)
    finally:
        if ms is not None:
            ms.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting send_back_response()")


def get_email_addr_from_storeloc(s_location, s_siteid, u):
    # Finds primary email address from LOCATIONS.SHIPTOLABORCODE person.
    #
    # Args:
    #   s_location: String - the storeroom location
    #   s_siteid: String - the site ID
    #   u: UserInfo - user info object
    #
    # Returns:
    #   String - email address or None

    logger.info("getEmailAddrFromStoreloc::" + str(s_location) + "::" + str(s_siteid))
    s_email_addr = None
    o_loc_set = None
    o_loc = None

    try:
        o_loc_set = MXServer.getMXServer().getMboSet("LOCATIONS", u)
        sqf = SqlFormat(u, "LOCATION=:1 AND SITEID=:2")
        sqf.setObject(1, "LOCATIONS", "LOCATION", s_location)
        sqf.setObject(2, "LOCATIONS", "SITEID", s_siteid)

        o_loc_set.setWhere(sqf.format())
        o_loc = o_loc_set.moveFirst()

        if o_loc is not None:
            s_ship_to_laborcode = o_loc.getString("SHIPTOLABORCODE")
            if s_ship_to_laborcode is not None:
                o_person_set = None
                try:
                    o_person_set = o_loc.getMboSet("PERSONSHIPTO")
                    o_person = o_person_set.moveFirst()

                    if o_person is not None:
                        s_person = o_person.getString("PERSONID")
                        o_email_set = None
                        try:
                            o_email_set = o_person.getMboSet("PRIMARYEMAIL")
                            o_email = o_email_set.moveFirst()

                            if o_email is not None:
                                s_email_addr = o_email.getString("EMAILADDRESS")
                            else:
                                s_email_addr = str(s_person) + "@example.com"
                        finally:
                            if o_email_set is not None:
                                o_email_set.close()
                finally:
                    if o_person_set is not None:
                        o_person_set.close()
    finally:
        if o_loc_set is not None:
            o_loc_set.close()

    return s_email_addr


def get_mx_item_num(o_legacy_item_set, l_item_num, s_org_id, u):
    # Retrieves a Maximo ItemNum based on a Legacy ItemNumber from
    # TMG_LEGACYITEM table.
    #
    # Args:
    #   o_legacy_item_set: MboSetRemote - legacy item MBO set
    #   l_item_num: String - legacy item number
    #   s_org_id: String - org ID
    #   u: UserInfo - user info
    #
    # Returns:
    #   String - Maximo item number or None

    s_mx_itemnum = None
    o_legacy_item_set.reset()

    if l_item_num is not None:
        sqf = SqlFormat(u, "TMG_LEGITEMNUM=:1 AND TMG_LEGORGID=:2 AND TMG_ITEMTYPE=:3")
        sqf.setObject(1, "TMG_LEGACYITEM", "TMG_LEGITEMNUM", l_item_num)
        sqf.setObject(2, "TMG_LEGACYITEM", "TMG_LEGORGID", s_org_id)
        sqf.setObject(3, "TMG_LEGACYITEM", "TMG_ITEMTYPE", "ITEM")

        o_legacy_item_set.setWhere(sqf.format())

        o_legacy_item = o_legacy_item_set.moveFirst()
        if o_legacy_item is None:
            return None
        s_mx_itemnum = o_legacy_item.getString("TMG_ITEMNUM")

    return s_mx_itemnum


def identify_invalid_obs_item(o_record_set, s_itemnum, s_legacy_num, idx,
                              s_obj_type, invalid_obs_items, invalid_inv_items,
                              obs_inv_items):
    # Checks in item and inventory tables whether the itemnum from the
    # transaction is invalid or obsolete.
    #
    # Args:
    #   o_record_set: MboSetRemote - item or inventory MBO set
    #   s_itemnum: String - the item number to check
    #   s_legacy_num: String - the legacy item number
    #   idx: int - line index
    #   s_obj_type: String - "ITEM" or "INVENTORY"
    #   invalid_obs_items: List - accumulates invalid/obsolete items
    #   invalid_inv_items: List - accumulates invalid inventory items
    #   obs_inv_items: List - accumulates obsolete inventory items
    #
    # Returns:
    #   boolean - True if item is invalid/obsolete

    global loc, site_id, u_info, item_issue_unit, inv_order_unit

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering identify_invalid_obs_item()")

    is_invalid_obs_item = False

    if s_obj_type.equalsIgnoreCase("ITEM"):
        sqlf = SqlFormat(u_info, "ITEMNUM=:1")
        sqlf.setObject(1, "ITEM", "ITEMNUM", s_itemnum)
        o_record_set.setWhere(sqlf.format())
        o_record_set.reset()
    else:
        sqlf1 = SqlFormat(u_info, "ITEMNUM=:1 AND LOCATION=:2 AND SITEID=:3")
        sqlf1.setObject(1, "INVENTORY", "ITEMNUM", s_itemnum)
        sqlf1.setObject(2, "INVENTORY", "LOCATION", loc)
        sqlf1.setObject(3, "INVENTORY", "SITEID", site_id)
        o_record_set.setWhere(sqlf1.format())
        o_record_set.reset()

    if o_record_set.count() > 0:
        if logger.isDebugEnabled():
            logger.debug("item exists in item master or item inventory")

        if s_obj_type.equalsIgnoreCase("ITEM"):
            item_issue_unit = o_record_set.getMbo(0).getString("ISSUEUNIT")
            sqlf3 = SqlFormat(u_info, "ITEMNUM=:1 AND STATUS='OBSOLETE'")
            sqlf3.setObject(1, "ITEM", "ITEMNUM", s_itemnum)
            o_record_set.setWhere(sqlf3.format())
            o_record_set.reset()
        else:
            inv_order_unit = o_record_set.getMbo(0).getString("ORDERUNIT")
            sqlf4 = SqlFormat(u_info,
                "ITEMNUM=:1 AND LOCATION=:2 AND SITEID=:3 AND STATUS='OBSOLETE'")
            sqlf4.setObject(1, "INVENTORY", "ITEMNUM", s_itemnum)
            sqlf4.setObject(2, "INVENTORY", "LOCATION", loc)
            sqlf4.setObject(3, "INVENTORY", "SITEID", site_id)
            o_record_set.setWhere(sqlf4.format())
            o_record_set.reset()

        if o_record_set.count() > 0:
            if logger.isDebugEnabled():
                logger.debug("item is obsolete in item master or inventory item")

            if s_obj_type.equalsIgnoreCase("ITEM"):
                is_invalid_obs_item = True
                invalid_obs_items.add("MRLine#: " + str(idx + 1) + "; MAXItem: "
                    + str(s_itemnum) + "; LegacyItem: " + str(s_legacy_num)
                    + "; Item description: Obsolete item in Maximo Item Master")
            else:
                is_invalid_obs_item = True
                obs_inv_items.add("MRLine#: " + str(idx + 1) + "; MAXItem: "
                    + str(s_itemnum) + "; LegacyItem: " + str(s_legacy_num)
                    + "; Item description: Obsolete item in Maximo Item Inventory")
    else:
        if logger.isDebugEnabled():
            logger.debug("item does not exist in item master or inventory item")

        if s_obj_type.equalsIgnoreCase("ITEM"):
            is_invalid_obs_item = True
            invalid_obs_items.add("MRLine#: " + str(idx + 1) + "; MAXItem: "
                + str(s_itemnum) + "; LegacyItem: " + str(s_legacy_num)
                + "; Item description: Item does not exist in Maximo Item Master")
        else:
            is_invalid_obs_item = True
            invalid_inv_items.add("MRLine#: " + str(idx + 1) + "; MAXItem: "
                + str(s_itemnum) + "; LegacyItem: " + str(s_legacy_num)
                + "; Item description: Item does not exist in Maximo Item Inventory")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting identify_invalid_obs_item()")

    return is_invalid_obs_item


def get_mr_set():
    # Returns all active MRs for a job id in Maximo.
    #
    # Returns:
    #   MboSetRemote - the MR set filtered by job id and org

    global job_id, org_id, u_info

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering get_mr_set()")

    mr_set_remote = MXServer.getMXServer().getMboSet("MR", u_info)
    sqlf3 = SqlFormat(u_info,
        "TMG_JOBID = :1 AND ORGID = :2 AND STATUS NOT IN ('CLOSE','CAN')")
    sqlf3.setObject(1, "MR", "TMG_JOBID", job_id)
    sqlf3.setObject(2, "MR", "ORGID", org_id)
    mr_set_remote.setWhere(sqlf3.format())
    mr_set_remote.reset()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting get_mr_set()")

    return mr_set_remote


def check_existing_mrs_in_maximo(data):
    # Checks if there are any existing MRs in Maximo for the given Job Id.
    # Takes different actions for each transaction type (Add/Refresh/Cancel).
    #
    # Args:
    #   data: StructureData - the inbound structure data

    global s_err, action_code, mr_set_ref, cancel_mr_during_refresh

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_existing_mrs_in_maximo()")

    mr_mbo = None
    cancel = False
    skip_error = False

    mr_set_ref = get_mr_set()

    i = 0
    while mr_set_ref.getMbo(i) is not None:
        i += 1

    if i == 0:
        cancel = False
        if action_code == "C":
            s_err = "No active MR found in Maximo to cancel for this Job Id. "
        if action_code == "R" or action_code == "A":
            skip_error = True

    elif i > 1:
        cancel = False
        if action_code == "C":
            s_err = "There are '" + str(i) + "' active MRs in " \
                + "Maximo for this Job Id. Cannot figure out " \
                + "which one to cancel. "
        elif action_code == "R":
            s_err = "There are '" + str(i) + "' active MRs in " \
                + "Maximo for this Job Id. Cannot figure out " \
                + "which one to refresh. "
        elif action_code == "A":
            s_err = "There are already '" + str(i) + "' active MRs in " \
                + "Maximo for this Job Id. " \
                + "No need to create a new MR. "

    elif i == 1:
        mr_mbo = mr_set_ref.getMbo(0)

        if action_code == "C":
            cancel = True
            data.setCurrentData("MRNUM", mr_mbo.getString("MRNUM"))
            mr_mbo.changeStatus("CAN", MXServer.getMXServer().getDate(),
                "MR Cancelled by interface")
            mr_set_ref.save()
            send_back_response("Success")
            raise MXApplicationException("iface", "SKIP_TRANSACTION")

        elif action_code == "R":
            if mr_mbo.getString("STATUS").equalsIgnoreCase("PRIYA"):
                s_err = "The MR '" + mr_mbo.getString("MRNUM") \
                    + "' is in 'PRIYA' status in Maximo for this job id. " \
                    + "It cannot be refreshed. "
            else:
                cancel = True
                mr_mbo.changeStatus("CAN", MXServer.getMXServer().getDate(),
                    "MR Cancelled by interface")
                cancel_mr_during_refresh = True
                if logger.isDebugEnabled():
                    logger.debug("Cancelling the existing MR for a refresh")

        elif action_code == "A":
            s_err = "The MR '" + mr_mbo.getString("MRNUM") \
                + "' is already active in Maximo for this job id. " \
                + "No need to create a new MR. "

    if action_code == "C" and not cancel:
        s_err = str(s_err) + "Maximo rejected the transaction."
        send_email(s_err, "")
        send_back_response(s_err)
        raise MXApplicationException("iface", "SKIP_TRANSACTION")
    elif action_code == "R" and not cancel and not skip_error:
        s_err = str(s_err) + "Maximo rejected the transaction."
        send_email(s_err, "")
        send_back_response(s_err)
        raise MXApplicationException("iface", "SKIP_TRANSACTION")
    elif action_code == "A" and not skip_error:
        s_err = str(s_err) + "Maximo rejected the transaction."
        send_email(s_err, "")
        send_back_response(s_err)
        raise MXApplicationException("iface", "SKIP_TRANSACTION")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_existing_mrs_in_maximo()")


def upd_mr_line(data):
    # Compares requested qty for each MRLINE with total issued quantity
    # in Maximo. Decides whether to keep the MRLINE with updated qty or
    # delete the MRLINE from transaction.
    #
    # Args:
    #   data: StructureData - the inbound structure data

    global s_err, trigger_sys_id, job_id, org_id, loc, site_id
    global u_info, item_issue_unit, inv_order_unit

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering upd_mr_line()")

    from java.util import ArrayList
    all_mr_lines = data.getChildrenData("MRLINE")
    invalid_obs_items = ArrayList()
    invalid_inv_items = ArrayList()
    obs_inv_items = ArrayList()
    invalid_qty_items = ArrayList()
    i_total_issued_qty = 0
    i_requested_qty = 0
    o_item_set = MXServer.getMXServer().getMboSet("ITEM", u_info)
    o_inv_set = MXServer.getMXServer().getMboSet("INVENTORY", u_info)
    o_mat_issue_set = MXServer.getMXServer().getMboSet("MATUSETRANS", u_info)
    o_legacy_item_set = MXServer.getMXServer().getMboSet("TMG_LEGACYITEM", u_info)

    try:
        if all_mr_lines.size() > 0:
            s_legacy_num = None
            s_itemnum = None

            i = 0
            while i < all_mr_lines.size():
                data.setAsCurrent(all_mr_lines, i)

                if trigger_sys_id.equalsIgnoreCase("JETS"):
                    s_legacy_num = data.getCurrentData("TMG_LEGITEMNUM")
                    s_itemnum = get_mx_item_num(o_legacy_item_set, s_legacy_num,
                        org_id, u_info)
                else:
                    s_itemnum = data.getCurrentData("ITEMNUM")

                if data.getCurrentData("GLDEBITACCT") is None:
                    s_err = "The GL Debit Account not found in " \
                        + "material request for line item '" + str(s_legacy_num) \
                        + "'. Maximo rejected the transaction."
                    send_email(s_err, "")
                    send_back_response(s_err)
                    raise MXApplicationException("iface", "SKIP_TRANSACTION")

                if s_itemnum is None:
                    data.setCurrentData("ITEMNUM", s_legacy_num)
                else:
                    data.setCurrentData("ITEMNUM", s_itemnum)

                s_itemnum = data.getCurrentData("ITEMNUM")

                if logger.isDebugEnabled():
                    logger.debug("Itemnum = " + str(s_itemnum))

                i_requested_qty = data.getCurrentDataAsInt("QTY")

                if identify_invalid_obs_item(o_item_set, s_itemnum, s_legacy_num,
                        i, "ITEM", invalid_obs_items, invalid_inv_items,
                        obs_inv_items):
                    data.setParentAsCurrent()
                else:
                    o_mat_issue_set.setWhere("TMG_JOBID='" + str(job_id)
                        + "' AND ORGID='" + str(org_id) + "' AND ITEMNUM='"
                        + str(data.getCurrentData("ITEMNUM")) + "'")
                    o_mat_issue_set.reset()
                    i_total_issued_qty = int(o_mat_issue_set.sum("QUANTITY"))

                    if logger.isDebugEnabled():
                        logger.debug("Item: " + str(s_legacy_num) + "::"
                            + "Requested Qty=" + str(i_requested_qty)
                            + "::TotalIssued=" + str(i_total_issued_qty))

                    if (i_requested_qty + i_total_issued_qty) <= 0:
                        if logger.isDebugEnabled():
                            logger.debug("New required qty is equal or less "
                                + "than already issued qty")

                        invalid_qty_items.add("MAXItem: " + str(s_itemnum)
                            + "/LegacyItem: " + str(s_legacy_num)
                            + "; Quantity Requested: " + str(i_requested_qty)
                            + "; Quantity Issued: " + str(-i_total_issued_qty))
                        data.removeCurrentData()
                        i = i - 1
                    else:
                        if logger.isDebugEnabled():
                            logger.debug("new requested qty = "
                                + str(i_requested_qty + i_total_issued_qty))

                        data.setCurrentData("QTY",
                            (i_requested_qty + i_total_issued_qty))

                        if identify_invalid_obs_item(o_inv_set, s_itemnum,
                                s_legacy_num, i, "INVENTORY", invalid_obs_items,
                                invalid_inv_items, obs_inv_items):
                            data.setCurrentData("STORELOC", "")

                            if item_issue_unit is not None \
                                    and len(item_issue_unit.strip()) > 0:
                                data.setCurrentData("ORDERUNIT", item_issue_unit)
                            else:
                                data.setCurrentData("ORDERUNIT", "UNKNOWN")
                        else:
                            data.setCurrentData("STORELOC", loc)
                            data.setCurrentData("ORDERUNIT", inv_order_unit)

                        data.setCurrentData("ORGID", org_id)
                        data.setCurrentData("SITEID", site_id)
                        data.setCurrentData("STORELOCSITE", site_id)
                        data.setParentAsCurrent()

                i += 1

            if invalid_obs_items.size() > 0:
                send_special_email(invalid_obs_items, "BADITEM")
                s_err = "Item(s) are invalid/obsolete in Maximo Item Master"
                send_back_response(s_err)
                raise MXApplicationException("iface", "SKIP_TRANSACTION")

            if obs_inv_items.size() > 0:
                send_special_email(obs_inv_items, "OBSINVITEM")
                s_err = "Item(s) are obsolete in Maximo Inventory"
                send_back_response(s_err)
                raise MXApplicationException("iface", "SKIP_TRANSACTION")

            if invalid_inv_items.size() > 0:
                data.setCurrentData("STATUS", "DRAFT")
                send_special_email(invalid_inv_items, "INVALIDINVITEM")

            if invalid_qty_items.size() > 0:
                send_special_email(invalid_qty_items, "BADQTY")
    finally:
        if o_legacy_item_set is not None:
            o_legacy_item_set.close()
        if o_mat_issue_set is not None:
            o_mat_issue_set.close()
        if o_item_set is not None:
            o_item_set.close()
        if o_inv_set is not None:
            o_inv_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting upd_mr_line()")


def validate_mr_transaction(data, trans):
    # Validates Add/Refresh/Cancel MRs coming from JETS/TEAMS for
    # custom business functionality.
    #
    # Args:
    #   data: StructureData - the inbound structure data
    #   trans: MXTransaction - the current transaction

    global s_err, action_code, job_id, loc, org_id, site_id
    global mr_set_ref, cancel_mr_during_refresh, u_info

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering validate_mr_transaction()")

    gl_acct = data.getGL("GLDEBITACCT")
    loc_set = None

    try:
        if data.getChildrenData("MRLINE").size() == 0:
            s_err = "There are no line items associated to this " \
                + "material request. Maximo rejected the transaction."
            send_email(s_err, "")
            send_back_response(s_err)
            raise MXApplicationException("iface", "SKIP_TRANSACTION")

        if job_id is None:
            s_err = "The Job Id not found in transaction. Maximo rejected " \
                + "the transaction."
            send_email(s_err, "")
            send_back_response(s_err)
            raise MXApplicationException("iface", "SKIP_TRANSACTION")

        if action_code == "C" or action_code == "X":
            check_existing_mrs_in_maximo(data)

        if loc is None:
            s_err = "The storeroom not found in transaction. Maximo " \
                + "rejected the transaction."
            send_email(s_err, "")
            send_back_response(s_err)
            raise MXApplicationException("iface", "SKIP_TRANSACTION")

        loc_set = MXServer.getMXServer().getMboSet("LOCATIONS", u_info)
        sqlf2 = SqlFormat(u_info, "LOCATION = :1 AND ORGID = :2 AND TYPE = 'STOREROOM'")
        sqlf2.setObject(1, "LOCATIONS", "LOCATION", loc)
        sqlf2.setObject(2, "LOCATIONS", "ORGID", org_id)

        loc_set.setWhere(sqlf2.format())
        loc_set.reset()

        if not loc_set.isEmpty():
            site_id = loc_set.getMbo(0).getString("SITEID")
            data.setCurrentData("SITEID", site_id)
        else:
            s_err = "SiteId not found for Storeroom '" + str(loc) \
                + "'. Maximo rejected the transaction."
            send_email(s_err, "")
            send_back_response(s_err)
            raise MXApplicationException("iface", "SKIP_TRANSACTION")

        if action_code == "A" or action_code == "R":
            if gl_acct is None:
                s_err = "The GL Debit Account not found in " \
                    + "material request header. Maximo rejected the transaction."
                send_email(s_err, "")
                send_back_response(s_err)
                raise MXApplicationException("iface", "SKIP_TRANSACTION")

            data.setCurrentData("STATUS", "WAPPR")
            check_existing_mrs_in_maximo(data)
            upd_mr_line(data)

        if action_code != "C" \
                and data.getChildrenData("MRLINE").size() == 0:
            if action_code == "R" and cancel_mr_during_refresh:
                if logger.isDebugEnabled():
                    logger.debug("Calling MRSet.save() for refresh which has no MRLINEs")
                if not mr_set_ref.isEmpty():
                    mr_set_ref.save()

            s_err = "Either the material request does not have any line " \
                + "items attached or all the line items failed the validation. " \
                + "Please check if you have received any other error email for this JOBID."
            send_email(s_err, "")
            send_back_response(
                "The Material request does not have any line items attached")
            raise MXApplicationException("iface", "SKIP_TRANSACTION")

        if action_code == "R" \
                and data.getChildrenData("MRLINE").size() > 0 \
                and cancel_mr_during_refresh:
            if not mr_set_ref.isEmpty():
                if logger.isDebugEnabled():
                    logger.debug("Tying the MRSet transaction with base transaction id")
                mr_set_ref.setMXTransaction(trans)
    finally:
        if loc_set is not None:
            loc_set.close()
        if mr_set_ref is not None:
            mr_set_ref.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting validate_mr_transaction()")


def process_external_data(ir_data):
    # Main processing method. Validates MR transaction then calls base
    # processing. On success, inserts response. On failure, sends email
    # and response, then re-raises.
    #
    # Args:
    #   ir_data: StructureData - the inbound structure data

    global org_id, job_id, requested_by, requested_for, loc
    global trigger_sys_id, action_code, u_info, s_err

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    u_info = userInfo
    org_id = ir_data.getCurrentData("ORGID")
    job_id = ir_data.getCurrentData("TMG_JOBID")
    requested_by = ir_data.getCurrentData("REQUESTEDBY")
    requested_for = ir_data.getCurrentData("REQUESTEDFOR")
    loc = ir_data.getCurrentData("TMG_STORELOC")
    trigger_sys_id = ir_data.getCurrentData("TMG_TRIGGERSYSID")
    action_code = ir_data.getCurrentData("TMG_ACTIONCODE")
    e = None

    try:
        validate_mr_transaction(ir_data, mxTrans)
        # Base stateful processing is handled by the framework after this script
        if logger.isDebugEnabled():
            logger.debug("Before inserting success")
        send_back_response("Success")
    except Exception, exception:
        if logger.isDebugEnabled():
            logger.debug("Validation Error captured in " + class_name
                + ".process_external_data()")
        e = str(exception)

        if logger.isDebugEnabled():
            logger.debug("exception: \n" + str(e))

        if isinstance(exception, MXException):
            err_key = exception.getErrorKey()

            if err_key == "sqlWithIdentifier":
                send_back_response(e)
                raise

            elif err_key == "tmg_mxsmr-error_table" \
                    or err_key == "tmg_mxsmr-error_email":
                raise

        if "SKIP_TRANSACTION" in str(e):
            if mxTrans is not None:
                if logger.isDebugEnabled():
                    logger.debug("mxTrans is not null")
                mxTrans.clear()
        else:
            send_email(e, get_stack_trace(exception))
            send_back_response(e)
            if mxTrans is not None:
                mxTrans.clear()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting process_external_data()")


def check_additional_rules():
    # Sets status to APPR in structure data when current status is WAPPR.
    # Called after base processing rules.

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_additional_rules()")

    if struc.getCurrentData("STATUS") == "WAPPR":
        struc.setCurrentData("STATUS", "APPR")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_additional_rules()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a StatefulMicSetIn InProcess script (processExternalData +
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
    # Phase 1: processExternalData - validation, email, response table
    process_external_data(irData)

    # Phase 2: checkAdditionalRules - set status to APPR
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
# 3. Name: SndMR (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData + checkAdditionalRules)
# 5. Object Structure: MXMR
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.mr.TMG_MR_MRInProcess
# which extended StatefulMicSetIn.
#
# The processExternalData logic validates MR transactions from JETS/TEAMS,
# checks existing MRs, validates items/inventory, sends emails on failure,
# inserts response records, and the checkAdditionalRules sets status to APPR.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_MR_MRINPROCESS",
    "description": "SndMR MR inbound InProcess - MR validation, email, response, status APPR",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
