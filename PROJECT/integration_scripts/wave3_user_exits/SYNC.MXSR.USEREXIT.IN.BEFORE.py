# ==============================================================================
# SCRIPT:          TMG_SERVICES_SR_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          SR (Enterprise Channel UserExit)
# DESCRIPTION:     Service request user exit - load COMMLOG template for
#                  corresponding TEMPLATEID when importing SR. If the
#                  COMMLOG.TEMPLATEID field is populated, create the COMMLOG
#                  record via CommTemplate.sendMessage(). Handles status-based
#                  field protection for NEW/OPEN/ORR/CLOSED SRs.
#
# CONVERTED FROM:  tmg.iface.app.sr.TMG_Services_SRUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20240316   X2CJCOUR   Initial creation.
# 20240125   X2CJCOUR   Update to fix action ADD not allowed on COMMLOG object.
# 20241016   X2CJCOUR   NuclearN Cap Screening Service Additions.
# 20250507   X2CJCOUR   MX841 - ORG1 NucLearn CAP 2.0 (PI0), MX-949 - SR Service
#                        - Update Additional MBOs and Fields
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
from psdi.server import MXServer
from psdi.util import MXApplicationException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SERVICES_SR_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn with irData AND erData).
# Extends ScriptUserExit pattern.
# Implicit variables available:
#   irData    - StructureData for the inbound record
#   erData    - StructureData for error/external record data
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

irData.breakData()

# Retrieve SR information from XML message
ticket_id = irData.getCurrentData("TICKETID")
site_id = irData.getCurrentData("SITEID")

if logger.isDebugEnabled():
    logger.debug(class_name + ": TICKETID = " + str(ticket_id))
    logger.debug(class_name + ": SITEID = " + str(site_id))

ct_mbo_set = None
sr_set = None

try:
    sr_set = MXServer.getMXServer().getMboSet("SR", userInfo)
    sr_set.setWhere("ticketid = '" + str(ticket_id) + "' and siteid = '" + str(site_id) + "'")
    sr_set.reset()

    if not sr_set.isEmpty():
        sr = sr_set.moveFirst()
        sr_status = sr.getString("STATUS")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": SR STATUS = " + str(sr_status))

        if sr_status == "NEW" or sr_status == "OPEN" or sr_status == "ORR" or sr_status == "CLOSED":

            # Allow updates to SR only when STATUS equals NEW or OPEN
            if sr_status == "NEW" or sr_status == "OPEN":
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": STATUS is " + str(sr_status) + ", checking field protection")

                # Remove fields that are already populated in Maximo
                if not sr.getString("INTERNALPRIORITY").isEmpty():
                    irData.removeFromCurrentData("INTERNALPRIORITY")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Removed INTERNALPRIORITY (already populated)")

                if not sr.getString("TMG_CRTYPE").isEmpty():
                    irData.removeFromCurrentData("TMG_CRTYPE")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Removed TMG_CRTYPE (already populated)")

                if not sr.getString("TMG_RESPMGR").isEmpty():
                    irData.removeFromCurrentData("TMG_RESPMGR")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Removed TMG_RESPMGR (already populated)")

                if not sr.getString("REPORTEDPRIORITY").isEmpty():
                    irData.removeFromCurrentData("REPORTEDPRIORITY")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Removed REPORTEDPRIORITY (already populated)")

            # Create COMMLOG for SR in Maximo using COMMLOG record in XML
            curr_template_id = ""
            comm_log = irData.getChildrenData("COMMLOG")

            if logger.isDebugEnabled():
                logger.debug(class_name + ": COMMLOG children count = " + str(comm_log.size()))

            # Retrieve first COMMLOG child record
            if comm_log.size() > 0:
                irData.setAsCurrent(comm_log, 0)

                if not irData.isCurrentDataNull("TEMPLATEID"):
                    curr_template_id = irData.getCurrentData("TEMPLATEID")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": COMMLOG TEMPLATEID = " + str(curr_template_id))
                    # Remove COMMLOG node from xml as no longer needed
                    irData.removeCurrentData()
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Removed COMMLOG child from XML")

            if curr_template_id != "":
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Creating COMMLOG record for TEMPLATEID = " + str(curr_template_id))

                # Create COMMLOG record for passed SR.TICKETID
                try:
                    where_clause = "TEMPLATEID='" + str(curr_template_id) + "'"
                    ct_mbo_set = sr.getMboSet("$commtemp", "COMMTEMPLATE", where_clause)
                    ct_mbo_set.setQbeExactMatch("true")
                    ct_mbo_set.reset()

                    if not ct_mbo_set.isEmpty():
                        ct_mbo = ct_mbo_set.getMbo(0)
                        ct_mbo.sendMessage(sr, sr)
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": CommTemplate.sendMessage() executed successfully")
                    else:
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": COMMTEMPLATE not found for TEMPLATEID = " + str(curr_template_id))
                finally:
                    if ct_mbo_set is not None:
                        ct_mbo_set.close()
                        if logger.isDebugEnabled():
                            logger.debug(class_name + ": Closed ct_mbo_set")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": No TEMPLATEID found, skipping COMMLOG creation")

            irData.setParentAsCurrent()

            if logger.isDebugEnabled():
                logger.debug(class_name + ": setParentAsCurrent() completed")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": SR STATUS '" + str(sr_status) + "' not in allowed list, throwing SKIP_TRANSACTION")
            raise MXApplicationException("iface", "SKIP_TRANSACTION")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": SR not found for TICKETID=" + str(ticket_id) + " SITEID=" + str(site_id))

finally:
    if sr_set is not None:
        sr_set.close()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Closed sr_set")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SERVICES_SR_USEREXIT",
    "description": "SR user exit - load COMMLOG template for TEMPLATEID on SR import with status-based field protection",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
