################
# Script: Invoice Line PO Line Number Action Handler
# Object/Field: INVOICELINE.POLINENUM
# Event: INIT + ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: invoiceline.polinenum.validate.py
#
# Conversion: Converted from TMG_FldInvoiceLinePOLineNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\invoice\TMG_FldInvoiceLinePOLineNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Handles PO line number selection on invoice lines. Makes certain fields
#          editable when invoice status is ENTERED or WAPPR, and populates contract
#          reference fields from PO line for new records.
#
# Business Logic:
# - Allow editing of non-PO fields when status is ENTERED or WAPPR
# - Populate contract reference from PO line for new records
# - Support conditional security (application-level permissions)
# - INIT: Checks invoice status and makes fields editable if allowed
# - ACTION: Same editability logic plus contract field population
# - Makes DESCRIPTION, WONUMNONPER, GLDEBITACCTNONPER editable conditionally
# - Copies contractrefnum, contractrefrev, contractrefid, contreflineid from POLINE
# - Invoice data entry flexibility - controlled field editability
# - Contract linkage - automatic reference population from PO
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: PO line selection behavior and field editability control
#
# Launch Points: 2
# - SCINVLINEPOLINENUM_INIT (INVOICELINE.POLINENUM, INIT event)
# - SCINVLINEPOLINENUM_ACTION (INVOICELINE.POLINENUM, ACTION event)
#
# Dependencies: INVOICE status, POLINE relationship, UserInfo profile
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldInvoiceLinePOLineNum.java (SC-V.11, GRH)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.app.invoice import InvoiceCostSetRemote

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.invoiceline.polinenum")

def scV11InitAction(invoiceline_mbo, translator, logger):
    """
    Custom method to handle field editability based on invoice status.
    Makes fields editable when status is ENTERED or WAPPR.
    """
    try:
        # Get parent invoice
        invoice_mbo = invoiceline_mbo.getOwner()
        
        if invoice_mbo is None:
            logger.debug("No parent invoice - skipping editability logic")
            return
        
        # Get invoice status (internal format)
        invoice_status_str = invoice_mbo.getString("STATUS")
        invoice_status = translator.toInternalString("IVSTATUS", invoice_status_str)
        
        logger.debug("Invoice status: {} (internal: {})".format(invoice_status_str, invoice_status))
        
        # Check application context for security
        application = invoiceline_mbo.getThisMboSet().getApp()
        application2 = invoiceline_mbo.getThisMboSet().getOwner().getThisMboSet().getApp() if invoiceline_mbo.getThisMboSet().getOwner() else None
        
        logger.debug("Application context: {}, {}".format(application, application2))
        
        # Get user info and profile
        user_info = invoiceline_mbo.getUserInfo()
        mbo_server = invoiceline_mbo.getMboServer()
        profile = mbo_server.getProfile(user_info)
        
        # Check if this is interactive mode or user has edit permission
        has_edit_permission = False
        
        if (application is None or application == "") and (application2 is None or application2 == ""):
            # Non-interactive mode (e.g., integration)
            has_edit_permission = True
            logger.debug("Non-interactive mode - edit allowed")
        elif application2 is not None and application2 != "":
            # Check application option authorization
            org_id = invoiceline_mbo.getString("orgid")
            has_edit_permission = profile.getAppOptionAuth(application2, "EDITINVC", org_id)
            logger.debug("Edit permission for {}: {}".format(application2, has_edit_permission))
        
        # Only make fields editable if user has permission
        if has_edit_permission:
            
            # Check if status allows editing (ENTERED or WAPPR)
            if invoice_status != "" and (invoice_status == "WAPPR" or invoice_status == "ENTERED"):
                logger.debug("Status allows editing - making fields editable")
                
                # Make description field editable
                invoiceline_mbo.getMboValue("description").setReadOnly(False)
                
                # Get invoice cost set
                invcost_set = invoiceline_mbo.getMboSet("INVOICECOST")
                
                if invcost_set is not None and not invcost_set.isEmpty():
                    new_cost = invcost_set.getMbo(0)
                    
                    if new_cost is not None:
                        # Make work order and GL account fields editable
                        new_cost.setFieldFlag("WONUMNONPER", MboConstants.READONLY, False)
                        new_cost.setFieldFlag("GLDEBITACCTNONPER", MboConstants.READONLY, False)
                        
                        logger.debug("Made INVOICECOST fields editable")
            else:
                logger.debug("Status {} does not allow editing".format(invoice_status))
        else:
            logger.debug("User does not have EDITINVC permission - fields remain read-only")
        
        # For new records, populate contract fields from PO line
        if invoiceline_mbo.toBeAdded():
            logger.debug("New invoice line - populating contract fields from PO line")
            
            poline_set = invoiceline_mbo.getMboSet("POLINE")
            
            if poline_set is not None and not poline_set.isEmpty():
                poline_mbo = poline_set.getMbo(0)
                
                if poline_mbo is not None:
                    # Copy contract reference fields from PO line
                    invoiceline_mbo.getMboValue("contractrefnum").setValue(
                        poline_mbo.getString("contractrefnum"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    invoiceline_mbo.getMboValue("contractrefrev").setValue(
                        poline_mbo.getString("contractrefrev"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    invoiceline_mbo.getMboValue("contractrefid").setValue(
                        poline_mbo.getString("contractrefid"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    invoiceline_mbo.getMboValue("contreflineid").setValue(
                        poline_mbo.getString("contreflineid"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    logger.debug("Populated contract fields from PO line")
    
    except Exception as e:
        logger.error("Error in scV11InitAction: {}".format(str(e)))
        # Don't raise - allow processing to continue

try:
    # Get the MboValue and invoice line MBO
    mbo_value = mbo
    invoiceline_mbo = mbo_value.getMbo()
    
    # Get translator
    translator = mbo_value.getTranslator()
    
    # Determine event type
    event_type = launchpoint.get("event") if "launchpoint" in dir() else "INIT"
    
    logger.debug("=== Invoice Line PO Line Number - Event: {} ===".format(event_type))
    
    # Get PO line number value
    po_line_num = mbo_value.getString() if not mbo_value.isNull() else None
    
    logger.debug("PO Line Number: {}".format(po_line_num))
    
    # Both INIT and ACTION events use the same logic
    if event_type == "INIT" or event_type == "ACTION":
        # Only process if PO line number is not empty
        if po_line_num is not None and po_line_num.strip() != "":
            scV11InitAction(invoiceline_mbo, translator, logger)
        else:
            logger.debug("PO line number is empty - skipping processing")
    
    logger.debug("=== PO Line Number Processing Complete ===")
    
except Exception as e:
    logger.error("Error in Invoice Line PO Line Number: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invoiceline.polinenum.validate",
    "description": "Handle PO line selection and field editability on invoice lines",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVLINEPOLINENUM_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Set field editability on invoice line load",
            "objectName": "INVOICELINE",
            "attributeName": "POLINENUM",
            "event": "INIT"
        },
        {
            "launchPointName": "SCINVLINEPOLINENUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Handle PO line selection and populate contract fields",
            "objectName": "INVOICELINE",
            "attributeName": "POLINENUM",
            "event": "ACTION"
        }
    ]
}
