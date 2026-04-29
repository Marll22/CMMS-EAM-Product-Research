# ==============================================================================
# SCRIPT:          TMG_SNDLAB_LABOR_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          LABOR (Enterprise Service InProcess)
# DESCRIPTION:     SendLabor labor inbound processing:
#                  1) Deletes PERSON record if PERSONID already exists
#                  2) Updates LABORCRAFTRATE.VENDOR from CRAFTRATE.VENDOR
#                  3) Sends success/error response to TMG_LABOR_ACK table
#
# CONVERTED FROM:  tmg.iface.app.labor.TMG_SndLab_LaborInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20140709   X2PTYAGI   ALM1909: Added business rule for PERSON MBO, merged
#                        code from User Exit class
# 20160316   X2GPARAS   PPM 30765: MIF CiM Labor module interface changes
# 20170118   X2GPARAS   PPM 31931,32741: Labor load errors, confirmation,
#                        class rename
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
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDLAB_LABOR_INPROCESS"
DISCARDABLE = MboConstants.DISCARDABLE

# --- Module-Level State ---
s_biztalk_message_id = None
s_src_file_line_num = None
s_src_file_line_cnt = None
s_src_file_path = None
s_email = None
s_message_date_time = None
s_labor_code = None
s_craft = None
s_skilllevel = None
s_contract_num = None
b_error_occurred = False


def send_back_response(s_message):
    # Adds a record in the TMG_LABOR_ACK table which sends the
    # SendLabor response message back to the sender.
    #
    # Args:
    #   s_message: String - the response message (success or error details)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_back_response() " + str(s_message))

    labor_ack_mbo_set = None
    try:
        labor_ack_mbo_set = MXServer.getMXServer().getMboSet("TMG_LABOR_ACK", userInfo)

        labor_ack_mbo = labor_ack_mbo_set.add()
        labor_ack_mbo.setValue("TMG_BIZTALKMESSAGEID", s_biztalk_message_id)
        labor_ack_mbo.setValue("TMG_SRCFILELINENUM", s_src_file_line_num)
        labor_ack_mbo.setValue("TMG_SRCFILELINECNT", s_src_file_line_cnt)
        labor_ack_mbo.setValue("TMG_SRCFILEPATH", s_src_file_path)
        labor_ack_mbo.setValue("TMG_MESSAGEDATETIME", s_message_date_time)
        labor_ack_mbo.setValue("TMG_EMAIL", s_email)
        labor_ack_mbo.setValue("DESCRIPTION", s_message)
        labor_ack_mbo.setValue("LABORCODE", s_labor_code)
        labor_ack_mbo.setValue("CRAFT", s_craft)
        labor_ack_mbo.setValue("SKILLLEVEL", s_skilllevel)
        labor_ack_mbo.setValue("CONTRACTNUM", s_contract_num)
        labor_ack_mbo_set.save()
        labor_ack_mbo_set.commit()

    except MXApplicationException, mxe:
        raise MXApplicationException("iface", "tmg_mxlabor_ack-error_table", mxe)

    finally:
        if labor_ack_mbo_set is not None:
            labor_ack_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting send_back_response()")


