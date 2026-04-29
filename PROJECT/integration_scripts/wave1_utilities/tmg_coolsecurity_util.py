# *****************************************************************************
#
#  SCRIPT:          TMG_COOLSECURITY_UTIL
#  LP:              N/A (Utility module - imported by other scripts)
#  OBJECT:          N/A (Utility module)
#  DESCRIPTION:     CoolSecurity token utility module for Maximo integrations.
#                   Provides:
#                   1) Token authentication via CoolSecurity REST service
#                   2) Cached token retrieval for Maximo (3.5-hour expiry)
#                   3) Cached token retrieval for BuyerQuest (3.5-hour expiry)
#                   4) Direct token acquisition from CoolSecurity REST service
#                   5) SID extraction from CoolSecurity tokens for validation
#
#  CONVERTED FROM:  tmg.iface.util.TMG_CoolSecurityUtil
#
#  ORIGINAL HISTORY:
#  CHG DATE  DEV NTID  DESCRIPTION
#  --------  --------  ---------------------------------------------------------
#  20230509  x2schoud  B-37516: Created
#  20230613  x2schoud  B-25862: Added a method to get cached CoolSecurity token
#                      for Maximo.
#  20230719  x2akatuk  B-25862: Modified the CoolSecurity methods.
#  20230726  x2akatuk  B-43746: Updated get token system property.
#  20230726  x2akatuk  B-43746: Created methods to get coolSecToken with SOAP
#                               service and added cachedtoken methods for
#                               BuyerQuest.
#  20231022  x2akatuk  B-47011: Remove references to SOAP CoolSecurity services.
#  20240405  x2gparas  B-47011: B-61551: Refactor CoolSecurity token
#                               validation logic.
#
#  CONVERSION HISTORY:
#  CHG DATE  DEV NTID  DESCRIPTION
#  --------  --------  ---------------------------------------------------------
#  20260226  SPIDERMAN Converted from Java to Jython utility module for MAS 9.
#
#  PWC REVIEW: Pending
#
# *****************************************************************************

from java.io import DataOutputStream
from java.io import IOException
from java.net import HttpURLConnection
from java.net import URL
from java.util import ArrayList
from java.util import Date
from javax.net.ssl import HttpsURLConnection

from com.ibm.json.java import JSON
from com.ibm.json.java import JSONObject

from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util import MXApplicationException

from tmg_iface_util import create_trust_all_ssl_socket_factory

# ---------------------------------------------------------------------------
# Module-level logger and class name for enter/exit logging
# ---------------------------------------------------------------------------
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_COOLSECURITY_UTIL"

# ---------------------------------------------------------------------------
# Module-level cached token state (replaces Java static fields)
# Token expiry interval: 12600000 ms = 3.5 hours
# ---------------------------------------------------------------------------
TOKEN_EXPIRY_MS = 12600000

cachedTokenForMX = None
cachedRefreshDateForMX = None
cachedTokenForBuyerQuest = None
cachedRefreshDateForBuyerQuest = None


