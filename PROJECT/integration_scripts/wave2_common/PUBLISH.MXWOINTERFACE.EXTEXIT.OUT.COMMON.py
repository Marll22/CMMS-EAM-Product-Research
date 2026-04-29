# ==============================================================================
# SCRIPT:          TMG_NTFYWO_COMMON_OUTPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          WORKORDER (OutProcess)
# DESCRIPTION:     Allow WAPPR status to be processed if status was ever APPR.
#                  Otherwise record is SKIPPED. Checks WORKORDER, WOACTIVITY,
#                  and PLUSPERMIT MBOs on the primary table.
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_NtfyWO_CommonOutProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20091117   MAGREENB   Created
# 20130829   X2GPARAS   MX 7.5 Upgrade: Changed file name, moved recurrence
#                        method to WO event filter class, changed
#                        checkBusinessRules method from 2 parameters to 3
# 20140603   X2AKATUK   ALM-2520: Changed if condition to execute skip code
#                        only on primary MBO.
# 20140617   X2GPARAS   ALM-2667: Cannot add Support on Reviews tab of Work
#                        Order Tracking Nuc
# 20150728   X2GPARAS   ALM-4224: Interface Requirements for INC974154 Permits
#                        Scaffolding and Insulation. Added PLUSPERMIT in if Loop
# 20160114   X2SCHOUD   ALM4631: Modify the logic to skip the WAPPR Work Orders.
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
from psdi.mbo import MboConstants

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_NTFYWO_COMMON_OUTPROCESS"

# --- Valid Prior-Status Set ---
# Work orders in WAPPR are only processed if they have previously been in one
# of these statuses.  If they have never reached any of these statuses the
# record is SKIPPED (not sent to the external system).
VALID_PRIOR_STATUSES = (
    "APPR", "INPRG", "PLANNED", "PMAPPR",
    "SCHED", "WKCOMP", "WMATL", "WPLAN"
)


def check_business_rules(mbo, mos_det_info, ovrd_col_value_map):
    # Determines whether an outbound work order record should be PROCESSED
    # or SKIPPED based on the current status and status history.
    #
    # Logic:
    #   1. Only applies to the primary table in the object structure.
    #   2. Only applies to WORKORDER, WOACTIVITY, and PLUSPERMIT MBOs.
    #   3. If current status is WAPPR:
    #      a. If only one status history record exists -> SKIP (never approved).
    #      b. If no prior status in VALID_PRIOR_STATUSES -> SKIP.
    #      c. Otherwise -> PROCESS.
    #   4. All other statuses -> PROCESS.
    #
    # Args:
    #   mbo: MboRemote - the current MBO being evaluated
    #   mos_det_info: MosDetailInfo - object structure detail metadata
    #   ovrd_col_value_map: Map - override column value map
    #
    # Returns:
    #   int - MosConstants.PROCESS or MosConstants.SKIP

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules()")

    mbo_name = mbo.getName()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Processing MBO name = " + str(mbo_name))

    wo_status_set = None

    try:
        # --- Gate 1: Primary table check ---
        is_primary = mos_det_info.isPrimaryTable()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": isPrimaryTable = " + str(is_primary))

        if not is_primary:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Not primary table - returning PROCESS")
            return MosConstants.PROCESS

        # --- Gate 2: MBO name check ---
        is_target_mbo = (mbo_name == "WORKORDER"
                         or mbo_name == "WOACTIVITY"
                         or mbo_name == "PLUSPERMIT")
        if logger.isDebugEnabled():
            logger.debug(class_name + ": MBO name '" + str(mbo_name) + "' is target MBO = " + str(is_target_mbo))

        if not is_target_mbo:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": MBO name is not WORKORDER/WOACTIVITY/PLUSPERMIT - returning PROCESS")
            return MosConstants.PROCESS

        # --- Gate 3: Status check ---
        current_status = mbo.getString("STATUS")
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Current STATUS = '" + str(current_status) + "'")

        if current_status is None or not current_status.upper() == "WAPPR":
            if logger.isDebugEnabled():
                logger.debug(class_name + ": STATUS is not WAPPR - returning PROCESS")
            return MosConstants.PROCESS

        # --- STATUS is WAPPR - evaluate history ---
        if logger.isDebugEnabled():
            logger.debug(class_name + ": STATUS is WAPPR - checking WOSTATUS history")

        wo_status_set = mbo.getMboSet("WOSTATUS")
        status_count = wo_status_set.count()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": WOSTATUS record count = " + str(status_count))

        # --- Gate 4: Single status record means never approved ---
        if status_count <= 1:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Only " + str(status_count) + " status record(s) - WO was never beyond WAPPR - returning SKIP for: " + str(mbo.getRecordIdentifer()))
            return MosConstants.SKIP

        # --- Gate 5: Check for valid prior statuses ---
        where_clause = "STATUS in ('" + "', '".join(VALID_PRIOR_STATUSES) + "')"
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Applying where clause to WOSTATUS: " + where_clause)

        wo_status_set.setWhere(where_clause)
        wo_status_set.reset()

        is_empty = wo_status_set.isEmpty()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": WOSTATUS with valid prior statuses isEmpty = " + str(is_empty))

        if is_empty:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": No valid prior status found - returning SKIP for: " + str(mbo.getRecordIdentifer()))
            return MosConstants.SKIP

        # --- All gates passed: WO was previously in a valid status ---
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Valid prior status found - returning PROCESS for: " + str(mbo.getRecordIdentifer()))
        return MosConstants.PROCESS

    finally:
        if wo_status_set is not None:
            wo_status_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": WOSTATUS MboSet closed in finally block")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Exiting check_business_rules()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an OutProcess script (MicSetOut.checkBusinessRules equivalent).
# Implicit variables available in Publish Channel OutProcess scripts:
#   mbo          - MboRemote for the current record being published
#   mosDetInfo   - MosDetailInfo with object structure metadata
#   ovrdColValueMap - Map of override column values (may be None)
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
# 3. Name: [Select the NtfyWO Publish Channel]
# 4. Processing Point: OutProcess (checkBusinessRules)
# 5. Script Language: Python
# 6. Paste this script
#
# NOTE: The script name is auto-generated by Maximo based on the channel
# and processing point selections in the wizard. This script replaces the
# Java class TMG_NtfyWO_CommonOutProcess which was registered as an
# OutProcess class on the Publish Channel definition.
#
# IMPORTANT: In MAS 9, OutProcess Java classes are replaced by automation
# scripts bound to the Publish Channel at the same processing point.
# The checkBusinessRules return value (PROCESS/SKIP) is communicated
# via the implicit 'responsedata' variable.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_NTFYWO_COMMON_OUTPROCESS",
    "description": "OutProcess: Skip WAPPR work orders that were never in an approved status",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
