# ==============================================================================
# SCRIPT:          TMG_BUYERQUEST_WORKORDER_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          WORKORDER (Enterprise Channel UserExit)
# DESCRIPTION:     Set cool security token and BuyerQuest properties in
#                  outbound WO message. Identical logic to
#                  TMG_BuyerQuest_PRUserExit but for WORKORDER (uses WONUM
#                  instead of PRNUM, WORKORDERID instead of PRID,
#                  TMG_ES_MXWORKORDER_BQ instead of TMG_ES_MXPR_BQ).
#
# CONVERTED FROM:  tmg.iface.app.workorder.TMG_BuyerQuest_WorkorderUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20210310   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders:
#                        ES Maximo to BuyerQuest (EF_INT_698, EF_INT_790)
# 20210401   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders
# 20210405   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders
# 20210520   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders
# 20210617   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders
# 20230509   X2SCHOUD   B-37516: Modified the reference to getToken() method.
# 20230727   X2AKATUK   B-43746: Updated method to get cool security token.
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
from wave1_utilities.tmg_coolsecurity_util import get_cached_token_for_buyerquest

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_BUYERQUEST_WORKORDER_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available:
#   irData    - StructureData for the outbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

irData.breakData()

try:
    wonum = irData.getCurrentData("WONUM")
    siteid = irData.getCurrentData("SITEID")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": WONUM = " + str(wonum))
        logger.debug(class_name + ": SITEID = " + str(siteid))

    # Get CoolSecurity token for BuyerQuest
    token = get_cached_token_for_buyerquest()
    irData.setCurrentData("TMG_COOLSECTOKEN", token)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_COOLSECTOKEN set (token masked)")

    # Get BuyerQuest properties from MXServer
    mx_server = MXServer.getMXServer()

    sharedsecret = mx_server.getProperty("tmg_mxe.int.buyerquest.sharedsecret")
    suppliersetupurl = mx_server.getProperty("tmg_mxe.int.buyerquest.suppliersetupurl")
    apigeepoomurl = mx_server.getProperty("tmg_mxe.int.buyerquest.apigeepoomurl")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": sharedsecret = " + str(sharedsecret))
        logger.debug(class_name + ": suppliersetupurl = " + str(suppliersetupurl))
        logger.debug(class_name + ": apigeepoomurl = " + str(apigeepoomurl))

    irData.setCurrentData("TMG_MKTPLCSHRDSECRET", sharedsecret)
    irData.setCurrentData("TMG_MKTPLCSUPPSETUPURL", suppliersetupurl)
    irData.setCurrentData("TMG_MKTPLCAPGPOOMURL", apigeepoomurl)

    # Build payload URL
    env_name = mx_server.getProperty("tmg_mxe.env.name")
    payloadurl = None

    if env_name is not None and len(env_name) > 0:
        payloadurl = "https://maximo-" + env_name \
            + "-mif.example.com/meaweb/es/TMG_APG_BuyerQuest/TMG_ES_MXWORKORDER_BQ"

    if logger.isDebugEnabled():
        logger.debug(class_name + ": env_name = " + str(env_name))
        logger.debug(class_name + ": payloadurl = " + str(payloadurl))

    irData.setCurrentData("TMG_MKTPLCPAYLOADURL", payloadurl)

    # Build redirect URL
    host = mx_server.getProperty("mxe.hostname")
    redirecturl = None

    if host is not None and len(host) > 0:
        redirecturl = "https://" + host + "/maximo/ui/maximo.jsp?event=loadapp&value=" \
            + str(irData.getCurrentData("TMG_MKTPLCAPP")) \
            + "&additionalevent=useqbe&additionaleventvalue=workorderid=" \
            + str(irData.getCurrentDataAsLong("WORKORDERID")) + "&forcereload=true"

    if logger.isDebugEnabled():
        logger.debug(class_name + ": host = " + str(host))
        logger.debug(class_name + ": redirecturl = " + str(redirecturl))

    irData.setCurrentData("TMG_MKTPLCREDIRECTURL", redirecturl)

except Exception, e:
    logger.error(class_name + ": " + str(e))
    param = [str(e)]
    raise MXApplicationException("iface", "tmg_buyerquestError", param)

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_BUYERQUEST_WORKORDER_USEREXIT",
    "description": "Set CoolSecurity token and BuyerQuest properties in outbound WO message",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
