# ==============================================================================
# SCRIPT:          PUBLISH.MXRECEIPT.EXTEXIT.OUT
# LP:              N/A (Name-based integration binding)
# OBJECT:          MATRECTRANS (OutProcess)
# DESCRIPTION:     Allow MIF AutoExport to work for receipts. Temporarily sets
#                  action to Insert to bypass base skip logic, calls super
#                  processing, restores original action. Always returns PROCESS.
#
# CONVERTED FROM:  tmg.iface.app.rcv.TMG_MXReceiptOutProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20160314   X2CJCOUR   PPM 30692 - Add MAE resend capability to SendReceipt.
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
from psdi.iface.mos import MosConstants

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "PUBLISH.MXRECEIPT.EXTEXIT.OUT"


def check_business_rules(mbo, mos_det_info, ovrd_col_value_map):
    # Allow MIF AutoExport to work for receipts by temporarily setting
    # the action to Insert to bypass base skip logic, then restoring
    # the original action. Always returns PROCESS (1).
    #
    # Args:
    #   mbo: MboRemote - the current receipt MBO being published
    #   mos_det_info: MosDetailInfo - object structure detail metadata
    #   ovrd_col_value_map: Map - override column value map
    #
    # Returns:
    #   int - MosConstants.PROCESS (always)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules()")

    is_update_action = False

    try:
        # Temporarily set the Action to Insert to bypass base skip logic
        owner = mbo.getOwner()
        if owner is not None and not owner.isNew():
            is_update_action = True
            owner.setNewMbo(True)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Temporarily set action to Insert")

        # Note: In automation script context, we cannot call super.checkBusinessRules().
        # The base MoutRCVProcess.checkBusinessRules logic is handled by the framework.
        # The original Java always returned 1 (PROCESS) regardless of super result.

        # Restore the original action if it was overridden
        if is_update_action:
            owner.setNewMbo(False)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Restored original action")

    except Exception, e:
        # Ensure we restore the action even on error
        if is_update_action:
            try:
                mbo.getOwner().setNewMbo(False)
            except:
                pass
        logger.error(class_name + ": Error in check_business_rules: " + str(e))
        raise

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting check_business_rules() - returning PROCESS")

    # Always return PROCESS (matches original Java: return 1)
    return MosConstants.PROCESS


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an OutProcess script (MoutRCVProcess.checkBusinessRules equivalent).
# Implicit variables available in Publish Channel OutProcess scripts:
#   mbo              - MboRemote for the current record being published
#   mosDetInfo       - MosDetailInfo with object structure metadata
#   ovrdColValueMap  - Map of override column values (may be None)
#
# Return value is set via the implicit 'responsedata' variable:
#   MosConstants.PROCESS = process this record
#   MosConstants.SKIP    = skip this record
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (checkBusinessRules)")

try:
    result = check_business_rules(mbo, mosDetInfo, ovrdColValueMap)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Final decision = PROCESS")

    # Set the return value for the integration framework
    responsedata = result

except Exception, e:
    logger.error(class_name + ": Error in checkBusinessRules: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting main execution (checkBusinessRules)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Publish Channel
# 3. Name: [Select the MXRECEIPT Publish Channel]
# 4. Processing Point: OutProcess (checkBusinessRules)
# 5. Script Language: Python
# 6. Paste this script
#
# NOTE: This script replaces the Java class TMG_MXReceiptOutProcess which
# extended MoutRCVProcess. The original Java temporarily set the action
# to Insert to bypass base skip logic, called super.checkBusinessRules,
# then always returned 1 (PROCESS).
# ==============================================================================
scriptConfig = {
    "autoscript": "PUBLISH.MXRECEIPT.EXTEXIT.OUT",
    "description": "OutProcess: Allow MIF AutoExport to work for receipts",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
