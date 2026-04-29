# ==============================================================================
# SCRIPT:          TMG_MXOBJECTDEPLOYER_COMMON_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          Generic (Enterprise Channel UserExit)
# DESCRIPTION:     Transforms XML for object deployer common publish channels:
#                  1) Changes action based on integration controls
#                     TMG_VIPPCACTNDFLT (default) and TMG_LIPPCACTNOVRDLST (override)
#                  2) Changes Publish prefix to Sync on root element name
#
# CONVERTED FROM:  tmg.iface.util.TMG_MXObjectDeployer_CommonUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20221101   x2schoud   Created
# 20240205   x2vthakk   Added Method to handle Action in XML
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
class_name = "TMG_MXOBJECTDEPLOYER_COMMON_USEREXIT"


def change_publish_to_sync(data):
    # Updates the root node name from "Publish..." to "Sync...".
    #
    # Args:
    #   data: StructureData - the outbound record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering change_publish_to_sync()")

    old_root = data.getRootName()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": XML Root Name before Transformation: " + str(old_root))

    if old_root is not None and old_root.startswith("Publish"):
        new_root = "Sync" + old_root[len("Publish"):]
        data.getData().getRootElement().setName(new_root)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": XML Root Name After Transformation: " + str(new_root))
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Root does not start with 'Publish', no transformation needed")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving change_publish_to_sync()")


def change_action(data):
    # Updates the action attribute based on integration controls
    # TMG_VIPPCACTNDFLT and TMG_LIPPCACTNOVRDLST.
    #
    # Args:
    #   data: StructureData - the outbound record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering change_action()")

    ext_sys_name = extSystem
    iface_name = ifaceName
    default_control_name = "TMG_VIPPCACTNDFLT"
    default_control_value = None
    action_value = None
    publish_channel_found = False

    if logger.isDebugEnabled():
        logger.debug(class_name + ": extSystem = " + str(ext_sys_name))
        logger.debug(class_name + ": ifaceName = " + str(iface_name))

    # Get default control value
    if ControlsCache.getInstance().isControlExists(ext_sys_name, default_control_name):
        default_control_value = ControlsCache.getInstance().getValueControl(
            ext_sys_name, default_control_name)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": TMG_VIPPCACTNDFLT = " + str(default_control_value))
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": TMG_VIPPCACTNDFLT control does not exist")

    if default_control_value is not None \
            and not default_control_value.equalsIgnoreCase("") \
            and not default_control_value.equalsIgnoreCase("OMIT"):

        # Check override list control
        list_control_name = "TMG_LIPPCACTNOVRDLST"
        tmg_lip_list = []

        if ControlsCache.getInstance().isControlExists(ext_sys_name, list_control_name):
            tmg_lip_list = ControlsCache.getInstance().getListControl(ext_sys_name, list_control_name)

            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_LIPPCACTNOVRDLST list size = " + str(tmg_lip_list.size()))

            if not tmg_lip_list.isEmpty():
                for i in range(tmg_lip_list.size()):
                    action_value = None
                    list_entry = str(tmg_lip_list.get(i))
                    tilde_idx = list_entry.index("~")
                    list_control_pc_value = list_entry[:tilde_idx]
                    list_control_act_value = list_entry[tilde_idx + 1:]

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": List entry[" + str(i) + "] PC="
                                     + list_control_pc_value + " ACT=" + list_control_act_value)

                    if iface_name.equalsIgnoreCase(list_control_pc_value):
                        if not "OMIT".equalsIgnoreCase(list_control_act_value):
                            action_value = list_control_act_value
                        publish_channel_found = True

                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Publish channel match found, action_value = "
                                         + str(action_value))
                    else:
                        action_value = default_control_value

                    if publish_channel_found:
                        break

                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Final Action after processing: " + str(action_value))

                if action_value is not None:
                    data.setCurrentAction(action_value)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": setCurrentAction(" + str(action_value) + ")")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_LIPPCACTNOVRDLST control does not exist")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": TMG_VIPPCACTNDFLT is empty or OMIT, skipping action change")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving change_action()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available:
#   irData    - StructureData for the outbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the interface/publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

irData.breakData()

# Change action first, then change Publish to Sync
change_action(irData)
change_publish_to_sync(irData)

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_MXOBJECTDEPLOYER_COMMON_USEREXIT",
    "description": "Transform XML for object deployer - change action via controls and Publish to Sync",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
