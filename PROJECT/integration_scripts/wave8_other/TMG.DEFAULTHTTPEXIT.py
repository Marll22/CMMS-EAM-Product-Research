# ==============================================================================
# SCRIPT:          TMG.DEFAULTHTTPEXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          HTTP Router Exit (Outbound HTTP)
# DESCRIPTION:     Custom HTTP exit that adds CoolSecurity token, Apigee API key,
#                  target environment, and correlation ID to outbound HTTP headers.
#                  Also extends response processing to log detailed error info
#                  for non-2xx responses.
#
# CONVERTED FROM:  tmg.iface.router.TMG_DefaultHttpExit
#
# ORIGINAL HISTORY:
# CHG DATE  DEV NTID        DESCRIPTION
# --------  --------        -----------------------------------------------
# 20080812  Shyla Vellal    New Created
# 20100211  Satya/Ranajit   Removed Hard-coded properties file path
# 20100222  Shyla Vellal    TR 016045 fix
# 20100224  Doug Kingsley   Additional changes for TR016045
# 20151023  X2SCHOUD        ALM4141: Fix the exception handling.
# 20160201  X2SCHOUD        ALM4141: Fixed a bug.
# 20171114  X2SCHOUD        PPM32742: Moved the properties from property
#                           files to the Maximo System Properties app.
# 20200207  X2SCHOUD        Added the other header info along with the Cool
#                           Security token. Also changed the reference to
#                           the Cool Security classes.
# 20200313  X2SCHOUD        PPM41058: EF MIF - Update HTTP security to support Apigee
# 20201123  X2GPARAS        PPM41226: Added a new method for validating the
#                           CoolSecurity token in an inbound HTTP request.
# 20210209  X2GPARAS        PPM43086: Enterprise Foundations: Rework CoolSecurity
#                           to support BuyerQuest
# 20210301  X2SCHOUD        PPM42568: extended a base method.
# 20210412  X2CJCOUR        PPM43451: Enterprise Foundations: MIF: Send desired
#                           Oracle environment to Apigee.
# 20211103  X2SCHOUD        PPM43451: Add Maximo environment name to the header.
# 20230509  X2SCHOUD        B-37516: Modified the reference to getToken() method.
# 20230608  X2AKATUK        B-43765: Use Null to omit Apigee target oracle
#                           environment system property and change logic to use
#                           reuse method to get cached coolsecurity token.
# 20231022  X2AKATUK        B-47011: Remove references to SOAP CoolSecurity services.
# 20240208  X2AKATUK        B-56470: Add Logging for outbound HTTP headers.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from psdi.iface.mic import MicUtil
from psdi.server import MXServer
from psdi.util import MXSystemException

from java.nio.charset import StandardCharsets

# Import the TMG_CoolSecurityUtil from wave1 utility scripts
# In MAS 9, this is available as an automation script library
try:
    from tmg.iface.util import TMG_CoolSecurityUtil
except ImportError:
    # Fallback: In MAS 9 automation script context, the utility may be
    # registered as a script library. Import will be resolved at runtime.
    TMG_CoolSecurityUtil = None

logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG.DEFAULTHTTPEXIT"

# Module-level cached token
cached_token = None


def get_header_properties(meta_data, data, destination_map):
    """
    Adds CoolSecurity token, Apigee key, target environment, and correlation ID
    to the HTTP headers of the outbound transaction.

    Args:
        meta_data: Map<String, ?> - metadata including existing header data
        data: byte[] - the outbound message data
        destination_map: Map<String, MaxEndPointPropInfo> - endpoint properties

    Returns:
        Map<String, String> - the updated header data with security headers added

    Raises:
        RuntimeException - if any header population fails
    """
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".get_header_properties()")

    header_data = meta_data

    # Populate CoolSecurity token
    try:
        header_data = _populate_cool_sec_token(header_data, destination_map)
    except Exception, e:
        logger.error("Unable to add the security token to the outbound transaction. "
                     + "Exception is: " + str(e.getMessage() if hasattr(e, 'getMessage') else e))
        raise RuntimeException(e)

    # Populate Apigee API key
    try:
        header_data = _populate_apigee_key(header_data, destination_map)
    except Exception, e:
        logger.error("Unable to add the Apigee Key to the outbound transaction. "
                     + "Exception is: " + str(e.getMessage() if hasattr(e, 'getMessage') else e))
        raise RuntimeException(e)

    # Populate target environment header
    try:
        header_data = _populate_target_env_header(header_data, destination_map)
    except Exception, e:
        logger.error("Unable to add the Target environment to the outbound transaction. "
                     + "Exception is: " + str(e.getMessage() if hasattr(e, 'getMessage') else e))
        raise RuntimeException(e)

    # Populate correlation ID
    try:
        header_data = _populate_correlation_id(header_data, destination_map)
    except Exception, e:
        logger.error("Unable to add the CorrelationID to the outbound transaction. "
                     + "Exception is: " + str(e.getMessage() if hasattr(e, 'getMessage') else e))
        raise RuntimeException(e)

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + ".get_header_properties()")

    return header_data