def authenticate_token(http_request, http_response):
    # Authenticates the CoolSecurity token sent in the HTTP request header.
    # Calls CoolSecurity REST service to get the SID of the token. If the SID
    # matches the SID stored in the Maximo System Properties, the transaction
    # is authorized. Otherwise it is rejected.
    #
    # Args:
    #   http_request  - HttpServletRequest with directtoken header
    #   http_response - HttpServletResponse for sending error responses
    #
    # Returns:
    #   boolean - True if SID is authorized, False otherwise
    #
    # Raises:
    #   IOException - if communication with CoolSecurity service fails

    method_name = "authenticate_token"
    if logger.isDebugEnabled():
        logger.debug("Entering %s.%s()" % (class_name, method_name))

    sid_authorized = False
    validate_token_url = MXServer.getMXServer().getProperty(
        "tmg_mxe.int.coolsec.url.validatetoken")

    if logger.isDebugEnabled():
        logger.debug("%s.%s() Validate Token URL: %s"
                     % (class_name, method_name, str(validate_token_url)))

    cool_sec_token = http_request.getHeader("directtoken")
    sid = None
    user_id = None
    token_list = ArrayList()

    if cool_sec_token is not None and len(cool_sec_token) > 0:
        if validate_token_url is not None and len(validate_token_url) > 0:
            try:
                # If the token is present in the request and service URL
                # exists in Maximo system property, then call CoolSecurity
                # service.
                token_list = _get_sid_from_coolsec_token(
                    validate_token_url, cool_sec_token, http_response)

                if not token_list.isEmpty() and token_list.size() > 0:
                    sid = token_list.get(0)
                    user_id = token_list.get(1).toLowerCase()

            except IOException, e:
                logger.error(
                    "Could not authenticate the transaction. Failed to "
                    "validate the CoolSecurity token provided by the "
                    "transaction. Response returned by CoolSecurity "
                    "Service: \n(" + e.getMessage() + ")")
                http_response.sendError(
                    500,
                    "Could not authenticate the transaction. Failed to "
                    "validate the CoolSecurity token provided by the "
                    "transaction. Response returned by CoolSecurity "
                    "Service: \n\\(" + e.getMessage() + "\\)")
                if logger.isDebugEnabled():
                    logger.debug("Leaving %s.%s()" % (class_name, method_name))
                return sid_authorized

            # If SID is retrieved successfully from service, then check
            # whether it matches with the SID stored in Maximo system
            # property. If SID matches with Maximo SID value, then
            # authorize the SID. Otherwise create exception(s).
            if sid is not None:
                sid_prop_name = "tmg_mxe.int.coolsec.sid." + user_id
                sid_prop_value = MXServer.getMXServer().getProperty(sid_prop_name)

                if sid_prop_value is not None and sid_prop_value != "":
                    if sid_prop_value == sid:
                        sid_authorized = True
                else:
                    logger.error(
                        "The System Property '%s' does not exist or does "
                        "not have any value." % sid_prop_name)

                if not sid_authorized:
                    logger.error(
                        "Could not authenticate the transaction. SID of "
                        "the CoolSecurity token provided by the transaction "
                        "is not recognized by Maximo. SID is: '%s'" % sid)
                    http_response.sendError(
                        500,
                        "Could not authenticate the transaction. SID of "
                        "the CoolSecurity token provided by the transaction "
                        "is not recognized by Maximo.")
                else:
                    if logger.isDebugEnabled():
                        logger.debug("%s.%s() Transaction has been authenticated."
                                     % (class_name, method_name))
            else:
                logger.error(
                    "Could not authenticate the transaction. Could not "
                    "retrieve SID of the CoolSecurity token. SID is null.")
                http_response.sendError(
                    500,
                    "Could not authenticate the transaction. Could not "
                    "retrieve SID of the CoolSecurity token.")
        else:
            logger.error(
                "Could not authenticate the transaction. The System Property "
                "'tmg_mxe.int.coolsec.url.validatetoken' does not exist or "
                "does not have any value.")
            http_response.sendError(
                500,
                "Could not authenticate the transaction. Ask Maximo "
                "Administrator to check whether the System Property which "
                "stores CoolSecurity validate token URL, is set up correctly "
                "in Maximo.")
    else:
        logger.error(
            "Could not authenticate the transaction. The CoolSecurity token "
            "is missing from the transaction.")
        http_response.sendError(
            500,
            "Could not authenticate the transaction. The CoolSecurity token "
            "is missing from the transaction.")

    if logger.isDebugEnabled():
        logger.debug("Leaving %s.%s()" % (class_name, method_name))
    return sid_authorized


def get_cached_token_for_maximo():
    # Calls the CoolSecurity REST service using credentials stored in Maximo
    # System Properties and returns a cached CoolSecurity token for Maximo.
    # Token is refreshed if older than 3.5 hours (12600000 ms).
    #
    # Returns:
    #   String - CoolSecurity token for Maximo
    #
    # Raises:
    #   MXApplicationException - if token retrieval fails

    global cachedTokenForMX, cachedRefreshDateForMX

    method_name = "get_cached_token_for_maximo"
    if logger.isDebugEnabled():
        logger.debug("Entering %s.%s()" % (class_name, method_name))

    current_time = MXServer.getMXServer().getDate()

    if cachedRefreshDateForMX is None:
        cachedRefreshDateForMX = current_time

    if logger.isDebugEnabled():
        logger.debug(
            "%s.%s() The CoolSecurity token for Maximo was last cached on "
            "(Date/Time): %s" % (class_name, method_name,
                                 cachedRefreshDateForMX.toString()))

    time_interval = current_time.getTime() - cachedRefreshDateForMX.getTime()

    if logger.isDebugEnabled():
        logger.debug(
            "%s.%s() Time elapsed since last token refresh for Maximo "
            "(milliseconds): %s" % (class_name, method_name, str(time_interval)))

    if cachedTokenForMX is None or time_interval > TOKEN_EXPIRY_MS:
        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() The cached CoolSecurity token for Maximo has expired. "
                "Getting a new token and caching it."
                % (class_name, method_name))

        # Call CoolSecurity webservice and get the token
        cachedTokenForMX = get_token("maximo")

        cachedRefreshDateForMX = MXServer.getMXServer().getDate()
        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() The new CoolSecurity Token for Maximo was cached on "
                "(Date/Time): %s" % (class_name, method_name,
                                     cachedRefreshDateForMX.toString()))
    else:
        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() The cached CoolSecurity token for Maximo is still "
                "valid. Using the cached CoolSecurity token."
                % (class_name, method_name))

    if logger.isDebugEnabled():
        logger.debug("Leaving %s.%s()" % (class_name, method_name))
    return cachedTokenForMX


