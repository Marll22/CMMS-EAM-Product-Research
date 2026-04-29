# ==============================================================================
# SCRIPT:          CRONTASK_SC_QUEUEMONITORCONFIGCRON
# LP:              N/A (CronTask - configured in Maximo Cron Task Setup)
# OBJECT:          CRONTASK
# DESCRIPTION:     Config-only cron task for queue monitor setup. The cronAction
#                  method intentionally does nothing. This cron task exists solely
#                  to define parameters that are used by the queue monitor
#                  configuration framework.
#
# CONVERTED FROM:  tmg.iface.util.TMG_QueueMonitorConfigCron
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20230208   X2GPARAS   B-31422:  Address false Queue Monitor alarms due to
#                        message volume.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from psdi.iface.mic import MicUtil
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.integration")
class_name = "CRONTASK_SC_QUEUEMONITORCONFIGCRON"


def get_parameters():
    """Reference documentation for cron task parameters.
    In MAS 9 automation script context, parameters are configured in
    Cron Task Setup, not programmatically.

    Parameters:
        ADMIN_NOTE - Administrative note for queue monitor configuration.
                     This parameter is used by the queue monitor framework
                     for configuration purposes only.
    """
    pass


def cronAction():
    """Main cron task action - intentionally empty.

    This cron task does not perform any action. It exists solely to define
    cron task parameters that are referenced by the queue monitor
    configuration framework.
    """
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cronAction() - no action to perform")
        logger.debug(class_name + ": Leaving cronAction()")


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
cronAction()
