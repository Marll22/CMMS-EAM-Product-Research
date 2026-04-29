# ==============================================================================
# SCRIPT:          TMG_SNDPR_PR_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          PR (Enterprise Channel UserExit)
# DESCRIPTION:     UserExit class for P2P-I01.
#                  1) Verifies if the inbound message is from "TEAMS"
#                  2) Retrieves siteid based on passed parameters
#                  3) Validates the GL accounts on PRLINEs and determines
#                     the transaction need to be skipped or not.
#
# CONVERTED FROM:  tmg.iface.app.pr.TMG_SndPR_PRUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20081014   X2WDING    MX6 Created
# 20170727   X2CJCOUR   MX 7.5 Upgrade: Changed class name, changed class
#                        location, and moved source code to new PVCS project.
# 20171016   X2GPARAS   PPM 33348: Update Send Purchase Request Interface from
#                        MX to TEAMS.
# 20190506   X2AKATUK   ALM:5665 MX 76 Upgrade
# 20200820   X2AKATUK   PPM 41413: EF - Removed logic that filters on account
#                        number
# 20200824   X2AKATUK   PPM 41413: EF - Updated the logic that sets the ORGID
#                        and SITEID logic as ORGID field is populated by TEAMS.
# 20210201   X2AKATUK   PPM 41413: EF - Added logic to retrieve TMG_CHARGEDEPT
#                        & TMG_CHARGEDEPTDESC from SITE based on orgid and siteid
# 20210318   X2AKATUK   PPM 41413: EF - Removed previous revision POET logic.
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
from psdi.util import MXApplicationException
from wave1_utilities.tmg_inv_util import mx_site

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDPR_PR_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn equivalent).
# Implicit variables available:
#   irData    - StructureData for the inbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

irData.breakData()

sender = irData.getCurrentData("SENDERSYSID")

if logger.isDebugEnabled():
    logger.debug(class_name + ": SENDERSYSID = " + str(sender))

if sender is not None and sender == "TEAMS":
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Sender is TEAMS, proceeding with SITEID lookup")

    orgid = irData.getCurrentData("ORGID")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": ORGID = " + str(orgid))

    if orgid is not None:
        store_loc = irData.getCurrentData("STORELOC")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": STORELOC = " + str(store_loc))

        # Retrieve siteid from storeroom and orgid
        site_info = mx_site(store_loc, orgid, userInfo)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": mx_site returned site_info = " + str(site_info))

        if site_info[1] is not None:
            irData.setCurrentData("SITEID", site_info[1])
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Set SITEID = " + str(site_info[1]))
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": SITEID not found for the TEAMS PR Inbound transaction")
            raise MXApplicationException("iface",
                "SITEID is not found for the TEAMS PR Inbound transaction.")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": ORGID not found for the TEAMS PR Inbound transaction")
        raise MXApplicationException("iface",
            "ORGID is not found for the TEAMS PR Inbound transaction.")
else:
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Sender is not TEAMS, skipping SITEID logic")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDPR_PR_USEREXIT",
    "description": "UserExit for P2P-I01 - verify TEAMS sender, retrieve SITEID, validate GL accounts",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
