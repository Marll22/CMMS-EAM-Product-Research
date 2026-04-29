# ============================================================================
# Script: invoice.obj.save.py
# Object: INVOICE
# Launch Point: Object (SAVE event)
# 
# Description:
# Overrides save() method to add logging for invoice save operations
#
# Converted From:
# Java Class: tmg.app.invoice.TMG_Invoice.java
# Method: save()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Invoice/CLR
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: INVOICE_OBJ_SAVE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: INVOICE
#   Event: Save
#   Before Save: No
#
# Script Settings:
#   Script Name: INVOICE.OBJ.SAVE
#   Language: python
#   Log Level: DEBUG
#
# Script Variables: None
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
# ============================================================================

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INVOICE")
className = "invoice.obj.save"

logger.debug(className + ": Entering save() - Enter")

# Call parent save - this is handled automatically by Maximo
# No additional custom logic needed beyond logging

logger.debug(className + ": Exiting save()")


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INVOICE.OBJ.SAVE",
    "description": "Invoice save event handler - Logs save operations",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVOICE_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Log invoice save operations",
            "objectName": "INVOICE",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "afterSave": True
        }
    ]
}
