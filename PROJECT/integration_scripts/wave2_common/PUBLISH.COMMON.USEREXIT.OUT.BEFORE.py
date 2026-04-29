# ==============================================================================
# SCRIPT:          TMG_COMMON_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          N/A (Publish Channel UserExit)
# DESCRIPTION:     Sets the TMG_EVENTTYPE depending on conditions.
#                  UserExit outbound script that evaluates status change,
#                  routing change, or action state to set the event type.
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_CommonUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20240823   X2GPARAS   Created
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
from psdi.iface.proc import ControlsCache

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_COMMON_USEREXIT"

# --- Control Name Constants ---
EVENT_TYPE_CONTROL_NAME = "TMG_VIPSETEVTTYPE"

# --- Event Type Values ---
EVENT_TYPE_STATUS_CHANGE = "STATUSCHANGE"
EVENT_TYPE_RESEND = "RESEND"
EVENT_TYPE_FIELD_CHANGE = "FIELDCHANGE"


def set_event_type(data, ext_system):
    # Sets TMG_EVENTTYPE on the outbound StructureData based on business rules.
    # Checks the TMG_VIPSETEVTTYPE external system control to decide whether
    # to evaluate event type. If enabled (value "1"), determines the event type
    # by checking STATUS change, action null state, and TMG_ROUTING change.
    #
    # Args:
    #   data: StructureData (erData) - the outbound external record data
    #   ext_system: String - the external system name from the integration context

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_event_type()")
        logger.debug(class_name + ": External system = " + str(ext_system))

    event_type_control_value = None

    # Check if the TMG_VIPSETEVTTYPE control exists for this external system
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Checking if control '" + EVENT_TYPE_CONTROL_NAME + "' exists for extSystem '" + str(ext_system) + "'")

    controls_cache = ControlsCache.getInstance()

    if controls_cache.isControlExists(ext_system, EVENT_TYPE_CONTROL_NAME):
        event_type_control_value = controls_cache.getValueControl(ext_system, EVENT_TYPE_CONTROL_NAME)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Control '" + EVENT_TYPE_CONTROL_NAME + "' found, value = '" + str(event_type_control_value) + "'")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Control '" + EVENT_TYPE_CONTROL_NAME + "' does NOT exist for extSystem '" + str(ext_system) + "' - skipping event type logic")

    # Only proceed if control value is "1"
    if event_type_control_value is not None and event_type_control_value.strip() != "" and event_type_control_value.equalsIgnoreCase("1"):
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Control value is '1' - evaluating event type conditions")

        # Read current STATUS value and check if it changed
        status_value = data.getCurrentData("STATUS")
        status_changed = data.isCurrentDataChanged("STATUS")
        if logger.isDebugEnabled():
            logger.debug(class_name + ": STATUS value = '" + str(status_value) + "', STATUS changed = " + str(status_changed))

        if status_value is not None and status_changed:
            # STATUS was changed - this is a STATUSCHANGE event
            data.setCurrentData("TMG_EVENTTYPE", EVENT_TYPE_STATUS_CHANGE)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": STATUS changed detected - setting TMG_EVENTTYPE = '" + EVENT_TYPE_STATUS_CHANGE + "'")

        elif data.isActionNull():
            # No action defined - this is a RESEND event
            data.setCurrentData("TMG_EVENTTYPE", EVENT_TYPE_RESEND)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Action is null - setting TMG_EVENTTYPE = '" + EVENT_TYPE_RESEND + "'")

        else:
            # Check TMG_ROUTING change
            routing_value = data.getCurrentData("TMG_ROUTING")
            routing_changed = data.isCurrentDataChanged("TMG_ROUTING")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_ROUTING value = '" + str(routing_value) + "', TMG_ROUTING changed = " + str(routing_changed))

            if routing_value is not None and routing_changed:
                # TMG_ROUTING was changed - this is a RESEND event
                data.setCurrentData("TMG_EVENTTYPE", EVENT_TYPE_RESEND)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_ROUTING changed detected - setting TMG_EVENTTYPE = '" + EVENT_TYPE_RESEND + "'")
            else:
                # Default case - field change event
                data.setCurrentData("TMG_EVENTTYPE", EVENT_TYPE_FIELD_CHANGE)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": No status/routing change, action exists - setting TMG_EVENTTYPE = '" + EVENT_TYPE_FIELD_CHANGE + "'")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Control value is not '1' (value = '" + str(event_type_control_value) + "') - skipping event type assignment")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting set_event_type()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData  - StructureData for the external (outbound) record
#   extSystem - String name of the external system (replaces getExtSystem())
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

try:
    # breakData() splits the structure for field-level access
    erData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": erData.breakData() completed")

    # Evaluate and set the event type based on business rules
    set_event_type(erData, extSystem)

except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Publish Channel
# 3. Name: [Select the appropriate Publish Channel]
# 4. Processing Point: User Exit
# 5. Before/After: Before (to transform data before publish)
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: The script name is auto-generated by Maximo based on the channel
# and processing point selections in the wizard.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_COMMON_USEREXIT",
    "description": "Sets TMG_EVENTTYPE on outbound data based on status change, routing change, or action state",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
