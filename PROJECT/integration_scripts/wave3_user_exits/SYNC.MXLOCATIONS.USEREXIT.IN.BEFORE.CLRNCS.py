# ==============================================================================
# SCRIPT:          TMG_IMPCLRNCS_LOCATIONS_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          LOCATIONS (Enterprise Channel UserExit)
# DESCRIPTION:     Using WoNum from message, fetch WORKORDER table with legacy
#                  wonum, retrieve Maximo WO number. Verify LOCSTATUS RTS has
#                  corresponding OOS record. Skip transaction if no OOS found.
#
# CONVERTED FROM:  tmg.iface.app.locations.TMG_ImpClrncs_LocationsUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130521   X2GPARAS   MX 7.5 Upgrade: Integration naming standard rename.
#                        Added the IR breakdata method and removed if debug
#                        statements
# 20190516   X2AKATUK   ALM5621: MX7.6.1 Upgrade: Removed unnecessary else block.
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
class_name = "TMG_IMPCLRNCS_LOCATIONS_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn equivalent).
# Implicit variables available in Enterprise Channel User Exit scripts:
#   irData    - StructureData for the inbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": ---------------------------------------------------------")
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

try:
    irData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": irData.breakData() completed")

    s_site_id = irData.getCurrentDataAsString("SITEID")
    tmg_location = irData.getCurrentDataAsString("LOCATION")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": SITEID = '" + str(s_site_id) + "'")
        logger.debug(class_name + ": LOCATION = '" + str(tmg_location) + "'")

    # Get the TMG_WONUM from the LOCSTATUS child object
    tmg_wonum = None
    tmg_is_legacy_wonum = None
    ir_list = irData.getChildrenData("LOCSTATUS")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": LOCSTATUS children count = " + str(ir_list.size()))

    try:
        if ir_list.size() > 0:
            irData.setAsCurrent(ir_list, 0)
            tmg_wonum = irData.getCurrentDataAsString("TMG_WONUM")
            tmg_is_legacy_wonum = irData.getCurrentDataAsString("ISLEGACYWONUM")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_WONUM = '" + str(tmg_wonum) + "'")
                logger.debug(class_name + ": ISLEGACYWONUM = '" + str(tmg_is_legacy_wonum) + "'")
    except Exception, child_ex:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Exception reading LOCSTATUS children: " + str(child_ex) + " - returning irData as-is")
        # Original Java returns irData on exception reading children
        # Script execution ends here in this case

    # Debug the 2 fields we care about
    if tmg_location is None:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": LOCATION is null")

    if tmg_wonum is not None:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": TMG_WONUM is not null")

    # If there is already a location specified then just return the structure data as is
    if tmg_location is None and tmg_wonum is not None:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": LOCATION is null and TMG_WONUM is not null - hunting down workorder")

        # Hunt down the workorder to get the location
        if tmg_is_legacy_wonum == "1":
            if logger.isDebugEnabled():
                logger.debug(class_name + ": ISLEGACYWONUM is '1' - querying by TMG_LEGACYWONUM")

            # Get the legacy location from the "legacy" wonum
            mbo_st_legacy = MXServer.getMXServer().getMboSet("WORKORDER", userInfo)
            mbo_st_legacy.setQbeExactMatch(True)
            mbo_st_legacy.setQbe("TMG_LEGACYWONUM", tmg_wonum)
            mbo_st_legacy.reset()

            if mbo_st_legacy.isEmpty():
                logger.error(class_name + ": TMG_LEGACYWONUM " + str(tmg_wonum) + " rec not found *************")
            else:
                mbo_st_legacy.moveFirst()
                tmg_wonum = mbo_st_legacy.getString("WONUM")
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Matching Maximo WONUM = '" + str(tmg_wonum) + "'")

            mbo_st_legacy.close()

        # Get the work order that contains the location that we want
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Querying WORKORDER by WONUM = '" + str(tmg_wonum) + "'")

        mbo_st_rmt = MXServer.getMXServer().getMboSet("WORKORDER", userInfo)
        mbo_st_rmt.setQbeExactMatch(True)
        mbo_st_rmt.setQbe("WONUM", tmg_wonum)
        mbo_st_rmt.reset()

        if mbo_st_rmt.isEmpty():
            logger.error(class_name + ": WONUM " + str(tmg_wonum) + " rec not found *************")
        else:
            mbo_st_rmt.moveFirst()
            s_location = mbo_st_rmt.getString("LOCATION")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": LOCATION = '" + str(s_location) + "'")
                logger.debug(class_name + ": SITEID = '" + str(s_site_id) + "'")

            # If LOCSTATUS being sent is RTS, check for corresponding OOS
            s_status = irData.getCurrentDataAsString("STATUS")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": STATUS = '" + str(s_status) + "'")

            if s_status is not None and s_status.equalsIgnoreCase("RTS"):
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Status is RTS, checking for corresponding OOS record")

                s_memo = irData.getCurrentDataAsString("MEMO")
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": MEMO = '" + str(s_memo) + "'")

                sqlf = SqlFormat(userInfo, "STATUS='OOS' AND LOCATION=:1 AND TMG_WONUM =:2 AND MEMO=:3 AND SITEID=:4")
                sqlf.setObject(1, "LOCSTATUS", "LOCATION", s_location)
                sqlf.setObject(2, "LOCSTATUS", "TMG_WONUM", tmg_wonum)
                sqlf.setObject(3, "LOCSTATUS", "MEMO", s_memo)
                sqlf.setObject(4, "LOCSTATUS", "SITEID", s_site_id)

                mbo_st_loc_status = MXServer.getMXServer().getMboSet("LOCSTATUS", userInfo)
                mbo_st_loc_status.setWhere(sqlf.format())

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": LOCSTATUS OOS where clause = '" + str(mbo_st_loc_status.getWhere()) + "'")

                mbo_st_loc_status.reset()

                if mbo_st_loc_status is None or mbo_st_loc_status.isEmpty() or mbo_st_loc_status.count() == 0:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": OOS Status NOT found, transaction will SKIP")
                    mbo_st_loc_status.close()
                    raise MXApplicationException("iface", "SKIP_TRANSACTION")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": OOS Status found, transaction will process")
                mbo_st_loc_status.close()

            # If we have a legacy work order then set TMG_WONUM on child record
            if tmg_is_legacy_wonum == "1":
                irData.setCurrentData("TMG_WONUM", tmg_wonum)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Set TMG_WONUM = '" + str(tmg_wonum) + "' on child LOCSTATUS")

            # Set parent as current so we can set the location
            irData.setParentAsCurrent()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": WONUM " + str(tmg_wonum) + " rec found")
                logger.debug(class_name + ": Set LOCATION to '" + str(mbo_st_rmt.getString("LOCATION")) + "'")

            # Set the location from the work order location
            irData.setCurrentData("LOCATION", mbo_st_rmt.getString("LOCATION"))

        mbo_st_rmt.close()

except MXApplicationException:
    raise
except Exception, e:
    logger.error(class_name + ": Error in setUserValueIn: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting setUserValueIn (main execution)")
    logger.debug(class_name + ": ---------------------------------------------------------")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_IMPCLRNCS_LOCATIONS_USEREXIT",
    "description": "Resolve legacy WONUM to Maximo WONUM, set LOCATION, verify RTS has corresponding OOS",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
