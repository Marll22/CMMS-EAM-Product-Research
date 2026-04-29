# ==============================================================================
# SCRIPT:          EVENTFILTER_LOCATIONS_SNDLOC
# LP:              N/A (EventFilter - Publish Channel binding)
# OBJECT:          LOCATIONS (Publish Channel EventFilter)
# DESCRIPTION:     SndLoc Locations EventFilter:
#                  Allows inbound location transactions to trigger outbound
#                  location transactions. Checks TMG_TRIGGERSYSID against
#                  TMG_LSNDRCRTRGRSYSID integration control for the TMG_BT_SndLoc
#                  external system. Only processes LOCATIONS mbo name.
#
# CONVERTED FROM:  tmg.iface.app.locations.TMG_SndLoc_LocationsEventFilter
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20140312   X2SCHOUD   MX 7.5 Upgrade: Created
# 20140324   X2SCHOUD   Replaced the 'mbo' variable with 'locMbo' in
#                        stopRecurrence() method
# 20140610   X2SCHOUD   Use integration context to evaluate the recurrence.
#                        Also change the logic for recurrence evaluation
# 20140610   X2SCHOUD   ALM2071: Use integration context to evaluate the
#                        recurrence. Also change the logic for recurrence
#                        evaluation
# 20140613   X2SCHOUD   ALM2071: Restructured the code as per Jeff's
#                        recommendations
# 20190605   X2GPARAS   MX 7.6 - ALM 5661: SendLocation (MIF) - Updated the
#                        renamed interface control name
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from psdi.iface.mic import IntegrationContext
from psdi.iface.mic import MicUtil
from psdi.iface.proc import ControlsCache
from psdi.util import MXException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "EVENTFILTER_LOCATIONS_SNDLOC"
EXT_SYS = "TMG_BT_SndLoc"


def stop_recurrence(int_mbo):
    # Determines whether to stop (block) publish channel recurrence.
    # Returns True to block, False to allow the outbound transaction.
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering stop_recurrence()")

    # Default: allow recurrence (do not stop)
    stop_recur = False

    try:
        context = IntegrationContext.getCurrentContext()

        # Only execute logic if the event originated from an Enterprise Service
        if not stop_recur and context is not None and context.getStringProperty("sourcetype") is not None:
            # Default to blocking recurrence until we confirm trigger system
            stop_recur = True

            mbo_name = int_mbo.getName()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": MBO name = '" + str(mbo_name) + "'")

            # Only process LOCATIONS mbo
            if mbo_name == "LOCATIONS":
                trigger_system = int_mbo.getString("TMG_TRIGGERSYSID")

                # Allow recurrence if TMG_TRIGGERSYSID is in the TMG_LSNDRCRTRGRSYSID control list
                if trigger_system is not None and len(trigger_system) > 0:
                    trig_sys_id_list = ControlsCache.getInstance().getListControl(EXT_SYS, "TMG_LSNDRCRTRGRSYSID")

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ".stop_recurrence(): Source of the transaction is '" + str(trigger_system) + "'.")

                    if trig_sys_id_list.contains(trigger_system):
                        stop_recur = False

        if logger.isDebugEnabled():
            logger.debug(class_name + ".stop_recurrence(): MBO: " + str(int_mbo.getName()) + " | Key data: " + str(int_mbo.getRecordIdentifer()) + " | stop_recur: " + str(stop_recur))

    except MXException, e:
        logger.error(class_name + ": MXException in stop_recurrence(): " + str(e.getMessage()))
        raise

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving stop_recurrence()")

    return stop_recur


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# EventFilter script for Publish Channel. The implicit variable 'mbo' is the
# MBO being evaluated for publishing. Returns stop_recur via the
# stop_recurrence() function.
#
# Implicit variables:
#   mbo       - The MBO being evaluated for the publish channel
#   pubInfo   - PublishInfo for the publish channel context
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (EventFilter)")

stop_recur = stop_recurrence(mbo)

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting main execution - stop_recur = " + str(stop_recur))


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# EventFilter scripts are bound to Publish Channels via the EventFilter
# class configuration in Maximo.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script
# 2. Script Name: EVENTFILTER_LOCATIONS_SNDLOC
# 3. Script Language: Python
# 4. Paste this script
# 5. Configure as EventFilter on the SndLoc Publish Channel
#
# NOTE: This script replaces the Java class
# tmg.iface.app.locations.TMG_SndLoc_LocationsEventFilter
# which extended TMG_CommonEventFilter.
# ==============================================================================
scriptConfig = {
    "autoscript": "EVENTFILTER_LOCATIONS_SNDLOC",
    "description": "SndLoc Locations EventFilter - allows inbound location to trigger outbound location",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
