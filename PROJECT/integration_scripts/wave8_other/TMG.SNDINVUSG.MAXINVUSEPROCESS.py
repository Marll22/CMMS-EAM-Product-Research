# ==============================================================================
# SCRIPT:          TMG.SNDINVUSG.MAXINVUSEPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          INVUSE (Enterprise Service Processing)
# DESCRIPTION:     Extends the base Processing class MaxInvUseProcess.
#                  1. For PRIYA TRANSFER txns, checks for existing ENTERED INVUSE
#                     with matching description/fromstoreloc, reuses INVUSENUM.
#                  2. For CribMaster ISSUE txns, sets TMG_ISSUETO on all existing
#                     INVUSELINEs from the inbound transaction value.
#                  3. If INVUSENUM is null, forces initial status to ENTERED.
#                  4. Rejects duplicate TMG_SENDERTXNIDs per integration control.
#                  5. Restores inbound transaction status in structure data at end.
#
# CONVERTED FROM:  tmg.iface.app.invusage.TMG_SndInvUsg_MaxInvUseProcess
#
# ORIGINAL HISTORY:
# CHG DATE  DEV NTID  DESCRIPTION
# --------  --------  ---------------------------------------------------------
# 20160414  X2GPARAS    Created
# 20160831  X2GPARAS    PPM31921: Update logic for creating InvUsg Doc from Priya
# 20161017  X2GPARAS    PPM 32437: MIF: INVUSAGE Inbound From CribMaster Integration
# 20170706  X2CJCOUR    PPM 33638: RFID - IssueReturns - MIF
# 20220712  X2SCHOUD    B-25330: Added a check for orgid when checking for
#                       duplicate priya transaction id.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from psdi.iface.mic import MicUtil
from psdi.iface.proc import ControlsCache
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException

from java.util import ArrayList

logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG.SNDINVUSG.MAXINVUSEPROCESS"

# Module-level state variables (equivalent to Java instance variables)
trigger_sys_id = None
txn_status = None
use_type = None


def process_external_data(irData, detail_info, user_info, mx_trans, sender):
    """
    Extends the base Maximo processExternalData method.
    1. For PRIYA TRANSFER txns, checks for existing ENTERED INVUSE with matching
       description/fromstoreloc and reuses INVUSENUM.
    2. For CribMaster ISSUE txns, sets TMG_ISSUETO on all existing INVUSELINEs.
    3. If INVUSENUM is null, forces initial status to ENTERED.

    Args:
        irData: StructureData - the inbound integration data structure
        detail_info: EnterpriseServiceInfo - enterprise service configuration
        user_info: UserInfo - the user context for the transaction
        mx_trans: MXTransaction - the current transaction
        sender: String - the sending system identifier

    NOTE: In the Java original, irData was the implicit 'data' parameter and
    instance variables iL/struc/userInfo/mxTrans were inherited from the base class.
    In MAS 9 automation script context, these are passed as parameters or accessed
    via the implicit variables provided by the integration framework.
    """
    global trigger_sys_id, txn_status, use_type

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    trigger_sys_id = irData.getCurrentData("TMG_TRIGGERSYSID")
    txn_status = irData.getCurrentData("STATUS")
    use_type = irData.getCurrentData("USETYPE")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": triggerSysId=" + str(trigger_sys_id)
                     + ", txnStatus=" + str(txn_status)
                     + ", useType=" + str(use_type))

    # If INVUSENUM is null, then always set the initial status as ENTERED
    invuse_num = irData.getCurrentData("INVUSENUM")
    if invuse_num is None and txn_status != "ENTERED":
        irData.removeFromCurrentData("STATUS")
        irData.setCurrentData("STATUS", "ENTERED")
        if logger.isDebugEnabled():
            logger.debug(class_name + ": INVUSENUM is null, forced status to ENTERED")

    # If txn is from CribMaster and it is an ISSUE
    if use_type == "ISSUE" and trigger_sys_id is not None and trigger_sys_id.upper() == "CRIBMASTER":
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Processing CribMaster ISSUE transaction")
        _process_cribmaster_issue(irData, user_info, mx_trans)

    # If txn is from PRIYA and it is a TRANSFER
    if use_type == "TRANSFER" and trigger_sys_id is not None and trigger_sys_id.upper() == "PRIYA":
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Processing PRIYA TRANSFER transaction")
        _process_priya_transfer(irData, user_info)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_external_data()")

    # NOTE: In the Java original, super.processExternalData() was called here.
    # In the MAS 9 automation script context, the framework handles the base
    # processing after this script executes. Return None to let framework continue.
    return None


