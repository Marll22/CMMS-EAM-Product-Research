# ==============================================================================
# SCRIPT:          TMG_IMPLABRATES_CONTRACT_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          CONTRACT (Enterprise Service InProcess)
# DESCRIPTION:     Contract labor rates inbound processing:
#                  1) Adds response record into TMG_LRC_RETURN_MSG table
#                  2) Checks status of contract to ensure it can be updated
#                  3) Validates standard/min/max rate are not all specified
#                  4) Validates CRAFT/SKILL LEVEL combination exists
#                  5) Validates adder/high/low rates are not all specified
#
# CONVERTED FROM:  tmg.iface.app.contract.TMG_ImpLabRates_ContractInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130416   X2SGJAYE   MX 7.5 Upgrade: Changed class name, location, PVCS project
# 20130814   X2AKATUK   Save transactions once per child node, performance fixes
# 20130919   X2SCHOUD   Refetch retry error handling (added then removed)
# 20150817   X2GPARAS   ALM 4399: LRC Updates Integration
# 20150821   X2GPARAS   ALM 4399: LRC Updates Integration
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
from psdi.mbo import SqlFormat

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_IMPLABRATES_CONTRACT_INPROCESS"

# --- Module-Level State ---
s_contract_num = None
s_revision_num = None
s_email = None
s_line_num = None
s_url = None
org_id = None
message_id = None
requested_by = None
s_skilllevel = None
s_craft = None
s_rate_addertype = None
b_error_occurred = False


def send_back_response(s_message):
    # Adds a response record to TMG_LRC_RETURN_MSG table with contract
    # processing results (success or error details).
    #
    # Args:
    #   s_message: String - the response message text

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_back_response()")

    ms = None
    try:
        ms = MXServer.getMXServer().getMboSet("TMG_LRC_RETURN_MSG", userInfo)

        m = ms.add()
        m.setValue("TMG_CONTRACTNUM", s_contract_num)
        m.setValue("TMG_ORGID", org_id)
        m.setValue("TMG_MESSAGE", s_message)
        m.setValue("TMG_MESSAGEID", message_id)
        m.setValue("TMG_URL", s_url)
        m.setValue("TMG_EMAIL", s_email)
        m.setValue("TMG_LINENUM", s_line_num)
        m.setValue("TMG_REQUESTEDBY", requested_by)
        m.setValue("TMG_MESSAGEDATETIME", MXServer.getMXServer().getDate())
        ms.save()
    finally:
        if ms is not None:
            ms.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving send_back_response()")


def is_value_eq(domain_name, internal_val, external_val):
    # Compares a domain internal value against the external value.
    # Returns True if they match (case-insensitive).
    #
    # Args:
    #   domain_name: String - the domain name (unused, kept for parity)
    #   internal_val: String - the internal domain value
    #   external_val: String - the value to compare against
    #
    # Returns:
    #   boolean - True if values match case-insensitively

    if internal_val is None or external_val is None:
        return False
    return str(internal_val).upper() == str(external_val).upper()


def process_external_data():
    # Processes inbound contract labor rate data. Extracts contract header
    # fields, delegates to standard processing, and sends success/error
    # response to TMG_LRC_RETURN_MSG.
    #
    # Uses implicit variables: irData, userInfo, mxTrans

    global s_contract_num, s_revision_num, s_email, s_line_num, s_url
    global org_id, message_id, requested_by, b_error_occurred

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    try:
        s_contract_num = irData.getCurrentDataAsString("CONTRACTNUM")
        s_revision_num = irData.getCurrentDataAsString("REVISIONNUM")
        s_email = irData.getCurrentDataAsString("TMG_EMAIL")
        s_line_num = irData.getCurrentDataAsString("TMG_LINENUM")
        s_url = irData.getCurrentDataAsString("TMG_URL")
        org_id = irData.getCurrentDataAsString("ORGID")
        message_id = irData.getMessageID()
        requested_by = irData.getCurrentDataAsString("TMG_REQUESTEDBY")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": CONTRACTNUM=" + str(s_contract_num))
            logger.debug(class_name + ": ORGID=" + str(org_id))

    except Exception, e:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Error extracting header fields: " + str(e))
        b_error_occurred = True
        send_back_response(str(e))
        if mxTrans is not None:
            mxTrans.clear()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_external_data()")


