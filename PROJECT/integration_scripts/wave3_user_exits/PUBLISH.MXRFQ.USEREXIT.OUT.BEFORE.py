# ==============================================================================
# SCRIPT:          TMG_SENDRFQ_RFQ_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          RFQ (Enterprise Channel UserExit)
# DESCRIPTION:     RFQ user exit for inbound and outbound integration.
#                  Inbound: breakData, query RFQ for SITEID, loop RFQVENDOR
#                  children to validate vendor, loop QUOTATIONLINE children
#                  to validate ITEMNUM against RFQLINE, remove invalid records,
#                  set DESCRIPTION_LONGDESCRIPTION.
#                  Outbound: breakData, populate TMG_INVVNDRMFG from INVVENDOR
#                  or RFQLINE manufacturer data.
#
# CONVERTED FROM:  tmg.iface.app.rfq.TMG_SendRFQ_RFQUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20191022   x2cjcour   Created. PPM 40514 - GEP Implementation: Maximo/SMART
#                        Integration - RFQs (MIF)
# 20191213   x2cjcour   PPM 40514 - Update to populate TMG_INVVNDRMFG from
#                        INVVENDOR or RFQLINE data.
# 20200227   x2cjcour   PPM 40514 - Update to populate RFQ.SITEID at RFQ level.
# 20200316   x2cjcour   PPM 40514 - Update to use RFQ.SITEID instead of
#                        RFQLINE.ORGID to find manufacturers.
# 20200326   x2cjcour   PPM 40514 - Update to use correct query for manufacturers.
# 20200429   x2cjcour   PPM 40514 - Update to account for non-item rfq line types.
# 20200429   x2cjcour   PPM 40514 - Update to remove DESCRIPTION as validation.
# 20200429   x2cjcour   PPM 40514 - Update to set QUOTATIONLINE.DESCRIPTION_LONGDESCRIPTION.
# 20200818   x2cjcour   PPM 41959 - RFQ created POs with lines getting only
#                        line 1 long descr on all lines.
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
from psdi.util import MXApplicationException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SENDRFQ_RFQ_USEREXIT"


