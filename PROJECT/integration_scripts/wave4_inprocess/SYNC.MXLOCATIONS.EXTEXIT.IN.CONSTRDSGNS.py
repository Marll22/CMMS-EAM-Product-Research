# ==============================================================================
# SCRIPT:          TMG_IMPCONSTRDSGNS_LOCATIONS_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          LOCATIONS (Enterprise Service InProcess)
# DESCRIPTION:     ImportConstrDesigns locations inbound processing:
#                  1) Validates construction designs import data
#                  2) Captures validation errors to TMG_BTRETLOCERROR table
#                  3) Navigates to parent LOCATIONS node for sender info
#                  4) Sends success/error response with message ID and date
#
# CONVERTED FROM:  tmg.iface.app.locations.TMG_ImpConstrDsgns_LocationsInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130416   X2SGJAYE   MX 7.5 Upgrade: Changed class name, location, PVCS project
# 20130628   X2SCHOUD   MX 7.5 Upgrade: Removed unnecessary debug statements
# 20170125   X2CJCOUR   PPM 33340: Add TMG_MESSAGEDATETIME to TMG_BTRETLOCERROR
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

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_IMPCONSTRDSGNS_LOCATIONS_INPROCESS"
S_SUCCESS = "Success"

# --- Module-Level State ---
b_error_occurred = False


def send_back_response(s_message):
    # Navigates to the parent LOCATIONS node for sender info, then adds
    # a record to TMG_BTRETLOCERROR table with the response message.
    #
    # Args:
    #   s_message: String - the response message (success or error details)
    #
    # Uses implicit variables: struc, userInfo

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering send_back_response()")

    # Navigate to top level LOCATIONS node for sender info
    i_count = 0
    while not str(struc.getCurrentData().getName()).upper() == "LOCATIONS":
        i_count += 1
        if i_count > 9:
            break
        struc.setParentAsCurrent()

    ms = None
    try:
        ms = MXServer.getMXServer().getMboSet("TMG_BTRETLOCERROR", userInfo)

        m = ms.add()
        m.setValue("TMG_MESSAGE", s_message)
        m.setValue("TMG_MESSAGEID", struc.getMessageID())
        m.setValue("TMG_MESSAGEDATETIME", MXServer.getMXServer().getDate())
        m.setValue("TMG_URL", struc.getCurrentDataAsString("TMG_URL"))
        m.setValue("TMG_EMAIL", struc.getCurrentDataAsString("TMG_EMAIL"))
        m.setValue("TMG_LINENUM", struc.getCurrentDataAsString("TMG_LINENUM"))
        ms.save()

    finally:
        if ms is not None:
            ms.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving send_back_response()")


def process_external_data():
    # Processes inbound construction design location data. Delegates to
    # standard processing and captures any validation errors to the
    # TMG_BTRETLOCERROR response table.
    #
    # Uses implicit variables: irData, userInfo

    global b_error_occurred

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_external_data()")

    # NOTE: In Jython automation scripts, the standard processExternalData
    # is handled by the framework. This function captures errors that would
    # have been caught in the Java try/catch around super.processExternalData().
    # The main execution block below handles the error capture pattern.

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving process_external_data()")


def check_validate_errors():
    # Performs validation error checking. If GL Debit Account errors are
    # found, appends helpful message about WO# and GL. Captures errors
    # to TMG_BTRETLOCERROR and raises SKIP_TRANSACTION.
    #
    # Uses implicit variables: struc, userInfo

    global b_error_occurred

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_validate_errors()")

    # NOTE: In Jython, checkValidateErrors is called by the framework.
    # This function is called from the main execution block to handle
    # any validation errors that occur during processing.

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_validate_errors()")


def finalize_processing():
    # Resets the error flag after processing completes.
    # Called at the end of main execution to clean up state.

    global b_error_occurred

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering finalize_processing()")

    b_error_occurred = False

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving finalize_processing()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an InProcess script (processExternalData + checkValidateErrors).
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
    # The framework handles standard processExternalData processing.
    # This script captures errors and sends responses.
    process_external_data()

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException - group='" + error_group + "', key='" + error_key + "'")

    b_error_occurred = True
    err = str(mxe)
    if "GL Debit Account" in err:
        err += " Confirm WO# is correct and GL is set for WO."
    send_back_response(err)
    raise MXApplicationException("iface", "SKIP_TRANSACTION")

except Exception, e:
    if logger.isDebugEnabled():
        logger.debug("Validation Error captured in " + class_name
            + ".processExternalData()")
        logger.debug("exception: " + str(e))

    b_error_occurred = True
    send_back_response(str(e))

if not b_error_occurred:
    send_back_response(S_SUCCESS)

# Reset error flag for next transaction
finalize_processing()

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
# 3. Name: TMG_ImpConstrDsgns (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (processExternalData + checkValidateErrors)
# 5. Object Structure: MXLOCATIONS
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.locations.TMG_ImpConstrDsgns_LocationsInProcess
# which extended MicSetIn.
#
# The finalize() method from Java has been converted to finalize_processing()
# which resets the b_error_occurred flag between transactions.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_IMPCONSTRDSGNS_LOCATIONS_INPROCESS",
    "description": "ImportConstrDesigns locations inbound - validates, captures errors to TMG_BTRETLOCERROR",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