def check_business_rules(mbo_set, table_name):
    # Validates inbound contract data before processing.
    # For CONTRACT table: checks contract status is DRAFT, PNDREV, or WAPPR.
    # For CRAFTRATE table: validates rate combinations and craft/skill existence.
    # For TMG_CONTLABORADDR table: validates adder rate combinations and resolves ID.
    #
    # Args:
    #   mbo_set: MboSetRemote - the inbound MBO set
    #   table_name: String - the target table name
    #
    # Returns:
    #   int - 0 (continue processing)

    global s_skilllevel, s_craft, s_rate_addertype

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules() table=" + str(table_name))

    craft_skill_set = None
    cont_labor_addr_set = None

    try:
        if str(table_name).upper() == "CONTRACT":
            # Check the status of the existing contract to ensure it can be updated
            if not mbo_set.isEmpty():
                s_contract_status = mbo_set.getMbo(0).getString("STATUS")

                b_skip_status = (not is_value_eq("CONTRACTSTATUS", "DRAFT", s_contract_status)
                    and not is_value_eq("CONTRACTSTATUS", "PNDREV", s_contract_status)
                    and not is_value_eq("CONTRACTSTATUS", "WAPPR", s_contract_status))

                if b_skip_status:
                    raise MXApplicationException("iface",
                        "Cannot update a contract that has a status of " + str(s_contract_status))

        if str(table_name).upper() == "CRAFTRATE":
            # Validate standard/min/max rate are not all specified
            if (not struc.isCurrentDataNull("STANDARDRATE")
                    and not struc.isCurrentDataNull("TMG_MAXRATE")
                    and not struc.isCurrentDataNull("TMG_MINRATE")):
                if (struc.getCurrentDataAsDouble("STANDARDRATE") != 0
                        and struc.getCurrentDataAsDouble("TMG_MAXRATE") != 0
                        and struc.getCurrentDataAsDouble("TMG_MINRATE") != 0):
                    raise MXApplicationException("iface",
                        "For CRAFTRATE, either standard rate OR min and"
                        + " max rate must be specified, but not all 3.")

            # Validate CRAFT/SKILL LEVEL combination exists
            craft_skill_set = MXServer.getMXServer().getMboSet("CRAFTSKILL", userInfo)

            sqf_craft_skill = SqlFormat(userInfo,
                "CRAFT=:1 AND SKILLLEVEL=:2 AND ORGID=:3")
            s_craft_val = struc.getCurrentDataAsString("CRAFT")
            s_skill_level_val = struc.getCurrentDataAsString("SKILLLEVEL")
            sqf_craft_skill.setObject(1, "CRAFTSKILL", "CRAFT", s_craft_val)
            sqf_craft_skill.setObject(2, "CRAFTSKILL", "SKILLLEVEL", s_skill_level_val)
            sqf_craft_skill.setObject(3, "CRAFTSKILL", "ORGID", org_id)
            craft_skill_set.setWhere(sqf_craft_skill.format())
            craft_skill_set.reset()

            if craft_skill_set.isEmpty():
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": SKIPPING transaction - CRAFTSKILL not found")
                raise MXApplicationException("iface",
                    "Craft/Skill Level/Org ID of " + str(s_craft_val) + "/"
                    + str(s_skill_level_val) + "/" + str(org_id)
                    + " does not exist in the CRAFTSKILL table"
                    + " and cannot be added via this interface")

        if str(table_name).upper() == "TMG_CONTLABORADDR":
            # Validate adder/high/low rates are not all specified
            if (not struc.isCurrentDataNull("TMG_MULTIPLIERADDR")
                    and not struc.isCurrentDataNull("TMG_HIGHFIXEDAMT")
                    and not struc.isCurrentDataNull("TMG_LOWFIXEDAMT")):
                if (struc.getCurrentDataAsDouble("TMG_MULTIPLIERADDR") != 0
                        and struc.getCurrentDataAsDouble("TMG_HIGHFIXEDAMT") != 0
                        and struc.getCurrentDataAsDouble("TMG_LOWFIXEDAMT") != 0):
                    raise MXApplicationException("iface",
                        "For TMG_CONTLABORADDR, either TMG_MULTIPLIERADDR"
                        + " OR TMG_LOWFIXEDAMT and TMG_HIGHFIXEDAMT "
                        + "must be specified, but not all 3.")

            s_skilllevel = struc.getCurrentDataAsString("TMG_SKILLLEVEL")
            s_craft = struc.getCurrentDataAsString("TMG_CRAFT")
            s_rate_addertype = struc.getCurrentDataAsString("TMG_RATEADDRTYPE")

            cont_labor_addr_set = MXServer.getMXServer().getMboSet("TMG_CONTLABORADDR", userInfo)

            cont_labor_addr_format = SqlFormat(userInfo,
                "ORGID=:1 AND TMG_CONTRACTNUM=:2 AND TMG_REVISIONNUM=:3 AND TMG_CRAFT=:4 AND TMG_SKILLLEVEL=:5 AND TMG_RATEADDRTYPE=:6")
            cont_labor_addr_format.setObject(1, "TMG_CONTLABORADDR", "ORGID", org_id)
            cont_labor_addr_format.setObject(2, "TMG_CONTLABORADDR", "TMG_CONTRACTNUM", s_contract_num)
            cont_labor_addr_format.setObject(3, "TMG_CONTLABORADDR", "TMG_REVISIONNUM", s_revision_num)
            cont_labor_addr_format.setObject(4, "TMG_CONTLABORADDR", "TMG_CRAFT", s_craft)
            cont_labor_addr_format.setObject(5, "TMG_CONTLABORADDR", "TMG_SKILLLEVEL", s_skilllevel)
            cont_labor_addr_format.setObject(6, "TMG_CONTLABORADDR", "TMG_RATEADDRTYPE", s_rate_addertype)
            cont_labor_addr_set.setWhere(cont_labor_addr_format.format())
            cont_labor_addr_set.reset()

            cont_labor_addr = cont_labor_addr_set.moveFirst()
            if cont_labor_addr is not None:
                cont_id = cont_labor_addr.getInt("TMG_CONTLABORADDRID")
                struc.setCurrentData("TMG_CONTLABORADDRID", cont_id)

    finally:
        if craft_skill_set is not None:
            craft_skill_set.close()
        if cont_labor_addr_set is not None:
            cont_labor_addr_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_business_rules() " + str(table_name))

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
    # Phase 1: Extract header fields from inbound data
    process_external_data()

    # Phase 2: Business rules validation per table
    if not b_error_occurred:
        check_business_rules(mboSet, tableName)

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException - group='" + error_group + "', key='" + error_key + "'")
    b_error_occurred = True
    send_back_response(str(mxe))
    if mxTrans is not None:
        mxTrans.clear()

except Exception, e:
    logger.error(class_name + ": Unexpected error: " + str(e))
    b_error_occurred = True
    send_back_response(str(e))
    if mxTrans is not None:
        mxTrans.clear()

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
# 3. Name: TMG_ImpLabRates (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData + checkBusinessRules)
# 5. Object Structure: MXCONTRACT
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.contract.TMG_ImpLabRates_ContractInProcess
# which extended MicSetIn.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_IMPLABRATES_CONTRACT_INPROCESS",
    "description": "Contract labor rates inbound - validates contract status, craft/skill, rates, sends response",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
