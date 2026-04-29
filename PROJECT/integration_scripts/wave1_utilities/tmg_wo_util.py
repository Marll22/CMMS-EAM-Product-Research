# *****************************************************************************
#
#  SCRIPT:          TMG_WO_UTIL
#  LP:              N/A (Utility module - imported by other scripts)
#  OBJECT:          N/A (Utility module)
#  DESCRIPTION:     Common utility module for Workorder integrations.
#                   Provides schedule type determination based on org-specific
#                   business rules (ORG1 vs non-ORG1 logic).
#
#  CONVERTED FROM:  tmg.iface.app.common.TMG_WOUtil
#
#  ORIGINAL HISTORY:
#  CHG DATE  DEV NTID  DESCRIPTION
#  --------  --------  ---------------------------------------------------------
#  20151124  X2SCHOUD  Created.
#  20151201  X2SCHOUD  ALM4631: Modified the logic in determineSchedType()
#                      method.
#  20160116  X2SCHOUD  ALM4631: Added the check for TMG_PVDAILY.
#  20160408  X2GPARAS  PPM30726:INC000001494263 RESEARCH: MIF Logic Major Null
#                      Pointer Exception.
#  20180713  X2SCHOUD  PPM36539: Include the logic for TMG_PROJID.
#  20181101  X2AKATUK  PPM3789: Update the MX to P6 logic associated to the
#                      TMG_PROJID field.
#
#  CONVERSION HISTORY:
#  CHG DATE  DEV NTID  DESCRIPTION
#  --------  --------  ---------------------------------------------------------
#  20260226  SPIDERMAN Converted from Java to Jython utility module for MAS 9.
#
#  PWC REVIEW: Pending
#
# *****************************************************************************

from psdi.iface.mic import MicUtil
from psdi.util import MXException

# ---------------------------------------------------------------------------
# Module-level logger and class name for enter/exit logging
# ---------------------------------------------------------------------------
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_WO_UTIL"


def determine_sched_type(str_data):
    # Determines the schedule type based on org-specific conditions.
    #
    # For ORG1 org:
    #   - Returns "OUTAGE" if TMG_OUTAGEREQD is true AND TMG_PVDAILY is false
    #   - Returns "DAILY" otherwise
    # For non-ORG1 orgs:
    #   - Returns "OUTAGE" if TMG_OUTAGEID or TMG_PROJID has a value
    #   - Returns "DAILY" otherwise
    #
    # Args:
    #   str_data - StructureData object from the integration framework
    #
    # Returns:
    #   String - "OUTAGE" or "DAILY"
    #
    # Raises:
    #   MXException - if StructureData access fails

    method_name = "determine_sched_type"

    if logger.isDebugEnabled():
        logger.debug("Entering %s.%s()" % (class_name, method_name))

    # ------------------------------------------------------------------
    # Extract field values from StructureData
    # ------------------------------------------------------------------
    outage_id = str_data.getCurrentData("TMG_OUTAGEID")
    org_id = str_data.getCurrentData("ORGID")
    proj_id = str_data.getCurrentData("TMG_PROJID")
    unit_cond = str_data.getCurrentData("TMG_UNITCOND")

    if logger.isDebugEnabled():
        logger.debug("%s.%s() - orgId=[%s], outageId=[%s], projId=[%s], unitCond=[%s]"
                     % (class_name, method_name, str(org_id), str(outage_id),
                        str(proj_id), str(unit_cond)))

    # ------------------------------------------------------------------
    # ORG1 org logic: use boolean flags TMG_OUTAGEREQD and TMG_PVDAILY
    # ------------------------------------------------------------------
    if org_id == "ORG1":
        if logger.isDebugEnabled():
            logger.debug("%s.%s() - ORG1 org detected, checking outage/pvdaily flags"
                         % (class_name, method_name))

        outage_reqd = str_data.getCurrentDataAsBoolean("TMG_OUTAGEREQD")
        pv_daily = str_data.getCurrentDataAsBoolean("TMG_PVDAILY")

        if logger.isDebugEnabled():
            logger.debug("%s.%s() - outageReqd=[%s], pvDaily=[%s]"
                         % (class_name, method_name, str(outage_reqd), str(pv_daily)))

        if outage_reqd and not pv_daily:
            if logger.isDebugEnabled():
                logger.debug("%s.%s() - ORG1: outageReqd=true, pvDaily=false -> returning OUTAGE"
                             % (class_name, method_name))
                logger.debug("Leaving %s.%s()" % (class_name, method_name))
            return "OUTAGE"

        if logger.isDebugEnabled():
            logger.debug("%s.%s() - ORG1: defaulting to DAILY"
                         % (class_name, method_name))
            logger.debug("Leaving %s.%s()" % (class_name, method_name))
        return "DAILY"

    # ------------------------------------------------------------------
    # Non-ORG1 org logic: check TMG_OUTAGEID and TMG_PROJID for values
    # ------------------------------------------------------------------
    else:
        if logger.isDebugEnabled():
            logger.debug("%s.%s() - Non-ORG1 org [%s], checking outageId/projId"
                         % (class_name, method_name, str(org_id)))

        if (outage_id is not None and len(outage_id) > 0) \
                or (proj_id is not None and len(proj_id) > 0):
            if logger.isDebugEnabled():
                logger.debug("%s.%s() - Non-ORG1: outageId or projId present -> returning OUTAGE"
                             % (class_name, method_name))
                logger.debug("Leaving %s.%s()" % (class_name, method_name))
            return "OUTAGE"

    # ------------------------------------------------------------------
    # Default: return DAILY
    # ------------------------------------------------------------------
    if logger.isDebugEnabled():
        logger.debug("%s.%s() - Defaulting to DAILY" % (class_name, method_name))
        logger.debug("Leaving %s.%s()" % (class_name, method_name))
    return "DAILY"
