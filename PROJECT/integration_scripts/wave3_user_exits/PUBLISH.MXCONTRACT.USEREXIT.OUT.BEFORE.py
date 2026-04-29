# ==============================================================================
# SCRIPT:          TMG_CONTRACTXMIT_CONTRACT_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          CONTRACT (Publish Channel UserExit)
# DESCRIPTION:     Populate TMG_STATUSHISTORY and TMG_CONTRACTACTIVITYLIST fields
#                  for outbound contract transactions on TMG_PC_MXCONTRACTPURCH
#                  publish channel.
#
# CONVERTED FROM:  tmg.iface.app.contract.TMG_ContractXmit_ContractUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20130411   X2SGJAYE   MX 7.5 Upgrade: Changed class name, changed class
#                        location, and moved source code to new PVCS project.
# 20201112   X2GPARAS   PPM 42373: Enterprise Foundations: MIF: Contracts:
#                        ES Maximo to Oracle Recruiting Cloud (EF_INT_612)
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
from psdi.mbo import SqlFormat
from psdi.server import MXServer
from wave1_utilities.tmg_iface_util import create_comma_delimited

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_CONTRACTXMIT_CONTRACT_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData    - StructureData for the external (outbound) record
#   irData    - StructureData for the internal record (read-only reference)
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

contract_status_set = None
contactivity_set = None

try:
    erData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": erData.breakData() completed")

    pub_channel_name = ifaceName
    if logger.isDebugEnabled():
        logger.debug(class_name + ": pubChannelName = '" + str(pub_channel_name) + "'")

    if pub_channel_name == "TMG_PC_MXCONTRACTPURCH":
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Processing TMG_PC_MXCONTRACTPURCH channel")
            logger.debug(class_name + ": CONTRACTNUM = '" + str(erData.getCurrentDataAsString("CONTRACTNUM")) + "'")

        try:
            # --- Populate TMG_STATUSHISTORY attribute ---
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Querying CONTRACTSTATUS for status history")

            contract_status_set = MXServer.getMXServer().getMboSet("CONTRACTSTATUS", userInfo)
            contract_status_sqf = SqlFormat(userInfo, "CONTRACTNUM=:1 AND ORGID=:2 AND REVISIONNUM=:3")
            contract_status_sqf.setObject(1, "CONTRACTSTATUS", "CONTRACTNUM", erData.getCurrentData("CONTRACTNUM"))
            contract_status_sqf.setObject(2, "CONTRACTSTATUS", "ORGID", erData.getCurrentData("ORGID"))
            contract_status_sqf.setObject(3, "CONTRACTSTATUS", "REVISIONNUM", erData.getCurrentData("REVISIONNUM"))
            contract_status_set.setWhere(contract_status_sqf.format())
            contract_status_set.reset()

            status_list = None
            if not contract_status_set.isEmpty():
                status_list = create_comma_delimited(contract_status_set, "STATUS", 1000)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Status list from CONTRACTSTATUS = '" + str(status_list) + "'")

            if status_list is not None and not status_list.equalsIgnoreCase(""):
                tmg_status_history = str(status_list) + str(erData.getCurrentData("STATUS")) + ","
                erData.setCurrentData("TMG_STATUSHISTORY", tmg_status_history)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Set TMG_STATUSHISTORY = '" + str(tmg_status_history) + "'")
            else:
                tmg_status_history = "," + str(erData.getCurrentData("STATUS")) + ","
                erData.setCurrentData("TMG_STATUSHISTORY", tmg_status_history)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Set TMG_STATUSHISTORY (no prior history) = '" + str(tmg_status_history) + "'")

            # --- Populate TMG_CONTRACTACTIVITYLIST attribute ---
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Querying TMG_CONTACTIVITY for activity list")

            contactivity_set = MXServer.getMXServer().getMboSet("TMG_CONTACTIVITY", userInfo)
            contactivity_sqf = SqlFormat(userInfo, "TMG_CONTRACTNUM=:1 AND ORGID=:2 AND TMG_REVISIONNUM=:3")
            contactivity_sqf.setObject(1, "TMG_CONTACTIVITY", "TMG_CONTRACTNUM", erData.getCurrentData("CONTRACTNUM"))
            contactivity_sqf.setObject(2, "TMG_CONTACTIVITY", "ORGID", erData.getCurrentData("ORGID"))
            contactivity_sqf.setObject(3, "TMG_CONTACTIVITY", "TMG_REVISIONNUM", erData.getCurrentData("REVISIONNUM"))
            contactivity_set.setWhere(contactivity_sqf.format())
            contactivity_set.reset()

            conactivity_list = None
            if not contactivity_set.isEmpty():
                conactivity_list = create_comma_delimited(contactivity_set, "TMG_CONACTIVITY", 1000)
                erData.setCurrentData("TMG_CONTRACTACTIVITYLIST", conactivity_list)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Set TMG_CONTRACTACTIVITYLIST = '" + str(conactivity_list) + "'")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_CONTACTIVITY set is empty, no activity list to build")

        finally:
            if contract_status_set is not None:
                contract_status_set.close()
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Closed contract_status_set")
            if contactivity_set is not None:
                contactivity_set.close()
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Closed contactivity_set")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Channel '" + str(pub_channel_name) + "' is not TMG_PC_MXCONTRACTPURCH - skipping")

except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_CONTRACTXMIT_CONTRACT_USEREXIT",
    "description": "Populate TMG_STATUSHISTORY and TMG_CONTRACTACTIVITYLIST for outbound contract transactions",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
