# *****************************************************************************
#
#  SCRIPT:          tmg_external_service
#  LP:              N/A (Utility module - imported by other scripts)
#  OBJECT:          N/A (Utility module)
#  DESCRIPTION:     TMG_ExternalService is the custom ExternalService utility
#                   module used by Maximo for External Service integration.
#                   Provides functions for invoice-matched PO line retrieval,
#                   POET validation, and PT validation via Apigee/Oracle
#                   web services.
#
#  CONVERTED FROM:  tmg.iface.app.common.TMG_ExternalService.java
#
#  ORIGINAL HISTORY:
#  CHG DATE  DEV NTID  DESCRIPTION
#  --------  --------  ---------------------------------------------------------
#  20231020  X2NFIGUR  Created
#
#  CONVERSION HISTORY:
#  CHG DATE  DEV NTID  DESCRIPTION
#  --------  --------  ---------------------------------------------------------
#  20260226  SPIDERMAN Converted from Java to Jython utility module for MAS 9
#
#  PWC REVIEW: Pending
#
# *****************************************************************************

from java.text import SimpleDateFormat
from java.util import HashMap

from com.ibm.json.java import JSONArray
from com.ibm.json.java import JSONObject
from com.ibm.tivoli.maximo.fdmbo import ExternalResourceProcessor

from psdi.iface.mic import IntegrationContext
from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util import MXApplicationException

# ---------------------------------------------------------------------------
# Module-level logger and class name for enter/exit logging
# ---------------------------------------------------------------------------
logger = MicUtil.INTEGRATIONLOGGER
class_name = "tmg_external_service"


def get_invoice_matched_po_lines(po_number):
    # Calls Apigee/Oracle Web Service to match Maximo PO Lines
    # against related Oracle Invoice Lines activity.
    # Args:
    #   po_number (str): The PO number to look up
    # Returns:
    #   dict: Map with keys po_number, matched_polines, unmatched_polines, error_message
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".get_invoice_matched_po_lines()")

    result_map = {}

    try:
        if logger.isDebugEnabled():
            logger.debug(class_name + ".get_invoice_matched_po_lines() - Building request for PO: " + str(po_number))

        # Build the query JSON payload
        nes_query_obj = JSONObject()
        query_obj = JSONObject()
        nes_query_obj.put("PO_Number", po_number)
        query_obj.put("query", nes_query_obj)

        query_data = query_obj.serialize(True)

        # Set up the integration context with the query data
        ctx = IntegrationContext.getCurrentContext()
        if ctx is not None:
            ctx.setProperty("queryData", query_data)
        else:
            ctx = IntegrationContext.createCurrentContext()
            ctx.setProperty("queryData", query_data)

        if logger.isDebugEnabled():
            logger.debug("getInvoiceMatchedPOLines Request: \n" + query_data)

        # Call the external service via ExternalResourceProcessor
        logger.info(class_name + ".get_invoice_matched_po_lines() - Invoking TMG_POMATCHEDINVCSVC for PO: " + str(po_number))
        processor = ExternalResourceProcessor(
            "TMG_POMATCHEDINVCSVC", MXServer.getMXServer().getSystemUserInfo())
        json_obj = processor.processResource()

        if logger.isDebugEnabled():
            logger.debug("Response: \n" + json_obj.serialize(True))

        # Parse the Output array from the response
        output_array = json_obj.get("Output")
        itr = output_array.iterator()
        record_type = None

        while itr.hasNext():
            pair = itr.next()
            for key_str in pair.keySet():
                if key_str == "PO_NUM":
                    key_value = pair.get(key_str)
                    if key_value is not None:
                        result_map["po_number"] = str(key_value)
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ".get_invoice_matched_po_lines() - PO_NUM: " + str(key_value))

                elif key_str == "AP_INV_EXISTS":
                    key_value = pair.get(key_str)
                    if key_value is not None:
                        record_type = str(key_value)
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ".get_invoice_matched_po_lines() - AP_INV_EXISTS: " + str(key_value))

                elif key_str == "PO_LINE_NUMS":
                    key_value = pair.get(key_str)
                    if key_value is not None:
                        if record_type == "Y":
                            result_map["matched_polines"] = str(key_value)
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".get_invoice_matched_po_lines() - Matched PO lines: " + str(key_value))
                        elif record_type == "N":
                            result_map["unmatched_polines"] = str(key_value)
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".get_invoice_matched_po_lines() - Unmatched PO lines: " + str(key_value))

                elif key_str == "ERROR_MSG":
                    key_value = pair.get(key_str)
                    if key_value is not None:
                        if str(key_value) != "":
                            result_map["error_message"] = str(key_value)
                            logger.info(class_name + ".get_invoice_matched_po_lines() - Error from service: " + str(key_value))
                        else:
                            result_map["error_message"] = "Success"
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".get_invoice_matched_po_lines() - Service returned Success")

        if logger.isDebugEnabled():
            logger.debug("Leaving " + class_name + ".get_invoice_matched_po_lines()")

    except MXApplicationException, e:
        # Re-raise MXApplicationException as-is (already formatted)
        raise e
    except Exception, e:
        logger.error(class_name + ".get_invoice_matched_po_lines() - Exception: " + str(e.getMessage()))
        param = [e.getMessage()]
        raise MXApplicationException("iface", "tmg_externalserviceerror", param)

    return result_map


