# ==============================================================================
# SCRIPT:          TMG_TRIMATTR_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          N/A (Publish Channel UserExit)
# DESCRIPTION:     User exit class for character trimming. Invokes the common
#                  trimming logic from tmg_iface_util to handle attributes with
#                  byte length larger than string length.
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_TrimAttrUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20151124   X2SCHOUD   Created.
# 20160418   X2SCHOUD   PPM31258: Changed the method signatures.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# -- Maximo Integration Imports ------------------------------------------------
from psdi.iface.mic import MicUtil

# -- Wave 1 Utility Imports ----------------------------------------------------
from wave1_utilities.tmg_iface_util import evaluate_trimming_of_attr_values

# -- Logger Configuration ------------------------------------------------------
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_TRIMATTR_USEREXIT"

# ==============================================================================
# set_user_value_out
# Outbound user exit function that trims attribute values on the outbound
# StructureData before the message is published to the external system.
# This function is bound to the Publish Channel as a User Exit and is
# invoked automatically by the integration framework during outbound
# processing.
#
# Implicit variables (provided by MAS 9 integration runtime):
#   erData     - StructureData for the outbound message
#   extSystem  - the External System name (String)
#   userInfo   - the UserInfo object for the current session
#
# Processing:
#   1. Calls breakData() on erData to split compound structures
#   2. Delegates to evaluate_trimming_of_attr_values() from tmg_iface_util
#      which reads the TMG_LIPTRIMATTR list control on the External System
#      to decide which fields need byte-length trimming
#
# Returns:
#   None (erData is modified in place; MAS 9 scripts do not return values)
# ==============================================================================
def set_user_value_out():
    method_name = "set_user_value_out"

    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    # Break compound data structures before trimming
    if logger.isDebugEnabled():
        logger.debug(class_name + "." + method_name + " - Calling erData.breakData()")

    erData.breakData()

    if logger.isDebugEnabled():
        logger.debug(class_name + "." + method_name + " - breakData() complete")

    # Delegate to common trimming utility
    # Fourth argument True indicates outbound processing
    if logger.isDebugEnabled():
        logger.debug(class_name + "." + method_name
                     + " - Calling evaluate_trimming_of_attr_values()"
                     + " extSystem=" + str(extSystem))

    evaluate_trimming_of_attr_values(extSystem, erData, userInfo, True)

    if logger.isDebugEnabled():
        logger.debug(class_name + "." + method_name
                     + " - evaluate_trimming_of_attr_values() complete")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")


# ==============================================================================
# Main Script Entry Point
# MAS 9 integration scripts execute from the module level. The function is
# called here so that the Publish Channel user exit binding triggers the
# trimming logic.
# ==============================================================================
set_user_value_out()