def get_mx_environment():
    """
    Retrieves the Maximo environment name from system properties.

    Returns:
        String - the value of the tmg_mxe.env.name system property
    """
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".get_mx_environment()")

    mx_environment = MXServer.getMXServer().getProperty("tmg_mxe.env.name")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + ".get_mx_environment()")

    return mx_environment


def process_response_data(response_code, response_msg, msg_body_data):
    """
    Extends the base response processing to display more details about failed
    HTTP responses. For non-2xx responses, logs the response code, message,
    and detailed response body.

    Args:
        response_code: int - the HTTP response code
        response_msg: String - the HTTP response message
        msg_body_data: byte[] - the response body data

    Returns:
        byte[] - the response body data

    Raises:
        MXSystemException - with error group "iface" and key "tmg_failedHttpResponse"
            for non-2xx responses
    """
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + ".process_response_data() "
                     + "responseCode=" + str(response_code))

    response_data = None

    # Check for non-success response codes
    if not (response_code >= 200 and response_code <= 299):
        logger.error("HTTP response from the External System returned error. Response Code : "
                     + str(response_code) + ". Response Message: " + str(response_msg))
        if msg_body_data is not None:
            response_data = str(java.lang.String(msg_body_data, StandardCharsets.UTF_8))
            logger.error("Detailed HTTP error response: \n" + response_data)

        params = [str(response_code) + " - " + str(response_msg)]
        raise MXSystemException("iface", "tmg_failedHttpResponse", params)

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + ".process_response_data()")

    return msg_body_data


def _populate_cool_sec_token(header_data, destination_map):
    """
    Retrieves a CoolSecurity token from the cached CoolSecurity service and adds
    a field to the HTTP headers containing the token. The token property name and
    prefix are read from endpoint properties.

    Endpoint properties used:
        COOLSECTOKENPROPNAME - HTTP header name for the token
        COOLSECTOKENPREFIX - prefix to prepend to the token value (e.g., "Bearer")

    Args:
        header_data: Map<String, String> - current header data
        destination_map: Map<String, MaxEndPointPropInfo> - endpoint properties

    Returns:
        Map<String, String> - updated header data with CoolSecurity token
    """
    global cached_token

    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "._populate_cool_sec_token()")

    cool_sec_prop_info = destination_map.get("COOLSECTOKENPROPNAME")
    cool_sec_prop_name = None

    if cool_sec_prop_info is not None:
        cool_sec_prop_name = cool_sec_prop_info.getValue()

        if cool_sec_prop_name is not None:
            # Check for token prefix
            cool_sec_token_prefix_info = destination_map.get("COOLSECTOKENPREFIX")
            cool_sec_token_prefix = None

            if cool_sec_token_prefix_info is not None:
                cool_sec_token_prefix = cool_sec_token_prefix_info.getValue()

                if cool_sec_token_prefix is None or len(cool_sec_token_prefix) == 0:
                    raise Exception("The end point property COOLSECTOKENPREFIX "
                                    + "does not have any value in the end point "
                                    + str(header_data.get("destination")) + ".")
            else:
                if logger.isDebugEnabled():
                    logger.debug("The end point property COOLSECTOKENPREFIX does not exist "
                                 + "in the end point " + str(header_data.get("destination"))
                                 + ". No prefix will be added to the Cool Security token in "
                                 + "the HTTP header of outbound transaction.")

            # Get cached CoolSecurity token
            if TMG_CoolSecurityUtil is not None:
                cached_token = TMG_CoolSecurityUtil().getCachedTokenForMaximo()
            else:
                # Fallback: attempt to import from automation script library
                from tmg_coolsecurity_util import get_cached_token_for_maximo
                cached_token = get_cached_token_for_maximo()

            # Debug logging with masking in non-test environments
            if logger.isDebugEnabled():
                mx_environment = get_mx_environment()
                if (mx_environment is not None
                        and (mx_environment.startswith("D")
                             or mx_environment.startswith("U")
                             or mx_environment.startswith("Q"))):
                    logger.debug(class_name + " CoolSecurity Token Property Name: "
                                 + str(cool_sec_prop_name) + "& Value: " + str(cached_token))
                else:
                    logger.debug(class_name + " CoolSecurity Token Property Name: "
                                 + str(cool_sec_prop_name)
                                 + "& Value: ********CoolSecurityToken********")

            # Add token to headers, with or without prefix
            if cool_sec_token_prefix is not None:
                header_data.put(cool_sec_prop_name,
                                cool_sec_token_prefix + " " + cached_token)
            else:
                header_data.put(cool_sec_prop_name, cached_token)
        else:
            raise Exception("The end point property COOLSECTOKENPROPNAME "
                            + "does not have any value in the end point "
                            + str(header_data.get("destination")) + ".")
    else:
        if logger.isDebugEnabled():
            logger.debug("The end point property COOLSECTOKENPROPNAME does not exist "
                         + "in the end point " + str(header_data.get("destination"))
                         + ". The Cool Security token will not be added to "
                         + "the HTTP header of outbound transaction.")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "._populate_cool_sec_token()")

    return header_data


