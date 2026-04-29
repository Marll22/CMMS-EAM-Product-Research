# ==============================================================================
# SCRIPT:          TMG.DBMSGTRACKER
# LP:              N/A (Name-based integration binding)
# OBJECT:          MAXINTMSGTRK (Message Tracking)
# DESCRIPTION:     Extends the base message tracking functionality to save
#                  transaction data to the MeaGlobalDir file system instead of
#                  storing the message blob in the database. Supports XML, JSON,
#                  and text message formats organized by external system, date,
#                  and interface name.
#
# CONVERTED FROM:  tmg.iface.mic.TMG_DBMsgTracker
#
# ORIGINAL HISTORY:
# CHG DATE  DEV NTID  DESCRIPTION
# --------  --------  ---------------------------------------------------------
# 20141027  X2SCHOUD  ALM2978: Extend the base message tracking functionality.
# 20190614  X2SCHOUD  ALM5782: Changed message tracking to work like it worked
#                     in MX 7.5.
# 20220301  X2SCHOUD  B-21607: Added the support for JSON messages in
#                     the TMG custom message tracking
#                     functionality.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util import MXApplicationException, MXFormat

from java.io import File, FileOutputStream
from java.text import SimpleDateFormat

logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG.DBMSGTRACKER"


def track_message(msg_properties, data, conn):
    """
    Saves transaction data to the MeaGlobalDir file system organized by
    external system, date folder, and interface name. After writing the file,
    calls the base trackMessage with null data so the database record is
    created without the blob (since file storage replaces DB blob).

    File path pattern:
        MeaGlobalDir/txndata/{extSystem}/{dateFolder}/{ifaceName}/{extSystem}_{ifaceName}_{msgId}.{ext}

    Args:
        msg_properties: Map<String, String> - message properties including:
            MSG_TRK_ENABLED, MSG_TRK_STORE_MSG, MSG_TRK_EXTSYS,
            INTERFACE, mimetype, MEAMessageID
        data: byte[] - the raw message data bytes
        conn: Connection - the database connection

    Returns:
        boolean - True if tracking was successful

    NOTE: Error handling is non-critical - logging occurs but exceptions are
    not propagated to avoid breaking the integration flow.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering track_message()")

    try:
        if data is not None:
            msg_trk_enabled = msg_properties.get("MSG_TRK_ENABLED")
            msg_trk_store_msg = msg_properties.get("MSG_TRK_STORE_MSG")

            if (msg_trk_enabled is not None
                    and MXFormat.stringToBoolean(msg_trk_enabled)
                    and msg_trk_store_msg is not None
                    and MXFormat.stringToBoolean(msg_trk_store_msg)):

                date_format = SimpleDateFormat("yyyyMMdd")
                date_folder = date_format.format(MXServer.getMXServer().getDate())
                ext_system = msg_properties.get("MSG_TRK_EXTSYS")
                iface_name = msg_properties.get("INTERFACE")
                mime_type = msg_properties.get("mimetype")
                mea_msg_id = msg_properties.get("MEAMessageID")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Processing message for extSystem="
                                 + str(ext_system) + ", interface=" + str(iface_name)
                                 + ", msgId=" + str(mea_msg_id))

                # Build directory path
                file_dir = (MicUtil.getMeaGlobalDir() + File.separator + "txndata"
                            + File.separator + str(ext_system)
                            + File.separator + str(date_folder)
                            + File.separator + str(iface_name))

                # Determine file extension from mime type
                file_extension = _get_file_extension(mime_type)

                # Build file name
                file_name = (str(ext_system) + "_" + str(iface_name) + "_"
                             + str(mea_msg_id) + "." + file_extension)

                # Create directories if they don't exist
                dir_obj = File(file_dir)
                if not dir_obj.exists():
                    if not dir_obj.mkdirs():
                        raise MXApplicationException("iface", "errorinerror")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Created directory: " + file_dir)

                # Write data to file
                full_file_name = file_dir + File.separator + file_name
                fo = None
                try:
                    fo = FileOutputStream(File(full_file_name))
                    fo.write(data)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Wrote message data to: "
                                     + full_file_name)
                finally:
                    if fo is not None:
                        fo.close()

    except:
        # Tracking is non-critical - log error but don't throw
        mea_msg_id_val = msg_properties.get("MEAMessageID") if msg_properties is not None else "unknown"
        logger.error("The Transaction for MEAMessageID '" + str(mea_msg_id_val)
                     + "' could not be written to mea-globaldir directory due to an Exception.")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving track_message()")

    # NOTE: In the Java original, super.trackMessage(msgProperties, null, conn) was called
    # here, passing null for data since file storage replaces DB blob. In MAS 9 automation
    # script context, the framework handles the base tracking after this script executes.
    return True


def _get_file_extension(mime_type):
    """
    Determines the file extension based on the MIME type.

    Args:
        mime_type: String - the MIME type of the message

    Returns:
        String - "xml", "json", or "txt"
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering _get_file_extension() with mimeType="
                     + str(mime_type))

    if mime_type is not None:
        mime_lower = mime_type.lower()
        if mime_lower == "application/xml" or mime_lower == "text/xml":
            return "xml"
        elif mime_lower == "application/json" or mime_lower == "text/json":
            return "json"
        else:
            return "txt"
    else:
        return "txt"


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================
# This script extends the DBMsgTracker message tracking functionality.
# In MAS 9, it is configured as a custom message tracker class replacement.
# The integration framework calls track_message() during message processing
# to persist transaction data to the file system.
#
# Configuration:
#   - Set the message tracker class property to reference this script
#   - Ensure MeaGlobalDir is properly configured and writable
#   - MSG_TRK_ENABLED and MSG_TRK_STORE_MSG control activation
# =============================================================================
