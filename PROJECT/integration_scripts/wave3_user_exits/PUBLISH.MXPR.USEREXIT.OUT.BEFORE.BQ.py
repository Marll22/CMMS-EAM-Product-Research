# ==============================================================================
# SCRIPT:          TMG_BUYERQUEST_PR_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          PR (Publish Channel UserExit)
# DESCRIPTION:     Set cool security token and BuyerQuest properties in
#                  outbound PR message. Retrieves cached token from
#                  tmg_coolsecurity_util and populates TMG_COOLSECTOKEN,
#                  TMG_MKTPLCSHRDSECRET, TMG_MKTPLCSUPPSETUPURL,
#                  TMG_MKTPLCAPGPOOMURL, TMG_MKTPLCPAYLOADURL, and
#                  TMG_MKTPLCREDIRECTURL.
#
# CONVERTED FROM:  tmg.iface.app.pr.TMG_BuyerQuest_PRUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20210201   X2GPARAS   PPM 41413 - EF: MIF: Purchase Requisitions: TEAMS to
#                        ES Maximo, ES Maximo to TEAMS (EF_INT_232, EF_INT_233)
# 20210222   X2GPARAS   PPM 41413 - Added logic related to Buyerquest properties
# 20210305   X2GPARAS   PPM 43906 - Added logic related to new Buyerquest urls
# 20210401   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders:
#                        ES Maximo to BuyerQuest (EF_INT_698, EF_INT_790)
# 20210405   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders:
#                        ES Maximo to BuyerQuest (EF_INT_698, EF_INT_790)
# 20210520   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders:
#                        ES Maximo to BuyerQuest (EF_INT_698, EF_INT_790)
# 20210617   X2GPARAS   PPM 43906: EF: MIF: Purchase Requisitions, Work Orders:
#                        ES Maximo to BuyerQuest (EF_INT_698, EF_INT_790)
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
class_name = "TMG_BUYERQUEST_PR_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData    - StructureData for the external (outbound) record
#   irData    - StructureData for the internal record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

try:
    erData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": erData.breakData() completed")
        logger.debug(class_name + ": PRNUM = '" + str(erData.getCurrentData("PRNUM")) + "'")
        logger.debug(class_name + ": SITEID = '" + str(erData.getCurrentData("SITEID")) + "'")

    try:
        # --- Get CoolSecurity Token ---
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Retrieving cached CoolSecurity token for BuyerQuest")

        token = get_cached_token_for_buyerquest()
        erData.setCurrentData("TMG_COOLSECTOKEN", token)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Set TMG_COOLSECTOKEN (length=" + str(len(str(token)) if token else 0) + ")")

        # --- Get BuyerQuest Properties ---
        mx_server = MXServer.getMXServer()

        sharedsecret = mx_server.getProperty("tmg_mxe.int.buyerquest.sharedsecret")
        suppliersetupurl = mx_server.getProperty("tmg_mxe.int.buyerquest.suppliersetupurl")
        apigeepoomurl = mx_server.getProperty("tmg_mxe.int.buyerquest.apigeepoomurl")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": tmg_mxe.int.buyerquest.sharedsecret = '" + str(sharedsecret) + "'")
            logger.debug(class_name + ": tmg_mxe.int.buyerquest.suppliersetupurl = '" + str(suppliersetupurl) + "'")
            logger.debug(class_name + ": tmg_mxe.int.buyerquest.apigeepoomurl = '" + str(apigeepoomurl) + "'")

        erData.setCurrentData("TMG_MKTPLCSHRDSECRET", sharedsecret)
        erData.setCurrentData("TMG_MKTPLCSUPPSETUPURL", suppliersetupurl)
        erData.setCurrentData("TMG_MKTPLCAPGPOOMURL", apigeepoomurl)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Set TMG_MKTPLCSHRDSECRET, TMG_MKTPLCSUPPSETUPURL, TMG_MKTPLCAPGPOOMURL")

        # --- Build Payload URL ---
        env_name = mx_server.getProperty("tmg_mxe.env.name")
        payloadurl = None

        if logger.isDebugEnabled():
            logger.debug(class_name + ": tmg_mxe.env.name = '" + str(env_name) + "'")

        if env_name is not None and len(env_name) > 0:
            payloadurl = "https://maximo-" + str(env_name) + "-mif.example.com/meaweb/es/TMG_APG_BuyerQuest/TMG_ES_MXPR_BQ"
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Built payloadurl = '" + str(payloadurl) + "'")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": tmg_mxe.env.name is null or empty - payloadurl not built")

        erData.setCurrentData("TMG_MKTPLCPAYLOADURL", payloadurl)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Set TMG_MKTPLCPAYLOADURL = '" + str(payloadurl) + "'")

        # --- Build Redirect URL ---
        host = mx_server.getProperty("mxe.hostname")
        redirecturl = None

        if logger.isDebugEnabled():
            logger.debug(class_name + ": mxe.hostname = '" + str(host) + "'")

        if host is not None and len(host) > 0:
            mktplc_app = erData.getCurrentData("TMG_MKTPLCAPP")
            pr_id = erData.getCurrentDataAsLong("PRID")
            redirecturl = "https://" + str(host) + "/maximo/ui/maximo.jsp?event=loadapp&value=" + str(mktplc_app) + "&additionalevent=useqbe&additionaleventvalue=prid=" + str(pr_id) + "&forcereload=true"
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Built redirecturl = '" + str(redirecturl) + "'")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": mxe.hostname is null or empty - redirecturl not built")

        erData.setCurrentData("TMG_MKTPLCREDIRECTURL", redirecturl)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Set TMG_MKTPLCREDIRECTURL = '" + str(redirecturl) + "'")

    except MXApplicationException:
        raise
    except Exception, e:
        logger.error(class_name + ": " + str(e))
        param = [str(e)]
        raise MXApplicationException("iface", "tmg_buyerquestError", param)

except MXApplicationException:
    raise
except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_BUYERQUEST_PR_USEREXIT",
    "description": "Set CoolSecurity token and BuyerQuest properties in outbound PR message",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