def _populate_apigee_key(header_data, destination_map):
    """
    Retrieves the Apigee API Key from system properties and adds it to the
    HTTP headers. The header field name is read from the APIGEEKEYPROPNAME
    endpoint property.

    Args:
        header_data: Map<String, String> - current header data
        destination_map: Map<String, MaxEndPointPropInfo> - endpoint properties

    Returns:
        Map<String, String> - updated header data with Apigee key
    """
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "._populate_apigee_key()")

    apigee_prop_info = destination_map.get("APIGEEKEYPROPNAME")
    apigee_key = None
    apigee_prop_name = None

    if apigee_prop_info is not None:
        apigee_prop_name = apigee_prop_info.getValue()

        if apigee_prop_name is not None:
            apigee_key = MXServer.getMXServer().getProperty("tmg_mxe.int.apigee.key")

            # Debug logging with masking in non-test environments
            if logger.isDebugEnabled():
                environment = get_mx_environment()
                if (environment is not None
                        and (environment.startswith("D")
                             or environment.startswith("U")
                             or environment.startswith("Q"))):
                    logger.debug(class_name + " Apigee Property Name: "
                                 + str(apigee_prop_name) + "& Key Value: " + str(apigee_key))
                else:
                    logger.debug(class_name + " Apigee Property Name: "
                                 + str(apigee_prop_name)
                                 + "& Key Value: ********apigeeKey********")

            if apigee_key is None or len(apigee_key) == 0:
                raise Exception("Either the System Property 'tmg_mxe.int.apigee.key' "
                                + "does not exist in Maximo or it is null.")

            header_data.put(apigee_prop_name, apigee_key)
        else:
            raise Exception("The end point property APIGEEKEYPROPNAME "
                            + "does not have any value in the end point "
                            + str(header_data.get("destination")) + ".")
    else:
        if logger.isDebugEnabled():
            logger.debug("The end point property APIGEEKEYPROPNAME does not exist "
                         + "in the end point " + str(header_data.get("destination"))
                         + ". The Apigee Key will not be added to "
                         + "the HTTP header of outbound transaction.")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "._populate_apigee_key()")

    return header_data


def _populate_target_env_header(header_data, destination_map):
    """
    Retrieves the target environment from system properties and adds it to the
    HTTP headers. Both the header field name (TARGETENVPROPNAME) and the system
    property name containing the value (TARGETENVSYSPROP) are read from endpoint
    properties.

    Args:
        header_data: Map<String, String> - current header data
        destination_map: Map<String, MaxEndPointPropInfo> - endpoint properties

    Returns:
        Map<String, String> - updated header data with target environment
    """
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "._populate_target_env_header()")

    target_env_prop_info = destination_map.get("TARGETENVPROPNAME")
    target_env_sys_prop_info = destination_map.get("TARGETENVSYSPROP")

    if target_env_prop_info is not None and target_env_sys_prop_info is not None:
        target_env_prop_name = target_env_prop_info.getValue()
        target_env_sys_prop_name = target_env_sys_prop_info.getValue()

        if target_env_prop_name is not None and target_env_sys_prop_name is not None:
            target_env_key = MXServer.getMXServer().getProperty(target_env_sys_prop_name)

            if logger.isDebugEnabled():
                logger.debug(class_name + "Target Environment Header: "
                             + str(target_env_prop_name) + "& Value: " + str(target_env_key))

            if target_env_key is not None and len(target_env_key) > 0:
                header_data.put(target_env_prop_name, target_env_key)
        else:
            raise Exception("The end point property TARGETENVPROPNAME or TARGETENVSYSPROP "
                            + "does not have any value in the end point "
                            + str(header_data.get("destination"))
                            + ".  Please ensure both end point property values are populated.")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "._populate_target_env_header()")

    return header_data


