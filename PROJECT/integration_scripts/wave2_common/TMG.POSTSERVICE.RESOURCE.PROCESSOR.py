# ==============================================================================
# SCRIPT:          TMG_POSTSERVICE_RESOURCE
# LP:              N/A (Name-based integration binding)
# OBJECT:          N/A (Resource Processor override)
# DESCRIPTION:     Custom TMG_POSTServiceResourceProcessor class used by Maximo
#                  for POST Service ResourceProcessor integration. Overrides the
#                  base processResource method to enable POST calls for JSON
#                  resources via HTTPHandler.
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_POSTServiceResourceProcessor
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20231020   X2NFIGUR   Created
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from com.ibm.tivoli.maximo.fdmbo import DefaultResourceProcessor, JSONResourceInfo
from com.ibm.tivoli.maximo.fdmbo.analyze import JSONAnalyzer
from com.ibm.tivoli.maximo.oslc import OslcUtils
from psdi.iface.mic import IntegrationContext, MicUtil
from psdi.iface.router import HTTPHandler, Router
from psdi.util import MXApplicationException
from java.util import HashMap

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_POSTSERVICE_RESOURCE"


def process_resource(resource_info, owner, user_info, page_size, current_page, json_analyzer):
    # Processes an external JSON resource by invoking an HTTP POST via the
    # configured HTTPHandler endpoint. Validates that the resource is enabled,
    # retrieves POST data from the current IntegrationContext, and returns the
    # JSON response from the external service.
    #
    # Args:
    #   resource_info: JSONResourceInfo - the external resource configuration
    #   owner: MboRemote - the owning MBO (may be None)
    #   user_info: UserInfo - the current user's security context
    #   page_size: int - page size for paginated results
    #   current_page: int - current page number
    #   json_analyzer: JSONAnalyzer - JSON structure analyzer
    #
    # Returns:
    #   JSONArtifact - the parsed JSON response from the external service
    #
    # Raises:
    #   MXApplicationException - if the external resource is disabled

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering process_resource()")
        logger.debug(class_name + ": resource_info name = " + str(resource_info.getName()))
        logger.debug(class_name + ": page_size = " + str(page_size) + ", current_page = " + str(current_page))

    # --- Validate resource is enabled ---
    if not resource_info.isEnabled():
        error_msg = "External Resource '" + str(resource_info.getName()) + "' is disabled in Maximo."
        logger.error(class_name + ": " + error_msg)
        params = [error_msg]
        raise MXApplicationException("iface", "tmg_externalserviceerror", params)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Resource '" + str(resource_info.getName()) + "' is enabled - proceeding")

    # --- Retrieve POST data from IntegrationContext ---
    context = IntegrationContext.getCurrentContext()
    post_data = None

    if context is not None:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": IntegrationContext retrieved successfully")

        data = context.getStringProperty("queryData")

        if data is not None:
            post_data = data.getBytes()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": POST data retrieved from context, byte length = " + str(len(post_data)))
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": queryData property is None in IntegrationContext - POST body will be empty")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": IntegrationContext is None - POST body will be empty")

    # --- Build metadata and invoke HTTPHandler ---
    meta_data = HashMap()
    meta_data.put("Content-Type", "application/json")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Content-Type metadata set to 'application/json'")

    endpoint_name = resource_info.getEndPointName()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Resolving HTTPHandler for endpoint '" + str(endpoint_name) + "'")

    handler = Router.getHandler(endpoint_name)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": HTTPHandler resolved - invoking POST request")

    response = handler.invoke(meta_data, post_data)

    if logger.isDebugEnabled():
        if response is not None:
            logger.debug(class_name + ": HTTP response received, byte length = " + str(len(response)))
        else:
            logger.debug(class_name + ": HTTP response is None")

    # --- Parse response bytes to JSON ---
    json_result = OslcUtils.bytesToJSON(response)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Response parsed to JSONArtifact successfully")
        logger.debug(class_name + ": Leaving process_resource()")

    return json_result


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This script replaces the TMG_POSTServiceResourceProcessor Java class.
# It overrides DefaultResourceProcessor.processResource() to perform HTTP POST
# calls against configured external JSON resources.
#
# In MAS 9, this is registered as a Resource Processor script. The implicit
# variables available depend on the integration framework binding:
#   resourceInfo  - JSONResourceInfo for the external resource definition
#   owner         - MboRemote owning MBO (may be None)
#   userInfo      - UserInfo for the current security context
#   pageSize      - int page size for paginated responses
#   currentPage   - int current page number
#   jsonAnalyzer  - JSONAnalyzer for JSON structure analysis
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main script execution (processResource override)")

try:
    result = process_resource(resourceInfo, owner, userInfo, pageSize, currentPage, jsonAnalyzer)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": process_resource() completed successfully")

    # Set the response variable for the framework to consume
    responseBody = result

except MXApplicationException, mxe:
    logger.error(class_name + ": MXApplicationException in processResource: " + str(mxe.getMessage()))
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error in processResource: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving main script execution (processResource override)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Resource Processor scripts replace Java classes that extend
# DefaultResourceProcessor. In MAS 9, these are registered as integration
# scripts bound by name convention to the resource processor configuration.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Resource Processor
# 3. Name: TMG_POSTSERVICE_RESOURCE (must match original class reference)
# 4. Processing Point: Process Resource
# 5. Script Language: Python
# 6. Paste this script
# 7. Update the JSON Resource definition to reference this script name
#    instead of the Java class tmg.iface.app.common.TMG_POSTServiceResourceProcessor
#
# NOTE: Any Maximo configuration referencing the original Java class name
# must be updated to point to this automation script.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_POSTSERVICE_RESOURCE",
    "description": "POST Service Resource Processor - invokes HTTP POST for JSON external resources via HTTPHandler",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
    # No scriptLaunchPoints - integration scripts bind by name convention
}
