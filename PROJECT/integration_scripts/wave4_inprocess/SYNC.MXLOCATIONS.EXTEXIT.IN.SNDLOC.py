# ==============================================================================
# SCRIPT:          TMG_SNDLOC_LOCATIONS_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          LOCATIONS (Enterprise Service InProcess)
# DESCRIPTION:     SendLocation LOCATIONS inbound processing:
#                  When EB sends an update to an existing location, prevents
#                  MIF from deleting TMG_SPECIALINDLOCS records attached to the
#                  location in Maximo. Uses ControlsCache for TMG_BT_SndLoc/
#                  TMG_LIPSILNORPLFORSYS list control. Checks TMG_TRIGGERSYSID
#                  against control list before allowing deletion.
#
# CONVERTED FROM:  tmg.iface.app.locations.TMG_SndLoc_LocationsInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20140507   X2SCHOUD   Created.
# 20190605   X2GPARAS   MX 7.6 - ALM 5661:SendLocation (MIF). - Updated the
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
from psdi.iface.mic import MicUtil
from psdi.iface.proc import ControlsCache
from psdi.util import MXApplicationException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDLOC_LOCATIONS_INPROCESS"

# --- Load List Control at Script Init ---
tmg_spec_ind_locs_list_control = ControlsCache.getInstance().getListControl(
    "TMG_BT_SndLoc", "TMG_LIPSILNORPLFORSYS")


def after_replace(child):
    # Overrides the base afterReplace() method. The base method deletes all
    # child objects from Maximo which are not in the XML when action is
    # "Replace" at child MBO level. This method skips the deletion of
    # TMG_SPECIALINDLOCS records when the TMG_TRIGGERSYSID matches the
    # control list.
    #
    # Args:
    #   child: MboRemote - the child MBO being evaluated for replacement

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering after_replace()")

    if primaryMbo is not None:
        if logger.isDebugEnabled():
            logger.debug("triggersysid from primarymbo: "
                + primaryMbo.getString("TMG_TRIGGERSYSID"))

    mbo_name = child.getThisMboSet().getName()

    if mbo_name == "TMG_SPECIALINDLOCS":
        if not child.isSelected() and not child.toBeDeleted():
            trigger_system = None

            if primaryMbo is not None:
                trigger_system = primaryMbo.getString("TMG_TRIGGERSYSID")

            if trigger_system is not None and len(trigger_system) > 0:
                if tmg_spec_ind_locs_list_control.contains(trigger_system):
                    if logger.isDebugEnabled():
                        logger.debug(class_name
                            + ": TMG_TRIGGERSYSID '" + str(trigger_system)
                            + "' found in control list - skipping deletion of TMG_SPECIALINDLOCS")
                        logger.debug(class_name + ": Leaving after_replace()")
                    return True
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name
                            + ": TMG_TRIGGERSYSID '" + str(trigger_system)
                            + "' NOT in control list - allowing base afterReplace")
                    return False
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name
                        + ": TMG_TRIGGERSYSID is null/empty - allowing base afterReplace")
                return False
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name
                    + ": Child is selected or toBeDeleted - allowing base afterReplace")
            return False
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name
                + ": Child MBO '" + str(mbo_name)
                + "' is not TMG_SPECIALINDLOCS - allowing base afterReplace")
        return False

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving after_replace()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a MicSetIn InProcess script (afterReplace equivalent).
# Implicit variables available in Enterprise Service InProcess scripts:
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   mbo         - The current child MBO (for afterReplace context)
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess - afterReplace)")

try:
    # The afterReplace logic is invoked by the integration framework
    # for each child MBO during Replace action processing.
    # In script context, 'mbo' represents the child being evaluated.
    skip_delete = after_replace(mbo)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": after_replace returned skip_delete = " + str(skip_delete))

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException raised - group = '"
            + error_group + "', key = '" + error_key + "'")
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error in InProcess execution: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting main execution (InProcess - afterReplace)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Enterprise Service
# 3. Name: SendLocation (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (afterReplace)
# 5. Object Structure: MXLOCATIONS
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.locations.TMG_SndLoc_LocationsInProcess
# which extended MicSetIn.
#
# The afterReplace logic prevents deletion of TMG_SPECIALINDLOCS child
# records when the TMG_TRIGGERSYSID is found in the TMG_LIPSILNORPLFORSYS
# list control.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDLOC_LOCATIONS_INPROCESS",
    "description": "SendLocation LOCATIONS inbound InProcess - prevents deletion of TMG_SPECIALINDLOCS",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