def set_user_value_in(data):
    # Process inbound RFQ data: retrieve SITEID, validate vendors,
    # validate QUOTATIONLINE items against RFQLINE.
    #
    # Args:
    #   data: StructureData (irData) - the inbound record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_user_value_in()")

    data.breakData()

    rfq_num = data.getCurrentData("RFQNUM")
    rfq_line_num = None
    qtn_line_item_num = ""
    site_id = None
    curr_vendor = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": RFQNUM = " + str(rfq_num))

    rfq_mbo_set = MXServer.getMXServer().getMboSet("RFQ", userInfo)
    rfq_vendor_mbo_set = MXServer.getMXServer().getMboSet("RFQVENDOR", userInfo)
    rfq_line_mbo_set = MXServer.getMXServer().getMboSet("RFQLINE", userInfo)

    try:
        # Retrieve RFQ.SITEID from Maximo as eSentry does not store this
        sqlf = SqlFormat(userInfo, "rfqnum=:1 and orgid=:2")
        sqlf.setObject(1, "RFQ", "rfqnum", rfq_num)
        sqlf.setObject(2, "RFQ", "orgid", data.getCurrentData("ORGID"))

        rfq_mbo_set.setWhere(sqlf.format())
        rfq_mbo = rfq_mbo_set.moveFirst()

        if not rfq_mbo_set.isEmpty() and rfq_mbo_set.count() == 1:
            site_id = rfq_mbo.getString("SITEID")
            data.setCurrentData("SITEID", site_id)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Retrieved SITEID = " + str(site_id))
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Invalid RFQNUM - not found or multiple matches")
            raise MXApplicationException("rfq", "InvalidRFQNum")

        # Loop through RFQVENDOR children
        rfq_vendor_lines = data.getChildrenData("RFQVENDOR")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": RFQVENDOR children count = " + str(rfq_vendor_lines.size()))

        for rfq_line_count in range(rfq_vendor_lines.size()):
            data.setAsCurrent(rfq_vendor_lines, rfq_line_count)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": Processing RFQVENDOR[" + str(rfq_line_count) + "]")

            # Retrieve full RFQVENDOR.VENDOR value from Maximo using 13 char substr
            sqlf1 = SqlFormat(userInfo, "rfqnum=:1 and substr(vendor,0,13)=:2 and siteid=:3")
            sqlf1.setObject(1, "RFQVENDOR", "rfqnum", rfq_num)
            sqlf1.setObject(2, "RFQVENDOR", "vendor", data.getCurrentData("VENDOR"))
            sqlf1.setObject(3, "RFQVENDOR", "siteid", site_id)

            rfq_vendor_mbo_set.setWhere(sqlf1.format())
            rfq_vendor_mbo = rfq_vendor_mbo_set.moveFirst()

            if not rfq_vendor_mbo_set.isEmpty() and rfq_vendor_mbo_set.count() == 1:
                curr_vendor = rfq_vendor_mbo.getString("VENDOR")
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Retrieved Vendor = " + str(curr_vendor))
                data.setCurrentData("VENDOR", curr_vendor)
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Vendor mismatch for RFQVENDOR")
                raise MXApplicationException("iface", "QUOTATIONLINEVendorMismatch")

            # Validate QUOTATIONLINE children against RFQLINE
            qtn_line_lines = data.getChildrenData("QUOTATIONLINE")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": QUOTATIONLINE children count = " + str(qtn_line_lines.size()))

            for qtn_line_count in range(qtn_line_lines.size()):
                data.setAsCurrent(qtn_line_lines, qtn_line_count)

                rfq_line_num = data.getCurrentData("RFQLINENUM")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": QUOTATIONLINE[" + str(qtn_line_count) + "] RFQLINENUM = " + str(rfq_line_num))

                item_num = data.getCurrentDataAsString("ITEMNUM")

                if item_num is not None and item_num != "":
                    qtn_line_item_num = item_num
                    sqlf2 = SqlFormat(userInfo, "rfqnum=:1 and rfqlinenum=:2 and siteid=:3 and itemnum=:4")
                    sqlf2.setObject(1, "RFQLINE", "rfqnum", rfq_num)
                    sqlf2.setObject(2, "RFQLINE", "rfqlinenum", rfq_line_num)
                    sqlf2.setObject(3, "RFQLINE", "siteid", site_id)
                    sqlf2.setObject(4, "RFQLINE", "itemnum", qtn_line_item_num)
                    rfq_line_mbo_set.setWhere(sqlf2.format())
                    rfq_line_mbo_set.reset()
                else:
                    sqlf2 = SqlFormat(userInfo, "rfqnum=:1 and rfqlinenum=:2 and siteid=:3")
                    sqlf2.setObject(1, "RFQLINE", "rfqnum", rfq_num)
                    sqlf2.setObject(2, "RFQLINE", "rfqlinenum", rfq_line_num)
                    sqlf2.setObject(3, "RFQLINE", "siteid", site_id)
                    rfq_line_mbo_set.setWhere(sqlf2.format())
                    rfq_line_mbo_set.reset()

                if rfq_line_mbo_set.isEmpty():
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": RFQLINE not found, removing QUOTATIONLINE record")
                    data.removeCurrentData()
                else:
                    rfq_line_mbo = rfq_line_mbo_set.moveFirst()
                    long_desc = rfq_line_mbo.getString("DESCRIPTION_LONGDESCRIPTION")
                    data.setCurrentData("DESCRIPTION_LONGDESCRIPTION", long_desc)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Set DESCRIPTION_LONGDESCRIPTION from RFQLINE")

                data.setCurrentData("VENDOR", curr_vendor)

    finally:
        if rfq_mbo_set is not None:
            rfq_mbo_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed rfq_mbo_set")
        if rfq_vendor_mbo_set is not None:
            rfq_vendor_mbo_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed rfq_vendor_mbo_set")
        if rfq_line_mbo_set is not None:
            rfq_line_mbo_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed rfq_line_mbo_set")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_user_value_in()")