def _populate_correlation_id(header_data, destination_map):
    """
    Adds a Correlation ID to the HTTP headers. The correlation ID is built from:
    {systemName}-{mxEnvName}-{correlationDataName}-{MEAMessageID}

    Endpoint properties used:
        CORRELATIONPROPNAME - HTTP header name for the correlation ID
        CORRELATIONDATANAME - the data name component of the correlation ID

    System properties used:
        tmg_mxe.int.correlationid.systemname - the system name component
        tmg_mxe.env.name - the environment name component

    Args:
        header_data: Map<String, String> - current header data
        destination_map: Map<String, MaxEndPointPropInfo> - endpoint properties

    Returns:
        Map<String, String> - updated header data with correlation ID
    """
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "._populate_correlation_id()")

    correlation_prop_info = destination_map.get("CORRELATIONPROPNAME")

    if correlation_prop_info is not None:
        correlation_prop_name = correlation_prop_info.getValue()

        if correlation_prop_name is not None:
            system_name = MXServer.getMXServer().getProperty(
                "tmg_mxe.int.correlationid.systemname")

            if system_name is None or len(system_name) == 0:
                raise Exception(
                    "Either the System Property 'tmg_mxe.int.correlationid.systemname' "
                    + "does not exist in Maximo or it is null.")

            correlation_data_info = destination_map.get("CORRELATIONDATANAME")

            if correlation_data_info is not None:
                correlation_data_name = correlation_data_info.getValue()

                if correlation_data_name is not None:
                    mx_env_name = MXServer.getMXServer().getProperty("tmg_mxe.env.name")
                    mea_msg_id = header_data.get("MEAMessageID")

                    if mx_env_name is not None:
                        correlation_value = (str(system_name) + "-" + str(mx_env_name)
                                             + "-" + str(correlation_data_name)
                                             + "-" + str(mea_msg_id))
                    else:
                        correlation_value = (str(system_name) + "-"
                                             + str(correlation_data_name)
                                             + "-" + str(mea_msg_id))

                    header_data.put(correlation_prop_name, correlation_value)

                    if logger.isDebugEnabled():
                        logger.debug(class_name + "Correlation Property Name: "
                                     + str(correlation_prop_name) + "& Value: "
                                     + str(header_data.get(correlation_prop_name)))
                else:
                    raise Exception("The end point property CORRELATIONDATANAME "
                                    + "does not have any value in the end point "
                                    + str(header_data.get("destination")) + ".")
            else:
                raise Exception("The end point property CORRELATIONDATANAME "
                                + "does not exist in the end point "
                                + str(header_data.get("destination")) + ". "
                                + "If the end point property CORRELATIONPROPNAME exists in the "
                                + "end point, then CORRELATIONDATANAME also needs to exist.")
        else:
            raise Exception("The end point property CORRELATIONPROPNAME "
                            + "does not have any value in the end point "
                            + str(header_data.get("destination")) + ".")
    else:
        if logger.isDebugEnabled():
            logger.debug("The end point property CORRELATIONPROPNAME does not exist "
                         + "in the end point " + str(header_data.get("destination"))
                         + ". The Correlation ID will not be added to "
                         + "the HTTP header of outbound transaction.")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "._populate_correlation_id()")

    return header_data


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================
# This script extends the DefaultHTTPExit HTTP router exit class.
# In MAS 9, HTTP exits can be automation scripts bound to the integration
# framework's outbound HTTP processing pipeline.
#
# The functions map to the Java method overrides:
#   getHeaderProperties  -> get_header_properties()
#   processResponseData  -> process_response_data()
#   getMxEnvironment     -> get_mx_environment()
#
# Private helper methods for populating individual header fields:
#   populateCoolSecToken     -> _populate_cool_sec_token()
#   populateApigeeKey        -> _populate_apigee_key()
#   populateTargetEnvHeader  -> _populate_target_env_header()
#   populateCorrelationID    -> _populate_correlation_id()
#
# Dependencies:
#   - TMG_CoolSecurityUtil (wave1 utility) for getCachedTokenForMaximo()
#   - System properties: tmg_mxe.env.name, tmg_mxe.int.apigee.key,
#     tmg_mxe.int.correlationid.systemname
#   - Endpoint properties: COOLSECTOKENPROPNAME, COOLSECTOKENPREFIX,
#     APIGEEKEYPROPNAME, TARGETENVPROPNAME, TARGETENVSYSPROP,
#     CORRELATIONPROPNAME, CORRELATIONDATANAME
# =============================================================================
