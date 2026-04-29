# ==============================================================================
# SCRIPT:          EVENTFILTER_WORKORDER_NTFYWO
# LP:              N/A (EventFilter - Publish Channel binding)
# OBJECT:          WORKORDER (Publish Channel EventFilter)
# DESCRIPTION:     NtfyWO Workorder EventFilter:
#                  Allows inbound workorder transactions to trigger outbound
#                  NtfyWO workorder transactions. Checks BOTH TMG_TRIGGERSYSID
#                  against TMG_LSNDRCRTRGRSYSID AND SENDERSYSID against
#                  TMG_LSNDRCRSNDRSYSID integration controls for the
#                  TMG_BT_NtfyWO external system.
#
# CONVERTED FROM:  tmg.iface.app.workorder.TMG_NtfyWO_WorkorderEventFilter
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130829   X2GPARAS   MX 7.5 Upgrade: Created
# 20140221   X2GPARAS   ALM1930 - Update the outbound WO interface to use
#                        TMG_TRIGGERSYSID
# 20140613   X2GPARAS   ALM2661: Update NotifyWorkOrder event filter logic
# 20190508   X2CJCOUR   ALM5645: Update to reference renamed integration controls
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
class_name = "EVENTFILTER_WORKORDER_NTFYWO"
EXT_SYS = "TMG_BT_NtfyWO"


def stop_recurrence(int_mbo):
    # Determines whether to stop (block) publish channel recurrence.
    # Checks both TMG_TRIGGERSYSID and SENDERSYSID against their respective
    # integration control lists. Either match allows recurrence.
    # Returns True to block, False to allow the outbound transaction.
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering stop_recurrence()")

    # Default: allow recurrence (do not stop)
    stop_recur = False

    try:
        context = IntegrationContext.getCurrentContext()

        # Only execute logic if the event originated from an Enterprise Service
        if not stop_recur and context is not None and context.getStringProperty("sourcetype") is not None:
            # Default to blocking recurrence until we confirm trigger/sender system
            stop_recur = True

            trigger_system = int_mbo.getString("TMG_TRIGGERSYSID")
            sender_system = int_mbo.getString("SENDERSYSID")

            # Check 1: Allow recurrence if TMG_TRIGGERSYSID is in TMG_LSNDRCRTRGRSYSID control list
            if trigger_system is not None and len(trigger_system) > 0:
                trig_sys_id_list = ControlsCache.getInstance().getListControl(EXT_SYS, "TMG_LSNDRCRTRGRSYSID")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ".stop_recurrence(): Source of the transaction is '" + str(trigger_system) + "'.")

                if trig_sys_id_list.contains(trigger_system):
                    stop_recur = False

            # Check 2: Allow recurrence if SENDERSYSID is in TMG_LSNDRCRSNDRSYSID control list
            if sender_system is not None and len(sender_system) > 0:
                send_sys_id_list = ControlsCache.getInstance().getListControl(EXT_SYS, "TMG_LSNDRCRSNDRSYSID")

                if logger.isDebugEnabled():
                    logger.debug(class_name + ".stop_recurrence(): Source of the transaction is '" + str(sender_system) + "'.")

                if send_sys_id_list.contains(sender_system):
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
# 2. Script Name: EVENTFILTER_WORKORDER_NTFYWO
# 3. Script Language: Python
# 4. Paste this script
# 5. Configure as EventFilter on the NtfyWO Publish Channel
#
# NOTE: This script replaces the Java class
# tmg.iface.app.workorder.TMG_NtfyWO_WorkorderEventFilter
# which extended TMG_CommonEventFilter.
# ==============================================================================
scriptConfig = {
    "autoscript": "EVENTFILTER_WORKORDER_NTFYWO",
    "description": "NtfyWO Workorder EventFilter - allows inbound WO to trigger outbound NtfyWO",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