def _process_cribmaster_issue(irData, user_info, mx_trans):
    """
    For CribMaster ISSUE transactions:
    - Gets TMG_ISSUETO value from INVUSELINE in the inbound XML
    - Removes non-TOOL line type children
    - Sets TMG_ISSUETO on all existing INVUSELINEs for the INVUSENUM

    Args:
        irData: StructureData - the inbound integration data
        user_info: UserInfo - the user context
        mx_trans: MXTransaction - the current transaction
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering _process_cribmaster_issue()")

    tmg_issue_to = None
    inv_use_lines = irData.getChildrenData("INVUSELINE")

    if inv_use_lines is not None and inv_use_lines.size() > 0:
        irData.setAsCurrent(inv_use_lines, 0)
        tmg_issue_to = irData.getCurrentData("TMG_ISSUETO")

        line_type = irData.getCurrentData("LINETYPE")
        if (line_type is not None or line_type != "") and line_type != "TOOL":
            irData.setParentAsCurrent()
            irData.removeChildren("INVUSELINE")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Removed non-TOOL INVUSELINE children")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_ISSUETO from inbound: " + str(tmg_issue_to))

    # Set TMG_ISSUETO on all existing INVUSELINEs for this INVUSENUM
    inv_use_line_set = None
    try:
        inv_use_line_set = MXServer.getMXServer().getMboSet("INVUSELINE", user_info)
        inv_use_num = irData.getCurrentData("INVUSENUM")
        site_id = irData.getCurrentData("SITEID")
        inv_use_line_set.setWhere("invusenum = '" + str(inv_use_num)
                                  + "' and siteid = '" + str(site_id) + "'")
        inv_use_line_set.reset()

        if not inv_use_line_set.isEmpty():
            inv_use_line_set.moveFirst()
            i = 0
            inv_use_line_mbo = inv_use_line_set.getMbo(i)
            while inv_use_line_mbo is not None:
                inv_use_line_mbo.setValue("TMG_ISSUETO", tmg_issue_to, MboConstants.NOVALIDATION)
                i += 1
                inv_use_line_mbo = inv_use_line_set.getMbo(i)

            inv_use_line_set.setMXTransaction(mx_trans)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": Set TMG_ISSUETO on " + str(i)
                             + " existing INVUSELINE records")
    finally:
        if inv_use_line_set is not None:
            inv_use_line_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving _process_cribmaster_issue()")


def _process_priya_transfer(irData, user_info):
    """
    For PRIYA TRANSFER transactions:
    - Looks for existing ENTERED INVUSE with matching fromstoreloc/siteid/orgid/description
    - If found, reuses the existing INVUSENUM
    - If not found, a new INVUSE record will be created by the framework

    Args:
        irData: StructureData - the inbound integration data
        user_info: UserInfo - the user context
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering _process_priya_transfer()")

    org_id = irData.getCurrentData("ORGID")
    site_id = irData.getCurrentData("SITEID")
    from_store_loc = irData.getCurrentData("FROMSTORELOC")
    description = irData.getCurrentDataAsString("DESCRIPTION")

    inv_use_set = None
    try:
        inv_use_set = MXServer.getMXServer().getMboSet("INVUSE", user_info)
        inv_use_set.setWhere(
            "fromstoreloc = '" + str(from_store_loc)
            + "' and siteid = '" + str(site_id)
            + "' and orgid = '" + str(org_id)
            + "' and description = '" + str(description)
            + "' and status='ENTERED'")

        if not inv_use_set.isEmpty():
            existing_num = inv_use_set.getMbo(0).getString("INVUSENUM")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Adding lines to existing INVUSE Transfer record: "
                             + str(existing_num))
            irData.setCurrentData("INVUSENUM", existing_num)
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Create a new INVUSE Transfer record")
    finally:
        if inv_use_set is not None:
            inv_use_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving _process_priya_transfer()")