def get_cached_token_for_buyerquest():
    # Calls the CoolSecurity REST service using credentials stored in Maximo
    # System Properties and returns a cached CoolSecurity token for BuyerQuest.
    # Token is refreshed if older than 3.5 hours (12600000 ms).
    #
    # Returns:
    #   String - CoolSecurity token for BuyerQuest
    #
    # Raises:
    #   MXApplicationException - if token retrieval fails

    global cachedTokenForBuyerQuest, cachedRefreshDateForBuyerQuest

    method_name = "get_cached_token_for_buyerquest"
    if logger.isDebugEnabled():
        logger.debug("Entering %s.%s()" % (class_name, method_name))

    current_time = MXServer.getMXServer().getDate()

    if cachedRefreshDateForBuyerQuest is None:
        cachedRefreshDateForBuyerQuest = current_time

    if logger.isDebugEnabled():
        logger.debug(
            "%s.%s() The CoolSecurity token for BuyerQuest was last cached on "
            "(Date/Time): %s" % (class_name, method_name,
                                 cachedRefreshDateForBuyerQuest.toString()))

    time_interval = current_time.getTime() - cachedRefreshDateForBuyerQuest.getTime()

    if logger.isDebugEnabled():
        logger.debug(
            "%s.%s() Time elapsed since last token refresh for BuyerQuest "
            "(milliseconds): %s" % (class_name, method_name, str(time_interval)))

    if cachedTokenForBuyerQuest is None or time_interval > TOKEN_EXPIRY_MS:
        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() The cached CoolSecurity token for BuyerQuest has "
                "expired. Getting a new token and caching it."
                % (class_name, method_name))

        # Call CoolSecurity webservice and get the token
        cachedTokenForBuyerQuest = get_token("buyerquest")

        cachedRefreshDateForBuyerQuest = MXServer.getMXServer().getDate()
        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() The new CoolSecurity Token for BuyerQuest was cached "
                "on (Date/Time): %s" % (class_name, method_name,
                                        cachedRefreshDateForBuyerQuest.toString()))
    else:
        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() The cached CoolSecurity token for BuyerQuest is still "
                "valid. Using the cached CoolSecurity token."
                % (class_name, method_name))

    if logger.isDebugEnabled():
        logger.debug("Leaving %s.%s()" % (class_name, method_name))
    return cachedTokenForBuyerQuest