def validate_poet(project_number, exp_org, exp_type_code, task_number, business_unit):
    # Calls the POET Web Service to validate the POET combination
    # and returns the status of the POET combination.
    # Args:
    #   project_number (str): Oracle project number
    #   exp_org (str): Expenditure organization
    #   exp_type_code (str): Expenditure type code
    #   task_number (str): Task number
    #   business_unit (str): Business unit name
    # Returns:
    #   dict: Map with keys status and error_message
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".validate_poet()")

    status_exists = False
    error_msg_tag_exists = False
    status = None
    result_map = {}

    if enable_poet_validation():
        try:
            if logger.isDebugEnabled():
                logger.debug(class_name + ".validate_poet() - Building POET request: project=" + str(project_number)
                    + " expOrg=" + str(exp_org) + " expType=" + str(exp_type_code)
                    + " task=" + str(task_number) + " bu=" + str(business_unit))

            # Build the query JSON payload
            query_obj = JSONObject()
            query_obj.put("Pi_Calling_System", "MAXIMO")
            query_obj.put("Pi_Project_Number", project_number)
            query_obj.put("Pi_Exp_Organization", exp_org)
            query_obj.put("Pi_Exp_Type_Code", exp_type_code)
            query_obj.put("Pi_Task_Number", task_number)
            query_obj.put("Pi_Exp_Date",
                SimpleDateFormat("dd-MMM-yyyy").format(MXServer.getMXServer().getDate()))
            query_obj.put("Pi_Bu_Name", business_unit)

            query_data = query_obj.serialize(True)

            # Set up the integration context with the query data
            ctx = IntegrationContext.getCurrentContext()
            if ctx is not None:
                ctx.setProperty("queryData", query_data)
            else:
                ctx = IntegrationContext.createCurrentContext()
                ctx.setProperty("queryData", query_data)

            if logger.isDebugEnabled():
                logger.debug("POET Request: \n" + query_data)

            # Call the external service via ExternalResourceProcessor
            logger.info(class_name + ".validate_poet() - Invoking TMG_POETSVCPOET for project: " + str(project_number))
            processor = ExternalResourceProcessor(
                "TMG_POETSVCPOET", MXServer.getMXServer().getSystemUserInfo())
            json_obj = processor.processResource()

            if logger.isDebugEnabled():
                logger.debug("POET Response: \n" + json_obj.serialize(True))

            # Parse the result array from the response
            result_array = json_obj.get("result")
            itr = result_array.iterator()

            while itr.hasNext():
                pair = itr.next()
                for key_str in pair.keySet():
                    if key_str == "po_status_code":
                        key_value = pair.get(key_str)
                        if key_value is not None:
                            status_exists = True
                            status = str(key_value)
                            result_map["status"] = status
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".validate_poet() - po_status_code: " + status)

                    elif key_str == "po_return_message":
                        error_msg_tag_exists = True
                        key_value = pair.get(key_str)
                        if key_value is not None:
                            result_map["error_message"] = str(key_value)
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".validate_poet() - po_return_message: " + str(key_value))
                        else:
                            result_map["error_message"] = ""
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".validate_poet() - po_return_message is null, set to empty")

            # Validate response structure
            if status_exists:
                if status is not None and status.lower() == "invalid":
                    logger.info(class_name + ".validate_poet() - POET validation returned Invalid status")
                    if not error_msg_tag_exists:
                        param = ["The 'po_return_message' tag does not exist in the POET response"]
                        raise MXApplicationException("iface", "tmg_externalserviceerror", param)
            else:
                logger.info(class_name + ".validate_poet() - po_status_code tag missing from POET response")
                param = ["The 'po_status_code' tag does not exist in the POET response"]
                raise MXApplicationException("iface", "tmg_externalserviceerror", param)

            if logger.isDebugEnabled():
                logger.debug("Leaving " + class_name + ".validate_poet()")

        except MXApplicationException, e:
            # Re-raise MXApplicationException as-is (already formatted)
            raise e
        except Exception, e:
            logger.error(class_name + ".validate_poet() - Exception: " + str(e.getMessage()))
            param = [e.getMessage()]
            raise MXApplicationException("iface", "tmg_externalserviceerror", param)
    else:
        logger.info(class_name + ".validate_poet() - POET validation disabled, returning Valid")
        result_map["status"] = "Valid"
        result_map["error_message"] = ""

    return result_map