def check_business_rules(mbo_set, table_name, struc, user_info):
    """
    Extends the base checkBusinessRules method. Rejects duplicate TMG_SENDERTXNIDs
    if the transaction triggerSysId is in the TMG_LSTPSYSDUPETXN integration control list.

    Args:
        mbo_set: MboSetRemote - the MBO set being validated
        table_name: String - the table name being processed
        struc: StructureData - the current structure data
        user_info: UserInfo - the user context

    Returns:
        int - the result of business rule validation

    Raises:
        MXApplicationException - if a duplicate TMG_SENDERTXNID is detected
    """
    global trigger_sys_id

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules() for table: "
                     + str(table_name))

    # Process INVUSELINE data for duplicate checking
    if table_name == "INVUSELINE":
        stop_duplicate_list = ControlsCache.getInstance().getListControl(
            "TMG_BT_SndInvUsg", "TMG_LSTPSYSDUPETXN")

        if stop_duplicate_list is not None and stop_duplicate_list.contains(trigger_sys_id):
            sender_txn_id = struc.getCurrentData("TMG_SENDERTXNID")
            org_id = struc.getCurrentData("ORGID")
            duplicate_txn_error = False

            if sender_txn_id is None or len(str(sender_txn_id).strip()) == 0:
                duplicate_txn_error = True
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_SENDERTXNID is null or empty")

            if sender_txn_id is not None:
                inv_use_line_set = None
                try:
                    inv_use_line_set = MXServer.getMXServer().getMboSet("INVUSELINE", user_info)
                    inv_use_line_set.setWhere(
                        "TMG_SENDERTXNID = '" + str(sender_txn_id)
                        + "' and ORGID = '" + str(org_id) + "'")
                    if not inv_use_line_set.isEmpty():
                        duplicate_txn_error = True
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Duplicate TMG_SENDERTXNID found: "
                                         + str(sender_txn_id))
                finally:
                    if inv_use_line_set is not None:
                        inv_use_line_set.close()

            if duplicate_txn_error:
                params = [str(sender_txn_id)]
                raise MXApplicationException("iface", "DuplicateTXNID", params)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_business_rules()")

    return 0


def check_additional_rules(struc):
    """
    Extends the base checkAdditionalRules method. Sets the status to the
    inbound transaction status in structure data at the end.

    Args:
        struc: StructureData - the current structure data

    NOTE: In the Java original, super.checkAdditionalRules() was called.
    In MAS 9 automation script context, the framework handles the base
    processing. This function restores the original status before that happens.
    """
    global txn_status

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_additional_rules()")

    if txn_status is not None and txn_status != "ENTERED":
        struc.setCurrentData("STATUS", txn_status)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Restored STATUS to original txnStatus: "
                         + str(txn_status))

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_additional_rules()")


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================
# This script is bound as an enterprise service processing rule for the
# SndInvUsg (INVUSE) enterprise service. The integration framework provides
# implicit variables: irData (StructureData), userInfo, mxTrans, etc.
#
# In MAS 9, the processing class extension is configured via enterprise service
# processing rules. The functions above map to the Java method overrides:
#   processExternalData -> process_external_data()
#   checkBusinessRules  -> check_business_rules()
#   checkAdditionalRules -> check_additional_rules()
#
# The framework calls these functions at the appropriate integration lifecycle
# points based on the launch point configuration.
# =============================================================================
