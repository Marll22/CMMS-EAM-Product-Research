# ==============================================================================
# SCRIPT:          TMG_POXMIT_PO_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          PO (Publish Channel UserExit)
# DESCRIPTION:     When poline type is ITEM and manufacturer data present,
#                  populate TMG_MFGANDPARTNUMLST and TMG_MANFPARTNBR fields.
#                  Also trims attribute values via tmg_iface_util.
#
# CONVERTED FROM:  tmg.iface.app.po.TMG_POXmit_POUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20110601   GP         Created
# 20120604   GP         CC5052441-8- MEA: Only send MFG/PN for associated org
#                        on EDI POs
# 20130813   X2SCHOUD   MX 7.5 Upgrade: Changed class name, changed class
#                        location, and moved source code to new PVCS project.
# 20160913   X2CJCOUR   PPM 32117 - Trim TMG_EQUIPNUM for POTransmit.
# 20240716   X2CJCOUR   AG-B-72907 - MIF: POTransmit Modify Fields for cXML
#                        Purchasing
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
from java.util import ArrayList
from wave1_utilities.tmg_iface_util import evaluate_trimming_of_attr_values

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_POXMIT_PO_USEREXIT"


def get_manufacturer_info(data):
    # If POLINE Type is "ITEM", go through all inventory vendors for the item
    # to get its manufacturers and manufacturer part numbers. Sets
    # TMG_MFGANDPARTNUMLST and TMG_MANFPARTNBR on each POLINE child.
    #
    # Args:
    #   data: StructureData (erData) - the outbound external record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering get_manufacturer_info()")

    org_id = data.getCurrentData("ORGID")
    site_id = data.getCurrentData("SITEID")
    po_num = data.getCurrentData("PONUM")
    po_revision_num = data.getCurrentData("REVISIONNUM")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": ORGID = '" + str(org_id) + "'")
        logger.debug(class_name + ": SITEID = '" + str(site_id) + "'")
        logger.debug(class_name + ": PONUM = '" + str(po_num) + "'")
        logger.debug(class_name + ": REVISIONNUM = '" + str(po_revision_num) + "'")

    l_po_lines = data.getChildrenData("POLINE")
    l_size = l_po_lines.size()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": POLINE children count = " + str(l_size))

    o_po_line_set = None
    o_inv_vendor_set = None
    dstnct_mfg_part_no_list = ArrayList()

    try:
        for i in range(l_size):
            data.setAsCurrent(l_po_lines, i)

            line_type = data.getCurrentData("LINETYPE")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": POLINE[" + str(i) + "] LINETYPE = '" + str(line_type) + "'")

            if line_type == "ITEM":
                item_num = data.getCurrentData("ITEMNUM")
                is_item_null = data.isCurrentDataNull("ITEMNUM")
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": POLINE[" + str(i) + "] ITEMNUM = '" + str(item_num) + "', isNull = " + str(is_item_null))

                if not is_item_null:
                    manufacturer_info = ""
                    manufacturer_part_num_info = ""

                    sqlf = SqlFormat(userInfo, "ponum=:1 and polinenum=:2 and revisionnum=:3 and siteid=:4 and orgid=:5")
                    sqlf.setObject(1, "POLINE", "ponum", po_num)
                    sqlf.setObject(2, "POLINE", "polinenum", data.getCurrentData("POLINENUM"))
                    sqlf.setObject(3, "POLINE", "revisionnum", po_revision_num)
                    sqlf.setObject(4, "POLINE", "siteid", site_id)
                    sqlf.setObject(5, "POLINE", "orgid", org_id)

                    o_po_line_set = MXServer.getMXServer().getMboSet("POLINE", userInfo)
                    o_po_line_set.setWhere(sqlf.format())

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": POLINE query where = '" + str(sqlf.format()) + "'")

                    o_inv_vendor = None

                    if not o_po_line_set.isEmpty():
                        o_po_line = o_po_line_set.moveFirst()
                        o_inv_vendor_set = o_po_line.getMboSet("INVVENDORPOLMFRS")

                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": INVVENDORPOLMFRS empty = " + str(o_inv_vendor_set.isEmpty()))

                        if not o_inv_vendor_set.isEmpty():
                            o_inv_vendor = o_inv_vendor_set.moveFirst()
                    else:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": POLINE MboSet is empty for current line")

                    # Build manufacturer info string
                    if o_inv_vendor is not None:
                        while o_inv_vendor is not None:
                            manufacturer = o_inv_vendor.getString("MANUFACTURER")
                            if manufacturer is None or manufacturer == "":
                                manufacturer = "~"
                            tmg_mfgpartnum = o_inv_vendor.getString("TMG_MFGPARTNUM")
                            if tmg_mfgpartnum is None or tmg_mfgpartnum == "":
                                tmg_mfgpartnum = "~"

                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": MANUFACTURER = '" + str(manufacturer) + "', TMG_MFGPARTNUM = '" + str(tmg_mfgpartnum) + "'")

                            combo_key = str(manufacturer) + str(tmg_mfgpartnum)
                            if not dstnct_mfg_part_no_list.contains(combo_key):
                                dstnct_mfg_part_no_list.add(combo_key)
                                manufacturer_info = manufacturer_info + str(manufacturer) + "~" + str(tmg_mfgpartnum) + "|"
                                manufacturer_part_num_info = manufacturer_part_num_info + str(tmg_mfgpartnum) + "|"

                            o_inv_vendor = o_inv_vendor_set.moveNext()

                    data.setCurrentData("TMG_MFGANDPARTNUMLST", manufacturer_info)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Set TMG_MFGANDPARTNUMLST = '" + str(manufacturer_info) + "'")

                    if data.getCurrentData("TMG_MFGPARTNUM") is None:
                        data.setCurrentData("TMG_MANFPARTNBR", manufacturer_part_num_info)
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Set TMG_MANFPARTNBR = '" + str(manufacturer_part_num_info) + "'")

                    if o_inv_vendor_set is not None:
                        o_inv_vendor_set.close()
                        o_inv_vendor_set = None

                    if o_po_line_set is not None:
                        o_po_line_set.close()
                        o_po_line_set = None

            # Trim attribute values for each POLINE
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Calling evaluate_trimming_of_attr_values for POLINE[" + str(i) + "]")
            evaluate_trimming_of_attr_values(extSystem, data, userInfo, False)
            dstnct_mfg_part_no_list.clear()

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Leaving get_manufacturer_info()")

    finally:
        if o_inv_vendor_set is not None:
            o_inv_vendor_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed o_inv_vendor_set in finally")
        if o_po_line_set is not None:
            o_po_line_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed o_po_line_set in finally")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData    - StructureData for the external (outbound) record
#   irData    - StructureData for the internal record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

try:
    erData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": erData.breakData() completed")

    # Trim attribute values on the PO object
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Calling evaluate_trimming_of_attr_values for PO object")
    evaluate_trimming_of_attr_values(extSystem, erData, userInfo, False)

    # Get manufacturer info for POLINE children
    get_manufacturer_info(erData)

    # Ensure parent is current after processing children
    if not erData.isInCurrentData("POID"):
        erData.setParentAsCurrent()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Reset to parent (POID not in current data)")

except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_POXMIT_PO_USEREXIT",
    "description": "Populate TMG_MFGANDPARTNUMLST and TMG_MANFPARTNBR for ITEM POLINEs, trim attribute values",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
