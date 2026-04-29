################################################################################
# Script:
# Object Launch Point - SAVE (afterSave)
#
# Launch Point: SR.OBJ.AFTERSAVE
# Object: SR
#
# Author: Converted from Java MBO TMG_SR
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_SR.java save()
#                                         ALM 4697: Issue success-message dialog
#                                         PPM 30822: SRs only (not ENs)
#                                         PPM 34346: Conditional based on CR status
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Ticket Management / User Interface
#
################################################################################
#
# DESCRIPTION:
#   Issues custom successful-New-CR message dialogs after service request (SR)
#   creation. Messages are site-specific and maintained in Orgs-nuc app.
#   Supports conditional messaging based on CR status and source.
#
# BUSINESS REQUIREMENTS (ALM 4697, PPM 30822, 34346):
#   - Issue warning dialog after new SR save (user feedback)
#   - Skip if SR is an Engineering Notice (EN) type
#   - Skip if source is "CBM" (Condition Based Monitoring)
#   - Use site-specific messages from message catalog
#   - For ORRx/OPEN status: Use generic "tmg_newCRGeneric" message
#   - For other statuses: Use site-specific "tmg_newCR{siteid}" message
#   - Display ticketid in message parameter
#   - Only for NEW records (not updates)
#
# CONVERTED FROM: tmg.app.ticket.TMG_SR.save()
#   Original: Java MBO save() method
#   Previously in: sr_rules (TRM)
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.util import MXApplicationException

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.SR")
className = "sr.obj.aftersave"

# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Only process for NEW records
    if not mbo.isNew():
        logger.debug(className + ": Not a new SR, skipping success message")
    else:
        # Get SR attributes for conditional logic
        en_type = mbo.getString("tmg_entype")
        sr_source = mbo.getString("source")
        ticket_id = mbo.getString("ticketid")
        site_id = mbo.getString("siteid")
        tmg_new_status = mbo.getString("tmg_newstatus")
        
        logger.debug(className + ": Processing new SR - ticketid=" + ticket_id + 
                    ", source=" + str(sr_source) + ", entype=" + str(en_type))
        
        # Skip if this is from CBM (Condition Based Monitoring)
        if sr_source == "CBM":
            logger.debug(className + ": SR from CBM, skipping success message")
        # Skip if this is an Engineering Notice
        elif en_type is not None and en_type != "":
            logger.debug(className + ": SR is EN type, skipping success message")
        else:
            # Determine which message to display based on status
            # For ORRx or OPEN status, use generic message
            if tmg_new_status in ["ORRx", "OPEN"]:
                message_key = "tmg_newCRGeneric"
                logger.debug(className + ": Using generic message for status: " + tmg_new_status)
            else:
                # Use site-specific message
                message_key = "tmg_newCR" + site_id
                logger.debug(className + ": Using site-specific message: " + message_key)
            
            # Create message parameters (ticketid)
            parms = [ticket_id]
            
            # Add warning to mboset (displays as dialog to user)
            mbo_set = mbo.getThisMboSet()
            warning_msg = MXApplicationException("ticket", message_key, parms)
            mbo_set.addWarning(warning_msg)
            
            logger.debug(className + ": Success message issued for new SR: " + ticket_id)
    
except Exception as e:
    logger.error(className + ": Error issuing success message", e)
    # Don't fail the save, just log the error
    import traceback
    logger.error(className + ": Stack trace: " + traceback.format_exc())


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "SR.OBJ.AFTERSAVE",
    "description": "Issue success message dialog for new service requests (ALM 4697, PPM 30822, 34346)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [{
        "launchPointName": "SR_OBJ_AFTERSAVE",
        "launchPointType": "OBJECT",
        "active": True,
        "description": "Display success message after SR creation (site-specific or generic based on status)",
        "objectName": "SR",
        "save": True,
        "add": True,
        "update": False,
        "delete": False,
        "afterSave": True
    }]
}
