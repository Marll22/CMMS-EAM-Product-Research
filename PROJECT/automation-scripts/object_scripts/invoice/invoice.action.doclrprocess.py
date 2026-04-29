# ============================================================================
# Script: invoice.action.doclrprocess.py
# Object: INVOICE
# Launch Point: Action (Custom)
#
# Description:
# Creates receipt transactions for CLR (Contractor Labor Reporting) invoices.
# This method creates positive or negative receipts when the PO line associated
# to invoice line has RECEIPTREQD=false, CONTRACTREFNUM is not null, and is of
# type LABOR.
#
# Converted From:
# Java Class: tmg.app.invoice.TMG_Invoice.java
# Method: doCLRProcess(String desiredStatus)
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Invoice/CLR
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: INVOICE_ACT_DOCLRPROCESS
# Launch Point Type: ACTION
# Active: Yes
# 
# Action Launch Point Settings:
#   Object: INVOICE
#   Action: DOCLRPROCESS
#
# Script Settings:
#   Script Name: INVOICE.ACTION.DOCLRPROCESS
#   Language: python
#   Log Level: DEBUG
#
# Script Variables:
#   Variable Name: desiredStatus
#   Binding Type: INPARAM
#   Binding Value: desiredStatus
#   Description: Target invoice status (APPR, PAID, WAPPR, CANCEL)
#   Type: String
#   Access: READONLY
#
# Usage:
#   mbo.invokeAction("DOCLRPROCESS", "APPR")
#   mbo.invokeAction("DOCLRPROCESS", "PAID")
#   mbo.invokeAction("DOCLRPROCESS", "WAPPR")
#   mbo.invokeAction("DOCLRPROCESS", "CANCEL")
#
# Business Logic:
# - Validates receipts exist for invoice lines
# - Checks for non-CAMP labor contracts
# - Creates MATRECTRANS records for ITEM/MATERIAL line types
# - Creates SERVRECTRANS records for SERVICE/STDSERVICE line types
# - Updates work order costs
# - Creates INVOICEMATCH records
#
# TR/PPM References:
# - Multiple TRs: 007595, 011833, 14971, 16924, 17022, 17935, 18690, 18692
# - CC4459110-12, CC5044982-12
# - ALM 4062, 4567
# - PPM 31656, 41344
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2008-08-15 CD         Original Java implementation
# 2025-12-01 Auto       Converted from Java to Python automation script
# ============================================================================

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory
from java.util import Vector

# Initialize logger  
logger = MXLoggerFactory.getLogger("maximo.application.INVOICE")
className = "invoice.action.doclrprocess"

# Get the desired status from script variables (passed as parameter)
desiredStatus = scriptVariables.get("desiredStatus")

logger.debug(className + ": Entering doCLRProcess with status: " + str(desiredStatus))

# Get invoice line set
mbSetRemIvLine = mbo.getMboSet("INVOICELINE")

receiptExist = True

# Check if we're in APPR or PAID status
if desiredStatus == "APPR" or desiredStatus == "PAID":
    
    # Iterate through invoice lines to check for existing receipts
    i = 0
    ivLine = mbSetRemIvLine.getMbo(i)
    while ivLine is not None:
        poLineSet = ivLine.getMboSet("POLINE")
        poLineMbo = poLineSet.getMbo(0)
        
        if poLineSet is not None and poLineMbo is not None and poLineMbo.getBoolean("receiptreqd"):
            candidateReceipts = None
            invoiceRemote = mbo.getThisMboSet().getMbo(0)
            
            if poLineMbo.getString("linetype") == "SERVICE" or poLineMbo.getString("linetype") == "STDSERVICE":
                candidateReceipts = invoiceRemote.getAllUninvoicedServReceipts(
                    ivLine.getString("ponum"),
                    ivLine.getString("polinenum"),
                    ivLine.getString("siteid"),
                    False,
                    None
                )
            else:
                candidateReceipts = invoiceRemote.getAllUninvoicedMatReceipts(
                    ivLine.getString("ponum"),
                    ivLine.getString("polinenum"),
                    ivLine.getString("siteid"),
                    False,
                    None
                )
            
            if candidateReceipts is None:
                receiptExist = False
            
            invoiceRemote.getThisMboSet().close()
        
        poLineSet.close()
        i += 1
        ivLine = mbSetRemIvLine.getMbo(i)