def validate_pt(project_number, task_number, business_unit):
    # Calls the POET Web Service to validate the PT (Project-Task)
    # combination and returns the status of the PT combination.
    # Args:
    #   project_number (str): Oracle project number
    #   task_number (str): Task number
    #   business_unit (str): Business unit name
    # Returns:
    #   dict: Map with keys status and error_message
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".validate_pt()")

    status_exists = False
    error_msg_tag_exists = False
    status = None
    result_map = {}

    if enable_poet_validation():
        try:
            if logger.isDebugEnabled():
                logger.debug(class_name + ".validate_pt() - Building PT request: project=" + str(project_number)
                    + " task=" + str(task_number) + " bu=" + str(business_unit))

            # Build the nested query JSON payload
            data_obj = JSONObject()
            data_obj.put("pi_bu_name", business_unit)
            data_obj.put("pi_calling_system", "MAXIMO")
            data_obj.put("pi_exp_date",
                SimpleDateFormat("dd-MMM-yyyy").format(MXServer.getMXServer().getDate()))
            data_obj.put("pi_project_number", project_number)
            data_obj.put("pi_task_number", task_number)

            query_obj = JSONObject()
            query_obj.put("PTSgmtReq", data_obj)

            query_data = query_obj.serialize(True)

            # Set up the integration context with the query data
            ctx = IntegrationContext.getCurrentContext()
            if ctx is not None:
                ctx.setProperty("queryData", query_data)
            else:
                ctx = IntegrationContext.createCurrentContext()
                ctx.setProperty("queryData", query_data)

            if logger.isDebugEnabled():
                logger.debug("PT Request: \n" + query_data)

            # Call the external service via ExternalResourceProcessor
            logger.info(class_name + ".validate_pt() - Invoking TMG_POETSVCPT for project: " + str(project_number))
            processor = ExternalResourceProcessor(
                "TMG_POETSVCPT", MXServer.getMXServer().getSystemUserInfo())
            json_obj = processor.processResource()

            if logger.isDebugEnabled():
                logger.debug("PT Response: \n" + json_obj.serialize(True))

            # Parse the result array from the response
            result_array = json_obj.get("result")
            itr = result_array.iterator()

            while itr.hasNext():
                pair = itr.next()
                for key_str in pair.keySet():
                    if key_str == "po_status_code":
                        key_value = pair.get(key_str)
                        if key_value is not None:
                            status_exists = True
                            status = str(key_value)
                            result_map["status"] = status
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".validate_pt() - po_status_code: " + status)

                    elif key_str == "po_return_message":
                        error_msg_tag_exists = True
                        key_value = pair.get(key_str)
                        if key_value is not None:
                            result_map["error_message"] = str(key_value)
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".validate_pt() - po_return_message: " + str(key_value))
                        else:
                            result_map["error_message"] = ""
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ".validate_pt() - po_return_message is null, set to empty")

            # Validate response structure
            if status_exists:
                if status is not None and status.lower() == "invalid":
                    logger.info(class_name + ".validate_pt() - PT validation returned Invalid status")
                    if not error_msg_tag_exists:
                        param = ["The 'po_return_message' tag does not exist in the PT response"]
                        raise MXApplicationException("iface", "tmg_externalserviceerror", param)
            else:
                logger.info(class_name + ".validate_pt() - po_status_code tag missing from PT response")
                param = ["The 'po_status_code' tag does not exist in the PT response"]
                raise MXApplicationException("iface", "tmg_externalserviceerror", param)

            if logger.isDebugEnabled():
                logger.debug("Leaving " + class_name + ".validate_pt()")

        except MXApplicationException, e:
            # Re-raise MXApplicationException as-is (already formatted)
            raise e
        except Exception, e:
            logger.error(class_name + ".validate_pt() - Exception: " + str(e.getMessage()))
            param = [e.getMessage()]
            raise MXApplicationException("iface", "tmg_externalserviceerror", param)
    else:
        logger.info(class_name + ".validate_pt() - POET validation disabled, returning Valid")
        result_map["status"] = "Valid"
        result_map["error_message"] = ""

    return result_map


def enable_poet_validation():
    # Checks the value of system property tmg_mxe.int.poetservice.enabled
    # to decide whether POET service validation is enabled.
    # Returns:
    #   bool: True if POET validation is enabled, False if disabled
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".enable_poet_validation()")

    enable_poet = True
    poet_enabled = MXServer.getMXServer().getProperty("tmg_mxe.int.poetservice.enabled")

    if poet_enabled is not None and str(poet_enabled).lower() == "0":
        enable_poet = False
        logger.info("POET Service validation is disabled. Please turn on the POET service validation if required.")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ".enable_poet_validation() - POET validation is enabled (property value: " + str(poet_enabled) + ")")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + ".enable_poet_validation() - returning " + str(enable_poet))
    return enable_poet
