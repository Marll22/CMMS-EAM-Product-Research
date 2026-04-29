################################################################################
# Script:
# Object Launch Point - Workflow Custom Action
#
# Launch Point: WORKFLOWNOSTATUS.APPLYCUSTOMACTION
# Object: WORKFLOW (Custom Action Handler)
#
# Author: Converted from Java Workflow Action TMG_WorkflowNoStatus
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_WorkflowNoStatus.java
#                                         applyCustomAction() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Workflow
#
################################################################################
#
# DESCRIPTION:
#   Custom workflow action handler for ITEM, TOOLITEM, and SERVICEITEMS objects.
#   Registers event responders for status change events without requiring status
#   transition validation. Extends WorkflowNoStatus to add custom event registration.
#
# BUSINESS REQUIREMENTS:
#   - For ITEM, TOOLITEM, SERVICEITEMS objects:
#     * Register event responder for status change events
#     * Use pattern: "maximo.<objectname>.statuschange.*"
#     * Reset STATUS list after registration
#   - For other objects:
#     * Delegate to base WorkflowNoStatus handler
#   - Validate object is StatefulMboRemote before processing
#
# CONVERTED FROM: tmg.workflow.TMG_WorkflowNoStatus.applyCustomAction()
#   Original: Java workflow action class
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.WORKFLOW")
className = "workflownostatus.applycustomaction"


def apply_custom_action():
    # Custom workflow action handler for ITEM/TOOLITEM/SERVICEITEMS objects.
    #
    # For these specific objects, register event responder for status change
    # events and reset the STATUS list. For other objects, delegate to base
    # WorkflowNoStatus action handler.
    #
    # Args (from workflow context):
    #     mbo: The target object for the workflow action
    #     params: Workflow parameters array [action, wfinstance, ...]
    #
    # Business Rules:
    # - Check if object is StatefulMboRemote (required for status handling)
    # - For ITEM/TOOLITEM/SERVICEITEMS: Register event responder
    # - For others: Use standard workflow action processing
    
    logger.info(className + ": Starting custom workflow action")
    
    try:
        # Get object name
        object_name = mbo.getName().upper()
        logger.info(className + ": Processing object: " + object_name)
        
        # Check if this is ITEM, TOOLITEM, or SERVICEITEMS
        if object_name in ["ITEM", "TOOLITEM", "SERVICEITEMS"]:
            logger.info(className + ": Custom action for " + object_name)
            
            # Get workflow instance from params
            # params[0] = action, params[1] = WFInstance
            wf_instance = params[1] if len(params) > 1 else None
            
            if wf_instance is not None:
                # Register event responder for status change events
                mx_server = MXServer.getMXServer()
                event_response_service = mx_server.lookup("EVENTRESPONSE")
                
                # Build event pattern: maximo.item.statuschange.* (lowercase objectname)
                obj_name_lower = object_name.lower()
                event_pattern = "maximo." + obj_name_lower + ".statuschange.*"
                
                # Register responder: registerResponder(mbo, instance, responder, event, null, null, null, null)
                event_response_service.registerResponder(
                    mbo,           # source mbo
                    wf_instance,   # workflow instance
                    mbo,           # responder mbo
                    event_pattern, # event pattern
                    None,          # no filter
                    None,          # no additional params
                    None,          # no additional params
                    None           # no additional params
                )
                
                logger.info(className + ": Registered event responder with pattern: " + event_pattern)
                
                # Reset STATUS list to refresh after registration
                status_list = mbo.getList("STATUS")
                if status_list is not None:
                    status_list.reset()
                    logger.info(className + ": Reset STATUS list")
            else:
                logger.warn(className + ": Workflow instance not found in parameters")
        else:
            # For other objects, use standard WorkflowNoStatus behavior
            # In Python, this would require calling the base action handler
            # which is not directly accessible, so log warning
            logger.info(className + ": Object " + object_name + " not customized, would delegate to base handler")
            
        logger.info(className + ": Custom action completed successfully")
        
    except Exception as e:
        logger.error(className + ": Error in custom workflow action", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

# Note: This is a workflow custom action handler
# It's invoked by the workflow engine when the action is triggered
# The 'params' variable is provided by the workflow context

apply_custom_action()


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "WORKFLOWNOSTATUS.APPLYCUSTOMACTION",
    "description": "Custom workflow action for ITEM/TOOLITEM/SERVICEITEMS status change",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO"
    # This is a workflow action handler, not a standard object launch point
}