def get_item_desc(data):
    # Populate TMG_INVVNDRMFG for outbound RFQLINE records.
    # If RFQLINE Type is "ITEM", query INVVENDOR for manufacturer info.
    # Otherwise use RFQLINE manufacturer directly.
    #
    # Args:
    #   data: StructureData (irData) - the outbound record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering get_item_desc()")

    data.breakData()
    rfq_template = data.getCurrentData("TMG_RFQTEMPLATE")
    rfq_lines = data.getChildrenData("RFQLINE")
    line_count = rfq_lines.size()
    inv_vendor_set = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_RFQTEMPLATE = " + str(rfq_template))
        logger.debug(class_name + ": RFQLINE children count = " + str(line_count))

    try:
        # Allow updates to RFQLINE.TMG_INVVNDRMFG if TMG_RFQTEMPLATE is not Proposal
        if rfq_template is not None and rfq_template != "" and rfq_template != "Proposal":

            rfq_site_id = data.getCurrentData("SITEID")
            rfq_org_id = data.getCurrentData("ORGID")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": SITEID = " + str(rfq_site_id) + ", ORGID = " + str(rfq_org_id))

            for i in range(line_count):
                item_longdesc = ""
                rfqline_longdesc = ""
                data.setAsCurrent(rfq_lines, i)

                rfqline_manufacturer = data.getCurrentData("MANUFACTURER")
                rfqline_manufacturer_num = data.getCurrentData("TMG_MANUFACTURERNUM")
                rqline_item_num = data.getCurrentData("ITEMNUM")
                rfqline_line_type = data.getCurrentData("LINETYPE")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": RFQLINE[" + str(i) + "] LINETYPE=" + str(rfqline_line_type)
                                 + " ITEMNUM=" + str(rqline_item_num)
                                 + " MANUFACTURER=" + str(rfqline_manufacturer))

                if rfqline_line_type == "ITEM":
                    # Query INVVENDOR for manufacturer info
                    if (rqline_item_num is not None and rqline_item_num != "") \
                            and (rfq_site_id is not None and rfq_site_id != ""):

                        sqlf = SqlFormat(userInfo,
                            "invvendorid in (select invvendorid from (select itemnum, manufacturer, "
                            + "tmg_mfgpartnum, siteid, invvendorid "
                            + "from maximo.invvendor "
                            + "where tmg_superseded = 0 "
                            + "and itemnum = :1 "
                            + "and orgid = :2 "
                            + "and (siteid is null or (siteid is not null and siteid = :3)) "
                            + "and manufacturer is not null))")
                        sqlf.setObject(1, "INVVENDOR", "ITEMNUM", rqline_item_num)
                        sqlf.setObject(2, "INVVENDOR", "ORGID", rfq_org_id)
                        sqlf.setObject(3, "INVVENDOR", "SITEID", rfq_site_id)

                        inv_vendor_set = MXServer.getMXServer().getMboSet("INVVENDOR", userInfo)
                        inv_vendor_set.setWhere(sqlf.format())

                        if inv_vendor_set is not None:
                            inv_vendor = inv_vendor_set.moveFirst()
                        else:
                            inv_vendor = None

                        if inv_vendor is not None:
                            while inv_vendor is not None:
                                mfg = inv_vendor.getString("MANUFACTURER")
                                mfg_part = inv_vendor.getString("TMG_MFGPARTNUM")

                                if mfg is not None and mfg != "":
                                    item_longdesc = item_longdesc + mfg

                                if mfg_part is not None and mfg_part != "":
                                    if mfg is not None and mfg != "":
                                        item_longdesc = item_longdesc + " - [" + mfg_part + "]"
                                    else:
                                        item_longdesc = item_longdesc + "[" + mfg_part + "]"

                                # Add trailing separator if MANUFACTURER or TMG_MFGPARTNUM populated
                                if (mfg is not None and mfg != "") or (mfg_part is not None and mfg_part != ""):
                                    item_longdesc = item_longdesc + "; "

                                inv_vendor = inv_vendor_set.moveNext()

                            if item_longdesc is not None:
                                data.setCurrentData("TMG_INVVNDRMFG", item_longdesc)
                                if logger.isDebugEnabled():
                                    logger.debug(class_name + ": Set TMG_INVVNDRMFG (ITEM) = " + str(item_longdesc))
                else:
                    # Non-ITEM type: use RFQLINE manufacturer directly
                    if rfqline_manufacturer is not None and rfqline_manufacturer != "":
                        rfqline_longdesc = rfqline_longdesc + rfqline_manufacturer
                        data.setCurrentData("TMG_INVVNDRMFG", rfqline_longdesc)

                    if rfqline_manufacturer_num is not None and rfqline_manufacturer_num != "":
                        if rfqline_manufacturer is not None and rfqline_manufacturer != "":
                            rfqline_longdesc = rfqline_longdesc + " - [" + rfqline_manufacturer_num + "]; "
                            data.setCurrentData("TMG_INVVNDRMFG", rfqline_longdesc)
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Set TMG_INVVNDRMFG (non-ITEM) = " + str(rfqline_longdesc))
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_RFQTEMPLATE is Proposal or empty, skipping TMG_INVVNDRMFG")

    finally:
        if inv_vendor_set is not None:
            inv_vendor_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed inv_vendor_set")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving get_item_desc()")


def set_user_value_out(data):
    # Process outbound RFQ data: populate TMG_INVVNDRMFG fields.
    #
    # Args:
    #   data: StructureData (irData) - the outbound record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_user_value_out()")

    data.breakData()
    get_item_desc(data)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_user_value_out()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This script handles BOTH inbound (setUserValueIn) and outbound (setUserValueOut).
# The Maximo integration framework determines which direction based on the
# enterprise channel configuration.
#
# For INBOUND processing: implicit variable is irData (also erData available)
# For OUTBOUND processing: implicit variable is irData
#
# Implicit variables available:
#   irData    - StructureData for the record
#   erData    - StructureData for inbound (if applicable)
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Main script execution starting")

# Determine direction based on available implicit variables
# For UserExit scripts, both setUserValueIn and setUserValueOut use irData
# The framework calls the appropriate method based on configuration
try:
    # Outbound processing
    set_user_value_out(irData)
except:
    pass

try:
    # Inbound processing
    set_user_value_in(irData)
except:
    pass

if logger.isDebugEnabled():
    logger.debug(class_name + ": Main script execution completed")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SENDRFQ_RFQ_USEREXIT",
    "description": "RFQ user exit for inbound and outbound integration - vendor validation and TMG_INVVNDRMFG population",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
