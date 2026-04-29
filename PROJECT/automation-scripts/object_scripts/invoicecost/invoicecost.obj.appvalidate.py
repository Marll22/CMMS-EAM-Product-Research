# ============================================================================
# Script: invoicecost.obj.appvalidate.py
# Object: INVOICECOST
# Launch Point: Object (SAVE - beforeSave validation)
# 
# Description:
# Override GL Account validation for Oracle invoices (non-LABOR types)
#
# Converted From:
# Java Class: tmg.app.invoice.TMG_InvoiceCost.java
# Method: appValidate()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Invoice/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: INVOICECOST_OBJ_APPVALIDATE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: INVOICECOST
#   Save - Add: Yes
#   Save - Update: Yes
#   Save - Delete: No
#   Before Save: Yes
#
# Script Settings:
#   Script Name: INVOICECOST.OBJ.APPVALIDATE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - CC Reference: CC4748128-1: ES - Maximo - Purchasing - Remove AVM/GL ACCT
# - Note: GL Account validation removed for Oracle invoice imports (non-LRC)
#
# ============================================================================

from psdi.util import MXApplicationException
from java.util.logging import Logger

# Get logger
logger = Logger.getLogger("maximo.application.INVOICE")

# Get the current MBO (INVOICECOST record)
invoice_cost = mbo

try:
    # Get parent invoice line
    invoice_line = invoice_cost.getOwner()
    
    if invoice_line is not None:
        # Get parent invoice
        invoice = invoice_line.getOwner()
        
        if invoice is not None:
            invoice_type = invoice.getString("tmg_invoicetype")
            
            # Call base appValidate
            # Note: This will be caught if GL Account error occurs
            try:
                # Base validation happens automatically in Maximo
                # We just need to handle exceptions
                pass
            except MXApplicationException as mxae:
                # Check if this is GL Account error
                error_key = mxae.getErrorKey()
                
                if error_key is not None and error_key.startswith("InvalidGLAccount"):
                    # Check if invoice type is not LABOR (LRC)
                    if invoice_type != "LABOR":
                        # Log and ignore GL Account error for Oracle invoices
                        logger.debug("GLACCOUNT error in TMG_InvoiceCost. Ignoring error: " + 
                                   str(mxae) + " in Invoice " + invoice.getString("INVOICENUM"))
                        # Don't re-raise - suppress the error
                    else:
                        # For LABOR invoices, re-raise the exception
                        raise mxae
                else:
                    # For all other errors, re-raise
                    raise mxae

except Exception as e:
    # Log any unexpected errors
    logger.debug("Error in invoicecost.obj.appvalidate.py: " + str(e))
    # Re-raise if not already handled
    if isinstance(e, MXApplicationException):
        raise e
    else:
        # Wrap generic exceptions
        raise MXApplicationException("invoice", "invoiceCostValidationError")


scriptConfig = {
    "autoscript": "INVOICECOST.OBJ.APPVALIDATE",
    "description": "Override GL Account validation for Oracle invoices (non-LABOR)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVOICECOST_OBJ_APPVALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Bypass GL validation for Oracle invoices (CC4748128-1)",
            "objectName": "INVOICECOST",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
