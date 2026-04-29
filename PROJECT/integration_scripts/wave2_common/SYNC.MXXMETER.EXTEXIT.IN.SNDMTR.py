# ==============================================================================
# SCRIPT:          TMG_SNDMETER_XMETER_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          XMETER (Enterprise Service InProcess)
# DESCRIPTION:     SndMeterData XMETER inbound processing:
#                  1) If meter is Continuous, compares Last reading with new
#                     reading and dates, sets DoRollover field to 1.
#                  2) Errors out transaction if rollover = 0 or null on meter.
#                  3) Resets meter using TMG_METERRESETDATE.
#                  4) Skips if NEWREADINGDATE < LASTREADINGDATE.
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_SndMeterData_XMETERInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130613   X2GPARAS   Created
# 20130615   X2GPARAS   If NEWREADINGDATE < LASTREADINGDATE, skip transaction
# 20130617   JJPEABOD   Updated comments and formatting
# 20130617   JJPEABOD   Updated verbiage of log message for skipped transactions
# 20130617   JJPEABOD   Added change history comments for previous revisions
# 20130621   X2GPARAS   Added the code for null pointer for METERNAME
# 20140206   X2GPARAS   MX 7.5 Upgrade: Changed package name, Added Breakstruc
# 20140609   X2PTYAGI   MX 7.5 Upgrade: ALM 2380 - Added code to set CHANGEBY
#                        and CHANGEDATE
# 20140624   X2AKATUK   ALM 2380: Changed set CHANGEBY to get the userid
# 20170712   X2GPARAS   Moved code from user exit to Processing class
# 20170712   X2GPARAS   PPM33687: Reset Maximo Meter on OIS Reset
# 20170804   X2CJCOUR   PPM34162: MIF: Convert SPORTtoMXMeterData to BizTalk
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
from psdi.util import MXException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDMETER_XMETER_INPROCESS"

CONTINUOUS = "CONTINUOUS"
ASSETMETER = "ASSETMETER"
LOCATIONMETER = "LOCATIONMETER"

# --- Module-level State ---
# These are set during check_business_rules and read during check_additional_rules.
# In the Java class these were instance fields on the StatefulMicSetIn subclass.
reset_meter = False
meter_type = None


