################################################################################
# Script: invoicecost.obj.beforesave.py
# Launch Point Type: OBJECT
#
# Launch Point: INVOICECOST.OBJ.BEFORESAVE
# Object: INVOICECOST
#
# Author: Converted from Java TMG_InvoiceCost.appValidate()
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-05  Automation                  Converted from TMG_InvoiceCost.java
#                                         TR: CC4748128-1 - Remove AVM/GL ACCT validation
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Invoice/Financial
#
################################################################################
#
# DESCRIPTION:
#   Skip GL account validation for Oracle invoice imports (non-LABOR invoices)
#
# BUSINESS REQUIREMENTS (TR: CC4748128-1):
#   - Remove AVM/GL ACCT validation for Oracle invoice imports
#   - Allow InvalidGLAccount errors to pass for non-LABOR invoice types
#
# CONVERTED FROM: tmg.app.invoice.TMG_InvoiceCost.appValidate()
#   Original: TMG_InvoiceCost.java
#   TR: CC4748128-1
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.INVOICE")
className = "invoicecost.obj.beforesave"

invoiceLine = mbo.getOwner()
invoice = invoiceLine.getOwner()

try:
    mbo.callSuperMethod("appValidate")
except Exception as e:
    errorKey = e.getErrorKey() if hasattr(e, "getErrorKey") else ""
    
    # Skip GL validation for non-LABOR Oracle invoice imports
    if errorKey.startswith("InvalidGLAccount") and invoice.getString("tmg_invoicetype").upper() != "LABOR":
        logger.debug(className + ": GL error ignored for Invoice " + invoice.getString("INVOICENUM"))
    else:
        raise


scriptConfig = {
    "autoscript": "INVOICECOST.OBJ.BEFORESAVE",
    "description": "Skip GL account validation for Oracle invoices",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVOICECOST_OBJ_BEFORESAVE",
            "launchPointType": "OBJECT",
            "objectName": "INVOICECOST",
            "active": True,
            "description": "Validate invoice cost before save",
            "save": True,
            "beforeSave": True,
            "add": True,
            "update": True,
            "delete": False
        }
    ]
}
