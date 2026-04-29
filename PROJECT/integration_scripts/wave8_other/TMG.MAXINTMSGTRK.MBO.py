# ==============================================================================
# SCRIPT:          TMG.MAXINTMSGTRK.MBO
# LP:              N/A (Name-based integration binding)
# OBJECT:          MAXINTMSGTRK
# DESCRIPTION:     Extends the base message tracking MBO class. Reads transaction
#                  data files from MeaGlobalDir and displays them in the Message
#                  Tracking application UI. Supports XML, JSON, and text formats.
#
# CONVERTED FROM:  tmg.iface.app.intmsgtrk.TMG_MaxIntMsgTrk
#
# ORIGINAL HISTORY:
# CHG DATE  DEV NTID  DESCRIPTION
# --------  --------  ---------------------------------------------------------
# 20140804  X2SCHOUD  MX 7.5 Upgrade:  Extended the base message tracking
#                                      MBO class.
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
from psdi.iface.util import XMLUtils
from psdi.mbo import MboConstants
from psdi.util import MXSystemException

from java.io import File, FileInputStream
from java.nio.charset import StandardCharsets
from java.text import SimpleDateFormat

logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG.MAXINTMSGTRK.MBO"


def display_msg():
    """
    Overrides the base displayMsg() method. Gets the message from MeaGlobalDir
    and displays it in the Message Tracking application UI.

    The implicit 'mbo' variable provides access to the current MAXINTMSGTRK record.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering display_msg()")

    date_folder = None
    file_extension = None

    ext_sys_name = mbo.getString("extsysname")
    iface_name = mbo.getString("ifacename")
    msg_id = mbo.getString("meamsgid")
    mime_type = mbo.getString("mimetype")

    # Format the date folder from initialdatetime
    date_format = SimpleDateFormat("yyyyMMdd")
    date_folder = date_format.format(mbo.getDate("initialdatetime"))

    # Determine file extension based on mime type
    if mime_type is not None:
        mime_lower = mime_type.lower()
        if mime_lower == "application/xml" or mime_lower == "text/xml":
            file_extension = "xml"
        elif mime_lower == "application/json" or mime_lower == "text/json":
            file_extension = "json"
        else:
            file_extension = "txt"
    else:
        file_extension = "txt"

    # Build the file path: MeaGlobalDir/txndata/{extSysName}/{dateFolder}/{ifaceName}/{extSysName}_{ifaceName}_{msgId}.{ext}
    file_dir = (MicUtil.getMeaGlobalDir() + File.separator + "txndata" + File.separator
                + ext_sys_name + File.separator + date_folder + File.separator + iface_name)
    file_in_dir = (file_dir + File.separator + ext_sys_name + "_" + iface_name + "_"
                   + msg_id + "." + file_extension)
    file_object = File(file_in_dir)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": File path resolved to: " + file_in_dir)

    set_message_data(file_object, file_extension)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving display_msg()")


def set_message_data(file_object, file_extension):
    """
    Converts the data from file to byte and from byte to String.
    Sets the origmsg field on the current MBO with the formatted message data.

    Args:
        file_object: java.io.File reference to the transaction data file
        file_extension: String indicating the file type (xml, json, txt)
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_message_data()")

    string_data = None
    data = None

    try:
        if file_object.exists():
            data = bytearray(int(file_object.length()))
            fis = None
            try:
                fis = FileInputStream(file_object)
                fis.read(data)
            finally:
                if fis is not None:
                    fis.close()

            if file_extension.lower() == "xml":
                string_data = str(java.lang.String(XMLUtils.prettyPrintXML(data), StandardCharsets.UTF_8))
            elif file_extension.lower() == "json":
                string_data = MicUtil.prettyPrintJSON(data)
            else:
                string_data = str(java.lang.String(data, StandardCharsets.UTF_8))

            if logger.isDebugEnabled():
                logger.debug(class_name + ": Successfully read and formatted message data"
                             + " (" + file_extension + " format)")
        else:
            string_data = "The message does not exist in the 'MeaGlobalDir' directory"
            if logger.isDebugEnabled():
                logger.debug(class_name + ": File does not exist at path: "
                             + file_object.getAbsolutePath())

        mbo.setValue("origmsg", string_data,
                     MboConstants.NOVALIDATION_AND_NOACTION | MboConstants.NOACCESSCHECK)

    except:
        # IOException fallback: set origmsg with raw UTF-8 bytes
        if logger.isDebugEnabled():
            logger.debug(class_name + ": IOException reading file, falling back to raw bytes")
        try:
            if data is not None:
                # 11L = NOVALIDATION_AND_NOACTION | NOACCESSCHECK flags
                mbo.setValue("origmsg", str(java.lang.String(data, "UTF-8")), 11)
            else:
                raise MXSystemException("system", "major")
        except:
            raise MXSystemException("system", "major")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_message_data()")


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================
# This script is bound to the MAXINTMSGTRK object via an object launch point.
# The action trigger (e.g., DISPLAY) invokes display_msg() to load the
# transaction data file and populate the origmsg field for UI display.
# =============================================================================
display_msg()