def check_business_rules(mbo_set, table_name):
    # Inbound processing rules for XMETER on the SndMeterData channel.
    #
    # 1. Skip the transaction if NEWREADINGDATE < LASTREADINGDATE.
    # 2. For CONTINUOUS meters, compare TMG_METERRESETDATE from the inbound
    #    transaction against the current value in Maximo and set reset_meter
    #    True/False accordingly.
    # 3. Handle rollover: if last reading > new reading and rollover > 0,
    #    set DOROLLOVER = 1; otherwise error out.
    # 4. Set CHANGEBY and CHANGEDATE on the inbound structure.
    #
    # Args:
    #   mbo_set: MboSetRemote - the target MboSet for the inbound transaction
    #   table_name: String - the object structure table name
    #
    # Returns:
    #   None (raises MXApplicationException to skip)

    global reset_meter, meter_type

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules()")
        logger.debug(class_name + ": table_name = " + str(table_name))

    # Reset module-level state for each transaction
    reset_meter = False
    meter_type = None

    meter_set = None
    loc_asset_meter_reset_date = None
    sport_meter_reset_date_str = None
    sport_meter_reset_date = None
    sys_date_time = MXServer.getMXServer().getDate()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": System date/time retrieved = " + str(sys_date_time))

    try:
        location_asset_mbo = mbo_set.getMbo(0)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": First MBO from mboSet = " + str(location_asset_mbo))

        if location_asset_mbo is not None:
            # Query METER table for the METERNAME to determine METERTYPE
            meter_name_value = struc.getCurrentDataAsString("METERNAME")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": METERNAME from transaction = " + str(meter_name_value))

            meter_set = MXServer.getMXServer().getMboSet("METER", userInfo)

            if meter_set is not None:
                meter_set.setWhere("METERNAME = '" + str(meter_name_value) + "'")
                meter_set.reset()

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": METER set retrieved, isEmpty = " + str(meter_set.isEmpty()))

                if not meter_set.isEmpty():
                    meter_type = meter_set.getMbo(0).getString("METERTYPE")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": METERTYPE = " + str(meter_type))

            # --- Skip if NEWREADINGDATE < LASTREADINGDATE ---
            last_reading_date = location_asset_mbo.getDate("LASTREADINGDATE")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": LASTREADINGDATE from MBO = " + str(last_reading_date))

            if last_reading_date is not None and str(last_reading_date) != "":
                new_reading_date_val = struc.getCurrentDataAsDate("NEWREADINGDATE")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": NEWREADINGDATE from transaction = " + str(new_reading_date_val))

                if last_reading_date.after(new_reading_date_val):
                    logger.info(class_name + ": Skip this transaction. NEWREADINGDATE is less than LASTREADINGDATE")
                    raise MXApplicationException("iface", "SKIP_TRANSACTION")

            # --- CONTINUOUS meter reset/rollover logic ---
            if meter_type is not None and meter_type == CONTINUOUS:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Meter is CONTINUOUS, entering reset/rollover logic")

                # Get TMG_METERRESETDATE from MBO (current Maximo value)
                loc_asset_meter_reset_date = location_asset_mbo.getDate("TMG_METERRESETDATE")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": MBO TMG_METERRESETDATE = " + str(loc_asset_meter_reset_date))

                # Get TMG_METERRESETDATE from inbound transaction
                sport_meter_reset_date_str = struc.getCurrentDataAsString("TMG_METERRESETDATE")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Transaction TMG_METERRESETDATE (string) = " + str(sport_meter_reset_date_str))

                if sport_meter_reset_date_str is not None and str(sport_meter_reset_date_str) != "":
                    sport_meter_reset_date = struc.getCurrentDataAsDate("TMG_METERRESETDATE")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Transaction TMG_METERRESETDATE (date) = " + str(sport_meter_reset_date))

                # --- Case 1: Inbound TMG_METERRESETDATE is null/empty ---
                if sport_meter_reset_date is None or str(sport_meter_reset_date) == "":
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Transaction TMG_METERRESETDATE is null or empty")

                    if loc_asset_meter_reset_date is not None and str(loc_asset_meter_reset_date) != "":
                        # Inbound is null but Maximo has a value - error
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": MBO has TMG_METERRESETDATE but transaction does not - throwing MeterResetDateIsNull")
                        raise MXApplicationException("iface", "MeterResetDateIsNull")

                    reset_meter = False

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": reset_meter set to False (no reset dates)")

                # --- Case 2: Inbound TMG_METERRESETDATE is populated ---
                if sport_meter_reset_date is not None and str(sport_meter_reset_date) != "":
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Transaction TMG_METERRESETDATE is populated, comparing with MBO value")

                    if loc_asset_meter_reset_date is not None and str(loc_asset_meter_reset_date) != "":
                        if sport_meter_reset_date.after(loc_asset_meter_reset_date):
                            # Transaction date > Maximo date: reset the meter
                            reset_meter = True

                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Transaction TMG_METERRESETDATE > MBO TMG_METERRESETDATE, reset_meter = True")

                        elif sport_meter_reset_date.before(loc_asset_meter_reset_date):
                            # Transaction date < Maximo date: error
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Transaction TMG_METERRESETDATE < MBO TMG_METERRESETDATE - throwing MeterResetDateLessThanCurrent")
                            raise MXApplicationException("iface", "MeterResetDateLessThanCurrent")

                        elif sport_meter_reset_date.equals(loc_asset_meter_reset_date):
                            # Dates are equal: no reset
                            reset_meter = False

                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Transaction TMG_METERRESETDATE == MBO TMG_METERRESETDATE, reset_meter = False")

                    if loc_asset_meter_reset_date is None or str(loc_asset_meter_reset_date) == "":
                        # Maximo has no reset date: no reset
                        reset_meter = False

                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": MBO TMG_METERRESETDATE is null/empty, reset_meter = False")

                    # If reset_meter is true, copy reading data to non-persistent fields
                    if reset_meter:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": reset_meter is True, setting non-persistent fields for meter reset")

                        struc.setCurrentData("LASTREADINGDATENEW", struc.getCurrentDataAsDate("NEWREADINGDATE"))
                        struc.setCurrentData("LASTREADINGNEW", struc.getCurrentDataAsString("NEWREADING"))
                        struc.setCurrentData("LASTREADINGINSPCTRNEW", struc.getCurrentDataAsString("INSPECTOR"))

                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": LASTREADINGDATENEW, LASTREADINGNEW, LASTREADINGINSPCTRNEW set from transaction")

                # --- Rollover functionality (only when not resetting) ---
                if not reset_meter:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": reset_meter is False, entering rollover logic")

                    last_reading = location_asset_mbo.getDouble("LASTREADING")
                    roll_over = location_asset_mbo.getDouble("ROLLOVER")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": LASTREADING = " + str(last_reading))
                        logger.debug(class_name + ": ROLLOVER = " + str(roll_over))

                    last_reading_float = float(last_reading)
                    new_reading_float = float(struc.getCurrentData("NEWREADING"))
                    new_reading_date = struc.getCurrentDataAsDate("NEWREADINGDATE")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": last_reading_float = " + str(last_reading_float))
                        logger.debug(class_name + ": new_reading_float = " + str(new_reading_float))
                        logger.debug(class_name + ": NEWREADINGDATE = " + str(new_reading_date))

                    # If last reading > new reading AND last reading date < new reading date
                    # then check rollover
                    if (last_reading_float > new_reading_float
                            and last_reading_date is not None
                            and str(last_reading_date) != ""
                            and last_reading_date.before(new_reading_date)):

                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Rollover condition met: lastReading > newReading and lastReadingDate < newReadingDate")

                        if roll_over > 0:
                            struc.setCurrentData("DOROLLOVER", 1)

                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": DOROLLOVER set to 1, rollover = " + str(roll_over))
                        else:
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": ROLLOVER is 0 or null - throwing RolloverPoint exception")
                            raise MXApplicationException("iface", "RolloverPoint")
                    else:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Rollover condition not met, no action taken")

            # --- Set CHANGEBY and CHANGEDATE ---
            login_id = userInfo.getLoginID()
            struc.setCurrentData("CHANGEBY", login_id)
            struc.setCurrentData("CHANGEDATE", sys_date_time)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": CHANGEBY set to " + str(login_id))
                logger.debug(class_name + ": CHANGEDATE set to " + str(sys_date_time))

    finally:
        if meter_set is not None:
            meter_set.close()

            if logger.isDebugEnabled():
                logger.debug(class_name + ": METER set closed in finally block")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_business_rules()")


