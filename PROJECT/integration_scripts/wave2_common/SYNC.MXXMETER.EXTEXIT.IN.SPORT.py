# ==============================================================================
# SCRIPT:          TMG_SPORT_XMETER_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          XMETER (Enterprise Service InProcess)
# DESCRIPTION:     SPORTtoMXMtr XMETER inbound processing:
#                  1) If meter is Continuous, compares Last reading with new
#                     reading and dates, sets DoRollover field to 1.
#                  2) Errors out transaction if rollover = 0 or null on meter.
#                  3) Resets meter using TMG_METERRESETDATE.
#                  4) Skips if NEWREADINGDATE < LASTREADINGDATE.
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_SPORTtoMXMtr_XMETERInProcess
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
class_name = "TMG_SPORT_XMETER_INPROCESS"

# --- Meter Type Constants ---
CONTINUOUS = "CONTINUOUS"
ASSETMETER = "ASSETMETER"
LOCATIONMETER = "LOCATIONMETER"

# --- Module-Level State ---
reset_meter = False
meter_type = None


def check_business_rules(mbo_set, table_name):
    # Validates inbound XMETER data before processing.
    # Checks meter type, compares reading dates, evaluates meter reset logic,
    # and applies rollover for CONTINUOUS meters. Sets CHANGEBY/CHANGEDATE.
    #
    # Args:
    #   mbo_set: MboSetRemote - the inbound MBO set for the meter record
    #   table_name: String - the target table name
    #
    # Returns:
    #   int - result code from parent checkBusinessRules processing

    global reset_meter
    global meter_type

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules()")
        logger.debug(class_name + ": table_name = " + str(table_name))

    meter_set = None
    loc_asset_meter_reset_date = None
    sport_meter_reset_date_str = None
    sport_meter_reset_date = None
    sys_date_time = MXServer.getMXServer().getDate()
    location_asset_mbo = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": System date/time retrieved = " + str(sys_date_time))

    try:
        location_asset_mbo = mbo_set.getMbo(0)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": location_asset_mbo retrieved, is None = " + str(location_asset_mbo is None))

        if location_asset_mbo is not None:
            # --- Lookup METERTYPE from METER table ---
            meter_set = MXServer.getMXServer().getMboSet("METER", userInfo)

            if meter_set is not None:
                meter_name_value = struc.getCurrentDataAsString("METERNAME")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": METERNAME from inbound data = '" + str(meter_name_value) + "'")

                meter_set.setWhere("METERNAME = '" + str(meter_name_value) + "'")
                meter_set.reset()

                if not meter_set.isEmpty():
                    meter_type = meter_set.getMbo(0).getString("METERTYPE")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": METERTYPE resolved from METER table = '" + str(meter_type) + "'")
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": No METER record found for METERNAME = '" + str(meter_name_value) + "'")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": meter_set is None after getMboSet('METER')")

            # --- Date Comparison: Skip if NEWREADINGDATE < LASTREADINGDATE ---
            last_reading_date = location_asset_mbo.getDate("LASTREADINGDATE")
            new_reading_date_inbound = struc.getCurrentDataAsDate("NEWREADINGDATE")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": LASTREADINGDATE from MBO = " + str(last_reading_date))
                logger.debug(class_name + ": NEWREADINGDATE from inbound data = " + str(new_reading_date_inbound))

            if last_reading_date is not None and str(last_reading_date) != "":
                if last_reading_date.after(new_reading_date_inbound):
                    logger.info(class_name + ": Skip this transaction. NEWREADINGDATE is less than LASTREADINGDATE")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Raising SKIP_TRANSACTION - LASTREADINGDATE (" + str(last_reading_date) + ") > NEWREADINGDATE (" + str(new_reading_date_inbound) + ")")
                    raise MXApplicationException("iface", "SKIP_TRANSACTION")
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": NEWREADINGDATE is valid (not before LASTREADINGDATE)")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": LASTREADINGDATE is null or empty - skipping date comparison")

            # --- CONTINUOUS Meter: Reset and Rollover Logic ---
            if meter_type is not None and meter_type == CONTINUOUS:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Meter is CONTINUOUS - entering reset/rollover logic")

                loc_asset_meter_reset_date = location_asset_mbo.getDate("TMG_METERRESETDATE")
                sport_meter_reset_date_str = struc.getCurrentDataAsString("TMG_METERRESETDATE")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_METERRESETDATE from MBO (loc/asset) = " + str(loc_asset_meter_reset_date))
                    logger.debug(class_name + ": TMG_METERRESETDATE from inbound (string) = '" + str(sport_meter_reset_date_str) + "'")

                if sport_meter_reset_date_str is not None and str(sport_meter_reset_date_str) != "":
                    sport_meter_reset_date = struc.getCurrentDataAsDate("TMG_METERRESETDATE")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": TMG_METERRESETDATE from inbound (date) = " + str(sport_meter_reset_date))
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Inbound TMG_METERRESETDATE is null or empty")

                # --- Evaluate Reset Meter Decision ---
                # Case 1: Inbound reset date is null but existing reset date exists
                if sport_meter_reset_date is None or str(sport_meter_reset_date) == "":
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Inbound sport_meter_reset_date is null/empty")

                    if loc_asset_meter_reset_date is not None and str(loc_asset_meter_reset_date) != "":
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": loc_asset_meter_reset_date exists but inbound is null - raising MeterResetDateIsNull")
                        raise MXApplicationException("iface", "MeterResetDateIsNull")

                    reset_meter = False
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": reset_meter set to False (inbound reset date null, existing also null)")

                # Case 2: Inbound reset date is not null - compare with existing
                if sport_meter_reset_date is not None and str(sport_meter_reset_date) != "":
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Inbound sport_meter_reset_date is not null - comparing with existing")

                    if loc_asset_meter_reset_date is not None and str(loc_asset_meter_reset_date) != "":
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Both dates present - comparing: inbound = " + str(sport_meter_reset_date) + ", existing = " + str(loc_asset_meter_reset_date))

                        if sport_meter_reset_date.after(loc_asset_meter_reset_date):
                            reset_meter = True
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Inbound reset date is AFTER existing - reset_meter = True")

                        elif sport_meter_reset_date.before(loc_asset_meter_reset_date):
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Inbound reset date is BEFORE existing - raising MeterResetDateLessThanCurrent")
                            raise MXApplicationException("iface", "MeterResetDateLessThanCurrent")

                        elif sport_meter_reset_date.equals(loc_asset_meter_reset_date):
                            reset_meter = False
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": Inbound reset date EQUALS existing - reset_meter = False")

                    if loc_asset_meter_reset_date is None or str(loc_asset_meter_reset_date) == "":
                        reset_meter = False
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Existing reset date is null/empty - reset_meter = False (no prior reset to compare)")

                    # --- If reset_meter, set last reading fields for reset ---
                    if reset_meter:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": reset_meter is True - setting LASTREADINGDATENEW, LASTREADINGNEW, LASTREADINGINSPCTRNEW")

                        new_reading_date_val = struc.getCurrentDataAsDate("NEWREADINGDATE")
                        new_reading_val = struc.getCurrentDataAsString("NEWREADING")
                        inspector_val = struc.getCurrentDataAsString("INSPECTOR")

                        struc.setCurrentData("LASTREADINGDATENEW", new_reading_date_val)
                        struc.setCurrentData("LASTREADINGNEW", new_reading_val)
                        struc.setCurrentData("LASTREADINGINSPCTRNEW", inspector_val)

                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": LASTREADINGDATENEW set to " + str(new_reading_date_val))
                            logger.debug(class_name + ": LASTREADINGNEW set to '" + str(new_reading_val) + "'")
                            logger.debug(class_name + ": LASTREADINGINSPCTRNEW set to '" + str(inspector_val) + "'")

                # --- Rollover Logic (only if NOT resetting) ---
                if not reset_meter:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": reset_meter is False - entering rollover logic")

                    last_reading = location_asset_mbo.getDouble("LASTREADING")
                    roll_over = location_asset_mbo.getDouble("ROLLOVER")
                    new_reading_str = struc.getCurrentData("NEWREADING")
                    new_reading_float = float(new_reading_str)
                    new_reading_date = struc.getCurrentDataAsDate("NEWREADINGDATE")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": LASTREADING from MBO = " + str(last_reading))
                        logger.debug(class_name + ": ROLLOVER from MBO = " + str(roll_over))
                        logger.debug(class_name + ": NEWREADING from inbound = " + str(new_reading_float))
                        logger.debug(class_name + ": NEWREADINGDATE from inbound = " + str(new_reading_date))

                    if last_reading > new_reading_float:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": LASTREADING (" + str(last_reading) + ") > NEWREADING (" + str(new_reading_float) + ") - potential rollover")

                        if last_reading_date is not None and str(last_reading_date) != "":
                            if last_reading_date.before(new_reading_date):
                                if logger.isDebugEnabled():
                                    logger.debug(class_name + ": LASTREADINGDATE < NEWREADINGDATE - rollover condition confirmed")

                                if roll_over > 0:
                                    struc.setCurrentData("DOROLLOVER", 1)
                                    if logger.isDebugEnabled():
                                        logger.debug(class_name + ": ROLLOVER > 0 (" + str(roll_over) + ") - setting DOROLLOVER = 1")
                                else:
                                    if logger.isDebugEnabled():
                                        logger.debug(class_name + ": ROLLOVER is 0 or negative (" + str(roll_over) + ") - raising RolloverPoint error")
                                    raise MXApplicationException("iface", "RolloverPoint")
                            else:
                                if logger.isDebugEnabled():
                                    logger.debug(class_name + ": LASTREADINGDATE is NOT before NEWREADINGDATE - no rollover needed")
                        else:
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": LASTREADINGDATE is null/empty - no rollover evaluation possible")
                    else:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": LASTREADING <= NEWREADING - no rollover condition")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Meter is not CONTINUOUS (meter_type = '" + str(meter_type) + "') - skipping reset/rollover logic")

            # --- Set CHANGEBY and CHANGEDATE ---
            login_id = userInfo.getLoginID()
            struc.setCurrentData("CHANGEBY", login_id)
            struc.setCurrentData("CHANGEDATE", sys_date_time)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": CHANGEBY set to '" + str(login_id) + "'")
                logger.debug(class_name + ": CHANGEDATE set to " + str(sys_date_time))

    finally:
        if meter_set is not None:
            meter_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": meter_set closed in finally block")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_business_rules()")


