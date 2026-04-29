# ============================================================================
# Script: prcost.obj.candelete.py
# Object: PRCOST
# Launch Point: Object (DELETE - beforeDelete)
# 
# Description:
# Validate PR cost can be deleted - check for change PRs with receipts/invoices
#
# Converted From:
# Java Class: tmg.app.pr.TMG_PRCost.java
# Method: canDelete()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: PR/Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: PRCOST_OBJ_CANDELETE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: PRCOST
#   Delete: Yes
#   Before Delete: Yes
#
# Script Settings:
#   Script Name: PRCOST.OBJ.CANDELETE
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: (Document TR number if applicable)
# - ALM Reference: (Document ALM number if applicable)
#
# ============================================================================

from psdi.util import MXApplicationException

# Get the current MBO (PRCOST record)
prcost = mbo

# Call base canDelete validation first
# Note: In Python scripting, base validation is typically handled by framework

# Special case: allow deletion of new 100% cost records
if prcost.isNew() and prcost.getInt("percentage") == 100:
    # Allow deletion
    pass
else:
    # Get parent PRLINE
    pr_line = prcost.getOwner()
    
    if pr_line is None:
        # Fallback: get from PRLINE mboset
        pr_line_set = prcost.getMboSet("PRLINE")
        if pr_line_set.count() > 0:
            pr_line = pr_line_set.getMbo(0)
    
    if pr_line is not None:
        # Get parent PR
        pr = pr_line.getOwner()
        
        if pr is not None:
            # Check if this is a CHANGE type PR with PO number
            pr_type = pr.getString("tmg_prtype")
            po_num = pr.getString("tmg_ponum")
            
            if pr_type == "CHANGE" and po_num is not None and po_num != "" and not prcost.isNew():
                # Get related PO line
                sqf = service.getSqlFormat()
                sqf_str = "ponum=:1 and polinenum=:2 and siteid=:3"
                sqf.setObject(1, "POLINE", "ponum", pr_line.getString("TMG_PONUM"))
                sqf.setObject(2, "POLINE", "polinenum", pr_line.getString("TMG_POLINENUM"))
                sqf.setObject(3, "POLINE", "siteid", pr_line.getString("siteid"))
                
                po_line_set = prcost.getMboSet("$POLINE", "POLINE", sqf.format())
                
                try:
                    if po_line_set.count() > 0:
                        po_line = po_line_set.getMbo(0)
                        
                        # Check if service type
                        is_service = False
                        if hasattr(po_line, 'isServiceType'):
                            is_service = po_line.isServiceType()
                        else:
                            # Fallback check
                            line_type = po_line.getString("linetype")
                            is_service = (line_type == "SERVICE")
                        
                        if is_service:
                            # Check for service receipts
                            serv_rec_trans = po_line.getMboSet("SERVRECTRANS")
                            if not serv_rec_trans.isEmpty():
                                raise MXApplicationException("po", "cannotDeletePOCostIfRecExists")
                        else:
                            # Check for material receipts
                            mat_rec_trans = po_line.getMboSet("MATRECTRANS")
                            if not mat_rec_trans.isEmpty():
                                raise MXApplicationException("po", "cannotDeletePOCostIfRecExists")
                        
                        # Check for non-cancelled invoices
                        cancel_status = prcost.getTranslator().toInternalString("IVSTATUS", "CANCEL")
                        
                        sqf_invoice = service.getSqlFormat()
                        sqf_invoice_str = "ponum = :1 and polinenum = :2 and siteid = :3 and orgid = :4 and exists (select invoice.invoicenum from invoice where invoice.status != '" + cancel_status + "' and invoice.invoicenum = invoiceline.invoicenum)"
                        sqf_invoice.setObject(1, "INVOICELINE", "ponum", po_line.getString("ponum"))
                        sqf_invoice.setObject(2, "INVOICELINE", "polinenum", po_line.getString("polinenum"))
                        sqf_invoice.setObject(3, "INVOICELINE", "siteid", po_line.getString("siteid"))
                        sqf_invoice.setObject(4, "INVOICELINE", "orgid", po_line.getString("orgid"))
                        
                        invoice_lines = prcost.getMboSet("$invoicelines", "INVOICELINE", sqf_invoice.format())
                        
                        try:
                            if not invoice_lines.isEmpty() and invoice_lines.count() > 0:
                                raise MXApplicationException("po", "cannotDeletePOCostIfRecExists")
                        finally:
                            if invoice_lines is not None:
                                invoice_lines.close()
                finally:
                    if po_line_set is not None:
                        po_line_set.close()


scriptConfig = {
    "autoscript": "PRCOST.OBJ.CANDELETE",
    "description": "Validate PR cost deletion - check change PRs for receipts/invoices",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PRCOST_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Prevent PR cost deletion if change PR has receipts/invoices",
            "objectName": "PRCOST",
            "save": False,
            "add": False,
            "update": False,
            "delete": True,
            "beforeDelete": True
        }
    ]
}
