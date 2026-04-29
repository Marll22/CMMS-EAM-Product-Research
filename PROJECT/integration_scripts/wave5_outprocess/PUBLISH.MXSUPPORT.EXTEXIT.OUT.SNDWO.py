# ==============================================================================
# SCRIPT:          PUBLISH.MXSUPPORT.EXTEXIT.OUT.SNDWO
# LP:              N/A (Name-based integration binding)
# OBJECT:          TMG_SUPPORT (OutProcess)
# DESCRIPTION:     SendWO TMG_SUPPORT outbound processing. Only processes if
#                  ORGID='ORG1' and TMG_SUPPORT mbo passes support type filter.
#                  Uses ControlsCache TMG_BT_SndWO/TMG_LSNDSPPTTYPES for
#                  support type filtering. Nearly identical to EXPWO variant
#                  but uses different ControlsCache key.
#
# CONVERTED FROM:  tmg.iface.app.tmg_support.TMG_SndWO_SCSupportOutProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20121004   X2SGJAYE   Updated class to remove ambiguous PROCESS/SKIP errors.
#                        Replaced PROCESS with 1, SKIP with 119.
# 20130710   X2RKGUPT   MX 7.5 Upgrade: Changed class name, location, PVCS proj.
# 20130726   X2RKGUPT   Java Comment Cleanup, Added debug statements.
# 20130729   X2SCHOUD   Cleaned up code. Corrected for MX 7.5. Added comments.
# 20150818   X2SCHOUD   ALM4334,4285: Modified the filter criteria.
# 20150819   X2SCHOUD   ALM4334,4285: Closed a Mbo Set.
# 20170407   X2GPARAS   PPM30716 MIF: Update ExportWorkOrders to use child
#                        events or data export to send TMG_SUPPORT.
# 20190320   X2CJCOUR   PPM38141 & 38238 MIF: Update Merger ExportWorkOrders
#                        and UpdateWorkorders into SendWorkorders.
# 20190614   X2CJCOUR   ALM 5671: SendWorkOrder (MIF)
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
from psdi.iface.proc import ControlsCache

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "PUBLISH.MXSUPPORT.EXTEXIT.OUT.SNDWO"

# --- Internal result codes (from original Java) ---
RESULT_PROCESS = 1
RESULT_SKIP = 2


def tmg_check_business_rules_for_support_mbo(int_mbo):
    # Evaluates the filter criteria when current MBO is TMG_SUPPORT.
    # Checks current and previous TMG_SUPPORTTYPE against the interface
    # control list TMG_BT_SndWO/TMG_LSNDSPPTTYPES.
    #
    # Args:
    #   int_mbo: MboRemote - the TMG_SUPPORT MBO being evaluated
    #
    # Returns:
    #   int - RESULT_PROCESS (1) if record should be processed,
    #         RESULT_SKIP (2) if record should be skipped

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering tmg_check_business_rules_for_support_mbo()")

    tmg_support_type_list_control = ControlsCache.getInstance().getListControl(
        "TMG_BT_SndWO", "TMG_LSNDSPPTTYPES")

    cur_sup_type = int_mbo.getString("TMG_SUPPORTTYPE")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": current Support Type: " + str(cur_sup_type))

    cur_sup_type_matches = False
    if tmg_support_type_list_control.contains(cur_sup_type):
        cur_sup_type_matches = True

    # If the TMG_SUPPORT record is added and support type value
    # exists in iface control, then process.
    if int_mbo.toBeAdded() and cur_sup_type_matches:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": New TMG_SUPPORT record added")
            logger.debug(class_name + ": Leaving tmg_check_business_rules_for_support_mbo()")
        return RESULT_PROCESS

    # If the TMG_SUPPORT record is updated and the current value or
    # the previous value exists in iface control, then process.
    if not int_mbo.toBeAdded() and not int_mbo.toBeDeleted():
        if logger.isDebugEnabled():
            logger.debug(class_name + ": TMG_SUPPORT record updated")
        if int_mbo.isModified("TMG_SUPPORTTYPE"):
            if cur_sup_type_matches:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Leaving tmg_check_business_rules_for_support_mbo()")
                return RESULT_PROCESS

            prev_sup_type = int_mbo.getDatabaseValue("TMG_SUPPORTTYPE").toString()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Previous Support Type: " + str(prev_sup_type))

            if tmg_support_type_list_control.contains(prev_sup_type):
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Leaving tmg_check_business_rules_for_support_mbo()")
                return RESULT_PROCESS

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving tmg_check_business_rules_for_support_mbo()")
    return RESULT_SKIP


def check_business_rules(int_mbo, mos_det_info, ovrd_col_value_map):
    # Evaluates the outbound record and flags it to PROCESS or SKIP.
    # Only processes if ORGID='ORG1'. For TMG_SUPPORT MBOs, applies
    # additional support type filtering via ControlsCache.
    #
    # Args:
    #   int_mbo: MboRemote - the current MBO being published
    #   mos_det_info: MosDetailInfo - object structure detail metadata
    #   ovrd_col_value_map: Map - override column value map
    #
    # Returns:
    #   int - MosConstants.PROCESS or MosConstants.SKIP

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules()")

    # Note: In automation script context, we cannot call super.checkBusinessRules().
    # The base MicSetOut.checkBusinessRules default is PROCESS.
    rule = MosConstants.PROCESS

    if logger.isDebugEnabled():
        logger.debug(class_name + ": MBO name = " + str(int_mbo.getName()))
        logger.debug(class_name + ": Default flag = " + str(rule))

    # Evaluate extra functionality only if ORGID is 'ORG1'
    if int_mbo.getString("ORGID") == "ORG1":
        if int_mbo.getName().equalsIgnoreCase("TMG_SUPPORT"):
            result1 = tmg_check_business_rules_for_support_mbo(int_mbo)

            if result1 == RESULT_SKIP:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Skipping the SendWorkOrder transaction: "
                        + str(int_mbo.getRecordIdentifer()))
                return MosConstants.SKIP

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Leaving check_business_rules()")
        return rule

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_business_rules()")
        logger.debug(class_name + ": Skipping the SendWorkOrder transaction: "
            + str(int_mbo.getRecordIdentifer()))
    return MosConstants.SKIP


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an OutProcess script (MicSetOut.checkBusinessRules equivalent).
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
        if result == MosConstants.SKIP:
            logger.debug(class_name + ": Final decision = SKIP")
        else:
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
# 3. Name: [Select the SendWorkOrders / MXSUPPORT Publish Channel]
# 4. Processing Point: OutProcess (checkBusinessRules)
# 5. Script Language: Python
# 6. Paste this script
#
# NOTE: This script replaces the Java class TMG_SndWO_SCSupportOutProcess
# which extended MicSetOut. It filters TMG_SUPPORT records for SendWO
# outbound processing based on ORGID and support type controls.
# Differs from EXPWO variant only in ControlsCache key: TMG_BT_SndWO.
# ==============================================================================
scriptConfig = {
    "autoscript": "PUBLISH.MXSUPPORT.EXTEXIT.OUT.SNDWO",
    "description": "OutProcess: SendWO TMG_SUPPORT outbound - filter by ORGID and support type",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
