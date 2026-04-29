# ============================================================================
# Script: pocost.obj.candelete.py
# Object: POCOST
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Validate PO cost can be deleted - check for non-cancelled invoices
#
# Converted From:
# Java Class: tmg.app.po.TMG_POCost.java
# Method: canDelete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: PO/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: POCOST_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: POCOST
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: POCOST.OBJ.CANDELETE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: (Document TR number if applicable)
# - ALM Reference: (Document ALM number if applicable)
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

# Get the current MBO (POCOST record)
pocost = mbo

# Call base canDelete validation first
# Note: In Python scripting, base validation is typically handled by framework

# Get the parent POLINE record
po_line = pocost.getOwner()

if po_line is not None:
    # Get CANCEL status internal value
    cancel_status = pocost.getTranslator().toInternalString("IVSTATUS", "CANCEL")
    
    # Build SQL to check for non-cancelled invoices
    po_num = po_line.getString("ponum")
    po_line_num = po_line.getString("polinenum")
    site_id = po_line.getString("siteid")
    org_id = po_line.getString("orgid")
    
    # Create SQL format for checking invoice lines
    sqf = service.getSqlFormat()
    sqf_str = "ponum = :1 and polinenum = :2 and siteid = :3 and orgid = :4 and exists (select invoice.invoicenum from invoice where invoice.status != '" + cancel_status + "' and invoice.invoicenum = invoiceline.invoicenum)"
    
    sqf.setObject(1, "INVOICELINE", "ponum", po_num)
    sqf.setObject(2, "INVOICELINE", "polinenum", po_line_num)
    sqf.setObject(3, "INVOICELINE", "siteid", site_id)
    sqf.setObject(4, "INVOICELINE", "orgid", org_id)
    
    # Get invoice lines matching the criteria
    invoice_lines = pocost.getMboSet("$invoicelines", "INVOICELINE", sqf.format())
    
    try:
        # Check if there are any invoice lines
        if not invoice_lines.isEmpty() and invoice_lines.count() > 0:
            # Throw error if non-cancelled invoices exist
            raise MXApplicationException("po", "cannotDeletePOCostIfRecExists")
    finally:
        # Always close the MboSet
        if invoice_lines is not None:
            invoice_lines.close()


scriptConfig = {
    "autoscript": "POCOST.OBJ.CANDELETE",
    "description": "Validate PO cost deletion - check for non-cancelled invoices",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "POCOST_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Prevent PO cost deletion if non-cancelled invoices exist",
            "objectName": "POCOST",
            "save": False,
            "add": False,
            "update": False,
            "delete": True,
            "beforeDelete": True
        }
    ]
}