def process_external_data():
    # Processes inbound labor data. Extracts field values from LABOR and
    # LABORCRAFTRATE child nodes. Deletes PERSON record if PERSONID already
    # exists in Maximo. Sends success/error response to TMG_LABOR_ACK.
    #
    # Uses implicit variables: irData, userInfo, mxTrans

    global s_biztalk_message_id, s_src_file_line_num, s_src_file_line_cnt
    global s_src_file_path, s_email, s_message_date_time
    global s_labor_code, s_craft, s_skilllevel, s_contract_num
    global b_error_occurred

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    person_set = None
    try:
        # Get the field values from LABOR
        s_biztalk_message_id = irData.getCurrentDataAsString("TMG_BIZTALKMESSAGEID")
        s_src_file_line_num = irData.getCurrentDataAsString("TMG_SRCFILELINENUM")
        s_src_file_line_cnt = irData.getCurrentDataAsString("TMG_SRCFILELINECNT")
        s_src_file_path = irData.getCurrentDataAsString("TMG_SRCFILEPATH")
        s_email = irData.getCurrentDataAsString("TMG_EMAIL")
        s_message_date_time = irData.getCurrentDataAsDate("TMG_MESSAGEDATETIME")
        s_labor_code = irData.getCurrentDataAsString("LABORCODE")

        # Get the field values from LABORCRAFTRATE child
        labor_craft_rate_list = irData.getChildrenData("LABORCRAFTRATE")
        if labor_craft_rate_list.size() > 0:
            irData.setAsCurrent(labor_craft_rate_list, 0)
            s_craft = irData.getCurrentDataAsString("CRAFT")
            s_skilllevel = irData.getCurrentDataAsString("SKILLLEVEL")
            s_contract_num = irData.getCurrentDataAsString("CONTRACTNUM")
            irData.setParentAsCurrent()

        # Delete PERSON record if PERSONID already exists
        if logger.isDebugEnabled():
            logger.debug(class_name + ": PERSONID=" + str(irData.getCurrentData("PERSONID")))

        person_set = MXServer.getMXServer().getMboSet("PERSON", userInfo)
        person_sqf = SqlFormat(userInfo, "PERSONID=:1 ")
        person_sqf.setObject(1, "PERSON", "PERSONID",
            irData.getCurrentData("PERSONID"))
        person_set.setWhere(person_sqf.format())

        if not person_set.isEmpty():
            if logger.isDebugEnabled():
                logger.debug(class_name + ": PERSONID already exists, removing PERSON children: "
                    + str(irData.getCurrentData("PERSONID")))
            irData.removeChildren("PERSON")

    except Exception, e:
        if logger.isDebugEnabled():
            logger.debug("Validation Error captured in " + class_name
                + ".process_external_data()")
            logger.debug("stacktrace: " + str(e))
        b_error_occurred = True
        exception_text = str(e)
        if "INHERIT did not validate" in exception_text:
            exception_text = "The specified CRAFT does not currently exist"
        send_back_response(exception_text)
        if mxTrans is not None:
            mxTrans.clear()

    finally:
        if person_set is not None:
            person_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_external_data()")


def check_business_rules(mbo_set_param, table_name):
    # Updates LABORCRAFTRATE.VENDOR with CRAFTRATE.VENDOR data.
    # Looks up the CRAFTRATE record by craft/skilllevel/orgid/contractnum
    # and copies the VENDOR field to the inbound structure.
    #
    # Args:
    #   mbo_set_param: MboSetRemote - the inbound MBO set
    #   table_name: String - the target table name
    #
    # Returns:
    #   int - 0 (continue processing)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules() table=" + str(table_name))

    craft_rate_mbo_set = None
    try:
        if table_name == "LABORCRAFTRATE":
            struc_craft = struc.getCurrentData("CRAFT")
            struc_skill = struc.getCurrentData("SKILLLEVEL")
            org_id = primaryMbo.getString("ORGID")
            struc_contract = struc.getCurrentData("CONTRACTNUM")

            craft_rate_mbo_set = MXServer.getMXServer().getMboSet("CRAFTRATE", userInfo)
            craft_rate_mbo_set.setFlag(DISCARDABLE, True)
            craft_rate_mbo_set.setWhere("craft = '" + str(struc_craft)
                + "' and skilllevel = '" + str(struc_skill)
                + "' and orgid = '" + str(org_id)
                + "' and contractnum = '" + str(struc_contract) + "'")
            craft_rate_mbo_set.setOrderBy("revisionnum desc")

            if not craft_rate_mbo_set.isEmpty():
                struc.setCurrentData("VENDOR",
                    craft_rate_mbo_set.getMbo(0).getString("VENDOR"))

    finally:
        if craft_rate_mbo_set is not None:
            craft_rate_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_business_rules()")

    return 0


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an InProcess script (processExternalData + checkBusinessRules).
# Implicit variables available in Enterprise Service InProcess scripts:
#   irData      - StructureData for the inbound record (processExternalData)
#   struc       - StructureData for the inbound record (checkBusinessRules)
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   tableName   - The target table name
#   mxTrans     - The current MXTransaction
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # Phase 1: Process external data - extract fields, handle PERSON dedup
    process_external_data()

    # Phase 2: Business rules - update VENDOR from CRAFTRATE
    if not b_error_occurred:
        check_business_rules(mboSet, tableName)

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException - group='" + error_group + "', key='" + error_key + "'")
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error: " + str(e))
    raise

if not b_error_occurred:
    send_back_response("Success")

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
# 3. Name: TMG_SndLab (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData + checkBusinessRules)
# 5. Object Structure: MXLABOR
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.labor.TMG_SndLab_LaborInProcess
# which extended MicSetIn and implemented MboConstants.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDLAB_LABOR_INPROCESS",
    "description": "SendLabor labor inbound - PERSON dedup, VENDOR from CRAFTRATE, TMG_LABOR_ACK response",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