# If no receipts exist and status is APPR/PAID, return early
if not receiptExist and (desiredStatus == "APPR" or desiredStatus == "PAID"):
    logger.debug(className + ": No receipts exist, exiting doCLRProcess")
else:
    # Check for non-CAMP contract
    sqlContract = "contractnum='" + mbo.getString("CONTRACTREFNUM") + "' and contracttype='LABOR' and tmg_concamp=0"
    msrContract = mbo.getMboSet("$contract", "CONTRACT", sqlContract)
    nonCamp = msrContract.count() > 0
    msrContract.close()
    
    # Process each invoice line
    i = 0
    mbRemIvLine = mbSetRemIvLine.getMbo(i)
    while mbRemIvLine is not None:
        
        isLabor = False
        if nonCamp:
            isLabor = mbRemIvLine.getString("invoicelin1").upper() == "LABOR"
        
        contractSet = mbRemIvLine.getMboSet("CONTRACTREF")
        
        # Skip if no contract
        if contractSet.isEmpty():
            contractSet.close()
            i += 1
            mbRemIvLine = mbSetRemIvLine.getMbo(i)
            continue
        
        # Skip if not a LABOR contract
        if mbRemIvLine.isNull("CONTRACTREFNUM") or \
           contractSet.getMbo(0) is None or \
           contractSet.getMbo(0).getString("CONTRACTTYPE") != "LABOR":
            contractSet.close()
            i += 1
            mbRemIvLine = mbSetRemIvLine.getMbo(i)
            continue
        
        # Get PO line
        mbSetRemPOLine = mbRemIvLine.getMboSet("POLINE")
        mbRemPOLine = mbSetRemPOLine.getMbo(0)
        
        # Process if receipt not required
        if mbSetRemPOLine is not None and mbRemPOLine is not None and \
           not mbRemPOLine.getBoolean("RECEIPTREQD"):
            
            lineType = mbRemIvLine.getString("LINETYPE")
            
            # Handle ITEM/MATERIAL line types
            if lineType == "ITEM" or lineType == "MATERIAL":
                invoiceCostSet = mbRemIvLine.getMboSet("INVOICECOST")
                invoiceCost = invoiceCostSet.getMbo(0)
                
                mbSetRemMatRec = mbo.getMboSet("TMG_CLRMATRECTRANS")
                mbRemMatRec = mbSetRemMatRec.add(2)
                
                # Set issue type first (TR 17935)
                mbRemMatRec.setValue("ISSUETYPE", "INVOICE", MboConstants.NOACCESSCHECK)
                
                # Set PO information
                mbRemMatRec.setValue("PONUM", mbRemIvLine.getString("PONUM"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("POLINENUM", mbRemIvLine.getString("POLINENUM"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("CONVERSION", mbRemIvLine.getDouble("CONVERSION"), MboConstants.NOACCESSCHECK)
                
                # Set receipt quantity (negative for WAPPR/CANCEL)
                if desiredStatus == "WAPPR" or desiredStatus == "CANCEL":
                    mbRemMatRec.setValue("RECEIPTQUANTITY", -mbRemIvLine.getDouble("INVOICEQTY"), MboConstants.NOACCESSCHECK)
                else:
                    mbRemMatRec.setValue("RECEIPTQUANTITY", mbRemIvLine.getDouble("INVOICEQTY"), MboConstants.NOACCESSCHECK)
                
                # Set site and cost
                mbRemMatRec.setValue("POSITEID", mbRemPOLine.getString("SITEID"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("UNITCOST", mbRemIvLine.getString("unitcost"), MboConstants.NOACCESSCHECK)
                
                # Set work order reference
                wonum = invoiceCost.getString("refwo")
                mbRemMatRec.setValue("REFWO", wonum, MboConstants.NOVALIDATION)  # NOACCESSCHECK
                mbRemMatRec.setValue("WONUM", wonum, MboConstants.NOVALIDATION)  # NOACCESSCHECK
                
                # Set WO reference object if exists (TR 21317)
                if not mbRemMatRec.isNull("refwo"):
                    woMbo = mbo.getWOReference(mbRemMatRec.getString("wonum"))
                    mbRemMatRec.setWOReference(woMbo)
                
                # Set GL accounts
                mbRemMatRec.setValue("gldebitacct", invoiceCost.getString("gldebitacct"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("glcreditacct", invoiceCost.getString("glcreditacct"), MboConstants.NOACCESSCHECK)
                
                # Set invoice number
                mbRemMatRec.setValue("invoicenum", mbRemIvLine.getString("invoicenum"), MboConstants.NOVALIDATION)
                
                # Set tax codes
                mbRemMatRec.setValue("tax1code", mbRemIvLine.getString("tax1code"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("tax2code", mbRemIvLine.getString("tax2code"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("tax3code", mbRemIvLine.getString("tax3code"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("tax4code", mbRemIvLine.getString("tax4code"), MboConstants.NOACCESSCHECK)
                mbRemMatRec.setValue("tax5code", mbRemIvLine.getString("tax5code"), MboConstants.NOACCESSCHECK)
                
                # Calculate loaded cost including taxes (TR 18690)
                loadedcost = mbRemMatRec.getDouble("LINECOST")
                for counter in range(1, 6):
                    taxname = "tax" + str(counter)
                    loadedcost += mbRemMatRec.getDouble(taxname)
                
                mbRemMatRec.setValue("LOADEDCOST", loadedcost, MboConstants.NOACCESSCHECK)
                
                # Create invoice match line (PPM 31656)
                invoiceCost.writeToInvoiceMatch(mbRemMatRec)
                
                invoiceCostSet.close()
                mbSetRemMatRec.close()
            
            # Handle SERVICE/STDSERVICE line types (non-LABOR)
            elif (lineType == "SERVICE" or lineType == "STDSERVICE") and not isLabor:
                invoiceCostSet = mbRemIvLine.getMboSet("INVOICECOST")
                invoiceCost = invoiceCostSet.getMbo(0)
                
                mbSetRemServRec = mbo.getMboSet("TMG_CLRSERVRECTRANS")
                mbRemServRec = mbSetRemServRec.add(2)
                
                # Set change tracking (CC4778243-1)
                mbRemServRec.setValue("changedate", MXServer.getMXServer().getDate(), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("changeby", mbo.getUserInfo().getUserName(), MboConstants.NOACCESSCHECK)
                
                # Set issue type first (TR 17935)
                mbRemServRec.setValue("ISSUETYPE", "INVOICE", MboConstants.NOACCESSCHECK)
                
                # Set PO information
                mbRemServRec.setValue("PONUM", mbRemIvLine.getString("PONUM"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("POLINENUM", mbRemIvLine.getString("POLINENUM"), MboConstants.NOACCESSCHECK)
                
                # Set quantity (negative for WAPPR/CANCEL)
                if desiredStatus == "WAPPR" or desiredStatus == "CANCEL":
                    mbRemServRec.setValue("QTYTORECEIVE", -mbRemIvLine.getDouble("INVOICEQTY"), MboConstants.NOACCESSCHECK)
                else:
                    mbRemServRec.setValue("QTYTORECEIVE", mbRemIvLine.getDouble("INVOICEQTY"), MboConstants.NOACCESSCHECK)
                
                # Set work order reference
                wonum = invoiceCost.getString("refwo")
                mbRemServRec.setValue("REFWO", wonum, MboConstants.NOVALIDATION)  # NOACCESSCHECK
                mbRemServRec.setValue("WONUM", wonum, MboConstants.NOVALIDATION)  # NOACCESSCHECK
                
                # Set WO reference and update service cost (TR 21317, CC5044982-12)
                if not mbRemServRec.isNull("refwo"):
                    woMbo = mbo.getWOReference(mbRemServRec.getString("wonum"))
                    mbRemServRec.setWOReference(woMbo)
                    
                    if woMbo is not None:
                        woMbo.incrActServCost(mbRemIvLine.getDouble("LINECOST"))
                
                # Set GL accounts
                mbRemServRec.setValue("gldebitacct", invoiceCost.getString("gldebitacct"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("glcreditacct", invoiceCost.getString("glcreditacct"), MboConstants.NOACCESSCHECK)
                
                # Set invoice and site
                mbRemServRec.setValue("INVOICENUM", mbRemIvLine.getString("INVOICENUM"), MboConstants.NOVALIDATION)
                mbRemServRec.setValue("POSITEID", mbRemPOLine.getString("SITEID"), MboConstants.NOACCESSCHECK)
                
                # Set costs and exchange rate
                mbRemServRec.setValue("currencyunitcost", mbRemIvLine.getString("UNITCOST"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("currencylinecost", mbRemIvLine.getDouble("LINECOST"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("PRORATECOST", mbRemIvLine.getDouble("PRORATECOST"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("EXCHANGERATE2", mbo.getString("EXCHANGERATE2"), MboConstants.NOACCESSCHECK)
                
                # Set tax codes
                mbRemServRec.setValue("tax1code", mbRemIvLine.getString("tax1code"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("tax2code", mbRemIvLine.getString("tax2code"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("tax3code", mbRemIvLine.getString("tax3code"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("tax4code", mbRemIvLine.getString("tax4code"), MboConstants.NOACCESSCHECK)
                mbRemServRec.setValue("tax5code", mbRemIvLine.getString("tax5code"), MboConstants.NOACCESSCHECK)
                
                # Calculate loaded cost including taxes (TR 18692)
                loadedcost = mbRemServRec.getDouble("LINECOST")
                for counter in range(1, 6):
                    taxname = "tax" + str(counter)
                    loadedcost += mbRemServRec.getDouble(taxname)
                
                mbRemServRec.setValue("LOADEDCOST", loadedcost, MboConstants.NOACCESSCHECK)
                
                # Create invoice match line (PPM 31656)
                invoiceCost.writeToInvoiceMatch(mbRemServRec)
                
                invoiceCostSet.close()
                mbSetRemServRec.close()
        
        # Close PO line set and contract set
        mbSetRemPOLine.close()
        contractSet.close()
        
        i += 1
        mbRemIvLine = mbSetRemIvLine.getMbo(i)
    
    # Save and close invoice line set (TR 21685)
    mbSetRemIvLine.save(11)  # NOACCESSCHECK
    mbSetRemIvLine.close()

logger.debug(className + ": Exiting doCLRProcess")


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INVOICE.ACT.DOCLRPROCESS",
    "description": "Invoice DOCLRPROCESS action - Process CLR invoice receipts and status changes",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVOICE_ACT_DOCLRPROCESS",
            "launchPointType": "ACTION",
            "active": True,
            "description": "Process CLR invoice with material and service receipts",
            "objectName": "INVOICE",
            "action": "DOCLRPROCESS"
        }
    ],
    "scriptVariables": [
        {
            "varname": "desiredStatus",
            "vartype": "IN",
            "description": "Target invoice status (e.g., APPR, PAID)",
            "bindingType": "INPARAM",
            "bindingValue": "desiredStatus",
            "noAccessCheck": False,
            "noValidation": False
        }
    ]
}