def check_additional_rules():
    # Calls resetMeter() on ASSETMETER or LOCATIONMETER when reset_meter is True.
    # This runs after the primary MBO has been saved by the framework.
    #
    # Uses implicit variable: primaryMbo (MboRemote)

    global reset_meter

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_additional_rules()")
        logger.debug(class_name + ": reset_meter = " + str(reset_meter))

    if reset_meter:
        mbo_name = primaryMbo.getName()

        if logger.isDebugEnabled():
            logger.debug(class_name + ": primaryMbo name = " + str(mbo_name))

        if mbo_name == ASSETMETER:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Calling resetMeter() on ASSETMETER")

            primaryMbo.resetMeter()

            if logger.isDebugEnabled():
                logger.debug(class_name + ": ASSETMETER resetMeter() completed")

        if mbo_name == LOCATIONMETER:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Calling resetMeter() on LOCATIONMETER")

            primaryMbo.resetMeter()

            if logger.isDebugEnabled():
                logger.debug(class_name + ": LOCATIONMETER resetMeter() completed")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_additional_rules()")


# ==============================================================================
# ENTRY POINT
# ==============================================================================
# This script is invoked by the Maximo integration framework as an InProcess
# handler for the SndMeterData enterprise service on the XMETER object structure.
#
# Implicit variables provided by the framework:
#   struc       - StructureData (access to inbound XML field values)
#   primaryMbo  - MboRemote (the primary MBO being processed)
#   userInfo    - UserInfo (current integration user context)
#
# Execution flow:
#   1. check_business_rules() is called with the target MboSet and table name
#   2. check_additional_rules() is called after MBO processing
# ==============================================================================