def get_token(entity):
    # Calls the CoolSecurity REST service using credentials stored in Maximo
    # System Properties and returns a new CoolSecurity token.
    #
    # Args:
    #   entity - credential entity name ("maximo" or "buyerquest")
    #            Used to look up system properties:
    #            tmg_mxe.int.coolsec.creds.{entity}.user
    #            tmg_mxe.int.coolsec.creds.{entity}.pass
    #
    # Returns:
    #   String - CoolSecurity token from the "data" field of the response
    #
    # Raises:
    #   MXApplicationException - if credentials missing, URL missing, or
    #                            service returns non-200 response

    method_name = "get_token"
    if logger.isDebugEnabled():
        logger.debug("Entering %s.%s() entity=%s" % (class_name, method_name, str(entity)))

    user_id = None
    password = None
    get_token_url = None
    token = None
    verify_ssl_cert = None
    response_code = 0
    message = None
    conn = None
    query_obj = None
    query_obj_for_log = None
    response_obj = None
    response_obj_for_log = None

    try:
        mx_server = MXServer.getMXServer()
        user_id = mx_server.getProperty("tmg_mxe.int.coolsec.creds." + entity + ".user")
        password = mx_server.getProperty("tmg_mxe.int.coolsec.creds." + entity + ".pass")
        get_token_url = mx_server.getProperty("tmg_mxe.int.coolsec.url.gettoken")

        if user_id is not None and len(user_id) > 0:
            if password is not None and len(password) > 0:
                if get_token_url is not None and len(get_token_url) > 0:
                    # Prepare the query object and call CoolSecurity REST
                    # service.
                    url = URL(get_token_url)
                    conn = url.openConnection()

                    # Set up the SSL context to trust all certificates
                    verify_ssl_cert = MXServer.getMXServer().getProperty(
                        "tmg_mxe.int.externalservices.verifysslcert")
                    if verify_ssl_cert is not None \
                            and verify_ssl_cert.equalsIgnoreCase("0"):
                        conn.setSSLSocketFactory(
                            create_trust_all_ssl_socket_factory())

                    conn.setRequestMethod("POST")
                    conn.setRequestProperty("Accept", "application/json")
                    conn.setRequestProperty("Content-Type", "application/json")
                    conn.setDoOutput(True)

                    query_obj = JSONObject()
                    query_obj.put("userId", user_id)
                    query_obj.put("password", password)
                    query_obj.put("namespace", "CoolSecurity:CSAppAuth")
                    query_obj.put("authType", 7)
                    query_obj.put("returnTokenType", "CoolSecurity")
                    post_data = query_obj.serialize(True)

                    if logger.isDebugEnabled():
                        query_obj_for_log = JSONObject()
                        query_obj_for_log.put("userId", user_id)
                        query_obj_for_log.put("password", "********")
                        query_obj_for_log.put("namespace", "CoolSecurity:CSAppAuth")
                        query_obj_for_log.put("authType", 7)
                        query_obj_for_log.put("returnTokenType", "CoolSecurity")
                        logger.debug(
                            "%s.%s() CoolSecurity Get Token Request: \n%s"
                            % (class_name, method_name,
                               query_obj_for_log.serialize(True)))

                    wr = DataOutputStream(conn.getOutputStream())
                    wr.writeBytes(post_data)
                    wr.flush()
                    wr.close()

                    response_code = conn.getResponseCode()

                    response_obj = JSON.parse(conn.getInputStream())

                    if response_obj is not None:
                        message = response_obj.get("message")
                        token = response_obj.get("data")

                        if logger.isDebugEnabled():
                            response_obj_for_log = response_obj.clone()
                            response_obj_for_log.remove("data")
                            response_obj_for_log.put("data",
                                                     "****COOLSECURITY_TOKEN****")
                            logger.debug(
                                "%s.%s() CoolSecurity Get Token Response: \n%s"
                                % (class_name, method_name,
                                   response_obj_for_log.serialize(True)))

                    # If response from the service is not 200, then create
                    # exception.
                    if response_code != 200:
                        if message is not None:
                            logger.error(
                                "Could not get the CoolSecurity Token. "
                                "Response returned by CoolSecurity Service ("
                                + str(response_code) + ": " + message + ")")
                            raise MXApplicationException(
                                "CoolSecurity",
                                "Could not get the CoolSecurity Token. "
                                "Response returned by CoolSecurity Service ("
                                + str(response_code) + ": " + message + ")")
                        logger.error(
                            "Could not get the CoolSecurity Token. "
                            "Response returned by CoolSecurity Service ("
                            + str(response_code) + ": "
                            + conn.getResponseMessage() + ")")
                        raise MXApplicationException(
                            "CoolSecurity",
                            "Could not get the CoolSecurity Token. "
                            "Response returned by CoolSecurity Service ("
                            + str(response_code) + ": "
                            + conn.getResponseMessage() + ")")

                    if conn is not None:
                        conn.disconnect()

                else:
                    logger.error(
                        "Could not get the CoolSecurity Token. The System "
                        "Property 'tmg_mxe.int.coolsec.url' does not exist "
                        "or does not have any value.")
                    raise MXApplicationException(
                        "CoolSecurity",
                        "Could not get the CoolSecurity Token. The System "
                        "Property 'tmg_mxe.int.coolsec.url' does not exist "
                        "or does not have any value.")
            else:
                logger.error(
                    "Could not get the CoolSecurity Token. The System "
                    "Property 'tmg_mxe.int.coolsec.creds." + entity
                    + ".pass' does not exist or does not have any value.")
                raise MXApplicationException(
                    "CoolSecurity",
                    "Could not get the CoolSecurity Token. The System "
                    "Property 'tmg_mxe.int.coolsec.creds." + entity
                    + ".pass' does not exist or does not have any value.")
        else:
            logger.error(
                "Could not get the CoolSecurity Token. The System "
                "Property 'tmg_mxe.int.coolsec.creds." + entity
                + ".user' does not exist or does not have any value.")
            raise MXApplicationException(
                "CoolSecurity",
                "Could not get the CoolSecurity Token. The System "
                "Property 'tmg_mxe.int.coolsec.creds." + entity
                + ".user' does not exist or does not have any value.")

    except IOException, e:
        if message is not None:
            logger.error(
                "Could not get the CoolSecurity Token. Response returned by "
                "CoolSecurity Service (" + str(response_code) + ": "
                + message + ")", e)
            raise MXApplicationException(
                "CoolSecurity",
                "Could not get the CoolSecurity Token. Response returned by "
                "CoolSecurity Service (" + str(response_code) + ": "
                + message + ")")
        logger.error(
            "Could not get the CoolSecurity Token. Response returned by "
            "CoolSecurity Service (" + str(response_code) + ": "
            + e.getMessage() + ")", e)
        raise MXApplicationException(
            "CoolSecurity",
            "Could not get the CoolSecurity Token. Response returned by "
            "CoolSecurity Service (" + str(response_code) + ": "
            + e.getMessage() + ")")

    finally:
        if query_obj is not None:
            query_obj.clear()
        if query_obj_for_log is not None:
            query_obj_for_log.clear()
        if response_obj is not None:
            response_obj.clear()
        if response_obj_for_log is not None:
            response_obj_for_log.clear()

    if logger.isDebugEnabled():
        logger.debug("Leaving %s.%s()" % (class_name, method_name))
    return token


