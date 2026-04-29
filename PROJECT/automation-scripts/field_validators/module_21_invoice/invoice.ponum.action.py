################
# Script: Invoice PO Number ACTION - PO Revision Tracking
# Object/Field: INVOICE.PONUM
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: invoice.ponum.action.py
#
# Conversion: Converted from TMG_FldInvoicePONum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\invoice\TMG_FldInvoicePONum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Set TMG_POREVISIONNUM when PO is selected - track latest approved PO revision
#
# Business Logic:
# - Triggered when PONUM field changes
# - If PONUM cleared: Sets TMG_POREVISIONNUM to null
# - If PONUM populated: Queries for latest approved PO revision
# - Excludes: WAPPR, CAN, REVISE, PNDREV, HOLD statuses
# - Excludes: CONSIGNMENT type POs
# - Orders by revisionnum DESC to get latest
# - Populates INVOICE.TMG_POREVISIONNUM field
# - Audit trail for PO revisions, invoice-to-PO matching
# - ALM 2347 - PO revision tracking requirement
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Automatic PO revision tracking on invoices
#
# Launch Points: 1
# - SCINVOICEPONUM_ACTION (INVOICE.PONUM, ACTION event)
#
# Dependencies: PO, INVOICE.TMG_POREVISIONNUM (custom field required)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldInvoicePONum.java (ALM 2347 enhancement)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.invoice.ponum")

# Get the MboValue and MBO
mbo_value = mbo
invoice_mbo = mbo_value.getMbo()

try:
    logger.debug("=== Invoice PO Number Action ===")
    
    po_num = invoice_mbo.getString("ponum") if not invoice_mbo.isNull("ponum") else None
    logger.debug("PO Number: {}".format(po_num if po_num else "NULL"))
    
    # If PO number is cleared, clear the revision number
    if mbo_value.isNull():
        invoice_mbo.setValueNull("tmg_porevisionnum", MboConstants.NOACCESSCHECK)
        logger.debug("PO number cleared - reset TMG_POREVISIONNUM to null")
        # Exit early
    else:
        # Get organization
        org_id = invoice_mbo.getString("orgid")
        
        # Get translator for status/type external values
        translator = invoice_mbo.getTranslator()
        
        # Build status exclusion list (translate internal to external)
        wappr = translator.toExternalList("POSTATUS", "WAPPR", invoice_mbo)
        cancel = translator.toExternalList("POSTATUS", "CAN", invoice_mbo)
        revise = translator.toExternalList("POSTATUS", "REVISE", invoice_mbo)
        pndrev = translator.toExternalList("POSTATUS", "PNDREV", invoice_mbo)
        hold = translator.toExternalList("POSTATUS", "HOLD", invoice_mbo)
        consignment = translator.toExternalList("POTYPE", "CONSIGNMENT", invoice_mbo)
        
        # Build query for latest approved PO revision
        query = """potype not in ({}) 
            and status not in ({},{},{},{},{}) 
            and internal = 0 
            and orgid = '{}'""".format(
            consignment, wappr, cancel, revise, pndrev, hold, org_id
        )
        
        logger.debug("PO query: {}".format(query))
        
        # Get PO set and apply filters
        po_set = invoice_mbo.getMboSet("PO")
        po_set.setWhere(query)
        po_set.setOrderBy("revisionnum desc")  # Get latest revision
        po_set.reset()
        
        # Get the first (latest) PO revision
        if not po_set.isEmpty():
            invoice_po = po_set.getMbo(0)
            revision_num = invoice_po.getInt("revisionnum")
            
            # Set the TMG_POREVISIONNUM field
            invoice_mbo.setValue("tmg_porevisionnum", revision_num, MboConstants.NOACCESSCHECK)
            
            logger.debug("Set TMG_POREVISIONNUM to: {}".format(revision_num))
        else:
            logger.warn("No matching PO revisions found for PO: {}".format(po_num))
        
        # Close the PO set
        po_set.close()
    
    logger.debug("Invoice PO number action complete")

except Exception as e:
    logger.error("Error in invoice PO number action: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invoice.ponum.action",
    "description": "Invoice PO Number ACTION - Track latest approved PO revision",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVOICEPONUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Populates TMG_POREVISIONNUM with latest approved PO revision (ALM 2347)",
            "objectName": "INVOICE",
            "attributeName": "PONUM",
            "event": "ACTION"
        }
    ]
}