def check_additional_rules():
    # Performs meter reset after business rules have been applied.
    # If reset_meter is True, calls resetMeter() on the ASSETMETER
    # or LOCATIONMETER primary MBO.
    #
    # Uses implicit variable: primaryMbo

    global reset_meter

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_additional_rules()")
        logger.debug(class_name + ": reset_meter = " + str(reset_meter))

    if reset_meter:
        mbo_name = primaryMbo.getName()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": reset_meter is True - primaryMbo name = '" + str(mbo_name) + "'")

        if mbo_name == ASSETMETER:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": primaryMbo is ASSETMETER - calling resetMeter()")
            primaryMbo.resetMeter()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": ASSETMETER resetMeter() completed")

        elif mbo_name == LOCATIONMETER:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": primaryMbo is LOCATIONMETER - calling resetMeter()")
            primaryMbo.resetMeter()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": LOCATIONMETER resetMeter() completed")

        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": primaryMbo name '" + str(mbo_name) + "' is neither ASSETMETER nor LOCATIONMETER - no reset performed")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": reset_meter is False - skipping meter reset")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_additional_rules()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a StatefulMicSetIn InProcess script (checkBusinessRules equivalent).
# Implicit variables available in Enterprise Service InProcess scripts:
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   tableName   - The target table name
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # Phase 1: Business rules validation and data transformation
    check_business_rules(mboSet, tableName)

    # Phase 2: Additional rules - meter reset after business rules pass
    check_additional_rules()

except MXApplicationException, mxe:
    # MXApplicationExceptions are expected control flow (SKIP_TRANSACTION, etc.)
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException raised - group = '" + error_group + "', key = '" + error_key + "'")
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error in InProcess execution: " + str(e))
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
# 3. Name: SPORTtoMXMtr (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (checkBusinessRules + checkAdditionalRules)
# 5. Object Structure: XMETER
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.common.TMG_SPORTtoMXMtr_XMETERInProcess
# which extended StatefulMicSetIn.
#
# The checkBusinessRules logic runs first (date validation, meter type checks,
# reset meter evaluation, rollover logic, CHANGEBY/CHANGEDATE stamping),
# followed by checkAdditionalRules (actual meter reset if flagged).
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SPORT_XMETER_INPROCESS",
    "description": "SPORTtoMXMtr XMETER inbound InProcess - meter reading validation, reset, and rollover",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