def _get_sid_from_coolsec_token(validate_token_url, cool_sec_token, http_response):
    # Calls the CoolSecurity REST service to get the SID and UserId
    # of the token. Private helper function (prefixed with underscore).
    #
    # Args:
    #   validate_token_url - CoolSecurity validate token REST endpoint URL
    #   cool_sec_token     - CoolSecurity token to validate
    #   http_response      - HttpServletResponse for sending error responses
    #
    # Returns:
    #   ArrayList of [sid, userid] - empty list if validation fails
    #
    # Raises:
    #   IOException - if communication with CoolSecurity service fails

    method_name = "_get_sid_from_coolsec_token"
    if logger.isDebugEnabled():
        logger.debug("Entering %s.%s()" % (class_name, method_name))

    sid = None
    userid = None
    query_obj = None
    query_obj_for_log = None
    token_list = ArrayList()

    # Prepare the query object and call CoolSecurity REST service.
    try:
        url = URL(validate_token_url)
        conn = url.openConnection()
        conn.setRequestMethod("POST")
        conn.setRequestProperty("Accept", "application/json")
        conn.setRequestProperty("Content-Type", "application/json")
        conn.setDoOutput(True)
        conn.setRequestProperty("Authorization", "Bearer " + cool_sec_token)

        query_obj = JSONObject()
        query_obj.put("securityToken", cool_sec_token)
        post_data = query_obj.serialize(True)

        if logger.isDebugEnabled():
            query_obj_for_log = JSONObject()
            query_obj_for_log.put("securityToken", "****COOLSECURITY_TOKEN****")
            logger.debug(
                "%s.%s() CoolSecurity Validate Token Request: \n%s"
                % (class_name, method_name, query_obj_for_log.serialize(True)))

        wr = DataOutputStream(conn.getOutputStream())
        wr.writeBytes(post_data)
        wr.flush()
        wr.close()

        response_code = conn.getResponseCode()

        # If response from the service is not 200, then create exception.
        if response_code != 200:
            logger.error(
                "Could not authenticate the transaction. Failed to validate "
                "the CoolSecurity token provided by the transaction. Response "
                "returned by CoolSecurity Service ("
                + str(response_code) + ": " + conn.getResponseMessage() + ")")
            http_response.sendError(
                response_code,
                "Could not authenticate the transaction. Failed to validate "
                "the CoolSecurity token provided by the transaction. Response "
                "returned by CoolSecurity Service - "
                + str(response_code) + ": " + conn.getResponseMessage())
            if logger.isDebugEnabled():
                logger.debug("Leaving %s.%s()" % (class_name, method_name))
            return token_list

        # Retrieve SID from the service response.
        response_obj = JSON.parse(conn.getInputStream())

        if logger.isDebugEnabled():
            logger.debug(
                "%s.%s() CoolSecurity Validate Token Response: \n%s"
                % (class_name, method_name, response_obj.serialize(True)))

        json_data = response_obj.get("data")
        sid = json_data.get("sid")
        userid = json_data.get("userId")
        token_list.add(sid)
        token_list.add(userid)

        if conn is not None:
            conn.disconnect()

    finally:
        if query_obj is not None:
            query_obj.clear()
        if query_obj_for_log is not None:
            query_obj_for_log.clear()

    if logger.isDebugEnabled():
        logger.debug("Leaving %s.%s()" % (class_name, method_name))
    return token_list
