# ==============================================================================
# SCRIPT:          TMG_ITMINV_INVCOST_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          INVCOST (Enterprise Service InProcess)
# DESCRIPTION:     ItemInventory InvCost inbound processing:
#                  1) Extracts transaction details from INVENTORY and INVCOST
#                  2) Adds acknowledgment record to TMG_INVENTORY_ACK table
#                  3) Sends success/error response back to sender
#
# CONVERTED FROM:  tmg.iface.app.inventory.TMG_ItmInv_InvCostInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20200730   x2akatuk   Created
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

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_ITMINV_INVCOST_INPROCESS"

# --- Module-Level State ---
s_biztalk_message_id = None
s_src_file_line_num = None
s_src_file_line_cnt = None
s_src_file_path = None
s_email = None
s_message_date_time = None
s_item_num = None
s_orgid = None
s_siteid = None
s_location = None
s_avg_cost = 0.0
b_error_occurred = False


def send_back_response(s_message):
    # Adds a record in the TMG_INVENTORY_ACK table which sends the
    # ItemInventory response message back to the sender.
    #
    # Args:
    #   s_message: String - the response message (success or error details)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_back_response() " + str(s_message))

    inventory_ack_mbo_set = None
    try:
        inventory_ack_mbo_set = MXServer.getMXServer().getMboSet(
            "TMG_INVENTORY_ACK", userInfo)

        inventory_ack_mbo = inventory_ack_mbo_set.add()
        inventory_ack_mbo.setValue("TMG_BIZTALKMESSAGEID", s_biztalk_message_id)
        inventory_ack_mbo.setValue("TMG_SRCFILELINENUM", s_src_file_line_num)
        inventory_ack_mbo.setValue("TMG_SRCFILELINECNT", s_src_file_line_cnt)
        inventory_ack_mbo.setValue("TMG_SRCFILEPATH", s_src_file_path)
        inventory_ack_mbo.setValue("TMG_MESSAGEDATETIME", s_message_date_time)
        inventory_ack_mbo.setValue("TMG_EMAIL", s_email)
        inventory_ack_mbo.setValue("DESCRIPTION", s_message)
        inventory_ack_mbo.setValue("ITEMNUM", s_item_num)
        inventory_ack_mbo.setValue("LOCATION", s_location)
        inventory_ack_mbo.setValue("ORGID", s_orgid)
        inventory_ack_mbo.setValue("SITEID", s_siteid)
        inventory_ack_mbo.setValue("AVGCOST", s_avg_cost)
        inventory_ack_mbo_set.save()
        inventory_ack_mbo_set.commit()

    except MXApplicationException, mxe:
        raise MXApplicationException("iface", "tmg_mxinventory_ack-error_table", mxe)

    finally:
        if inventory_ack_mbo_set is not None:
            inventory_ack_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting send_back_response()")


def process_external_data():
    # Processes inbound INVCOST data. Extracts field values from INVENTORY
    # and INVCOST child nodes, then delegates to standard processing.
    # Captures AVGCOST from INVCOST child for acknowledgment.
    #
    # Uses implicit variables: irData, userInfo, mxTrans

    global s_biztalk_message_id, s_src_file_line_num, s_src_file_line_cnt
    global s_src_file_path, s_email, s_message_date_time
    global s_item_num, s_orgid, s_siteid, s_location, s_avg_cost
    global b_error_occurred

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    try:
        # Get the field values from INVENTORY
        s_biztalk_message_id = irData.getCurrentDataAsString("TMG_BIZTALKMESSAGEID")
        s_src_file_line_num = irData.getCurrentDataAsString("TMG_SRCFILELINENUM")
        s_src_file_line_cnt = irData.getCurrentDataAsString("TMG_SRCFILELINECNT")
        s_src_file_path = irData.getCurrentDataAsString("TMG_SRCFILEPATH")
        s_email = irData.getCurrentDataAsString("TMG_EMAIL")
        s_message_date_time = irData.getCurrentDataAsDate("TMG_MESSAGEDATETIME")
        s_item_num = irData.getCurrentDataAsString("ITEMNUM")
        s_location = irData.getCurrentDataAsString("LOCATION")
        s_orgid = irData.getCurrentDataAsString("ORGID")
        s_siteid = irData.getCurrentDataAsString("SITEID")

        # Get the field values from INVCOST child
        inv_cost_list = irData.getChildrenData("INVCOST")
        if inv_cost_list.size() > 0:
            irData.setAsCurrent(inv_cost_list, 0)
            s_avg_cost = irData.getCurrentDataAsDouble("AVGCOST")
            irData.setParentAsCurrent()

        if logger.isDebugEnabled():
            logger.debug(class_name + ": ITEMNUM=" + str(s_item_num)
                + ", LOCATION=" + str(s_location)
                + ", AVGCOST=" + str(s_avg_cost))

    except Exception, e:
        if logger.isDebugEnabled():
            logger.debug("Validation Error captured in " + class_name
                + ".process_external_data()")
            logger.debug("stacktrace: " + str(e))
        b_error_occurred = True
        exception_text = str(e)
        if "INHERIT did not validate" in exception_text:
            exception_text = "The specified Item does not currently exist"
        send_back_response(exception_text)
        if mxTrans is not None:
            mxTrans.clear()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_external_data()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an InProcess script (processExternalData override).
# Implicit variables available in Enterprise Service InProcess scripts:
#   irData      - StructureData for the inbound record (processExternalData)
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   tableName   - The target table name
#   mxTrans     - The current MXTransaction
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    process_external_data()

    if not b_error_occurred:
        send_back_response("Success")

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException - group='" + error_group + "', key='" + error_key + "'")
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error: " + str(e))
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
# 3. Name: TMG_ItmInv (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData)
# 5. Object Structure: MXINVCOST
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.inventory.TMG_ItmInv_InvCostInProcess
# which extended MicSetIn and implemented MboConstants.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_ITMINV_INVCOST_INPROCESS",
    "description": "ItemInventory InvCost inbound - extracts AVGCOST, sends acknowledgment to TMG_INVENTORY_ACK",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
