################
# Script: Invoice Contract Reference Number Validation
# Object/Field: INVOICE.CONTRACTREFNUM
# Event: VALIDATE
#
# Author: SDK Conversion Tool
#
# Naming Convention: invoice.contractrefnum.validate.py
#
# Conversion: Converted from TMG_FldInvoiceContractRefNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\invoice\TMG_FldInvoiceContractRefNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: High, Status: Good
#
# Purpose: Validates contract reference on invoices. Ensures contract is approved,
#          checks contract type compatibility (not MASTER), validates PO requirements,
#          and verifies contract date validity.
#
# Business Logic:
# - Contract must be in APPR (approved) status
# - Cannot invoice against MASTER contracts directly
# - Purchase contracts requiring POs cannot be invoiced directly
# - Lease/Rental/Warranty/Service contracts must have payment schedules
# - Contract dates must be valid (current date within start/end)
# - Validates contract type compatibility with invoice
# - LABOR contracts allowed (ALM 1030)
# - Financial integrity - prevents invalid invoice-contract associations
# - Compliance - enforces contract approval and type rules
#
# PWC Recommendation:
# - Complexity: High
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Invoice-to-contract relationship validation
#
# Launch Points: 1
# - SCINVOICECONTRACTREFNUM_VALIDATE (INVOICE.CONTRACTREFNUM, VALIDATE event)
#
# Dependencies: CONTRACT, PURCHVIEW relationships, domain translations
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldInvoiceContractRefNum.java (SC-V.11, TR_11983, ALM 1030)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.util import MXApplicationException
from psdi.app.contract import ContractRemote

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.invoice.contractrefnum")

try:
    # Get the MboValue and invoice MBO
    mbo_value = mbo
    invoice_mbo = mbo_value.getMbo()
    
    # If contract ref is null, skip validation
    if mbo_value.isNull():
        logger.debug("Contract reference is null - skipping validation")
        scriptExit()
    
    logger.debug("=== Invoice Contract Reference Validation ===")
    
    contract_ref_num = mbo_value.getString()
    contract_ref_id = invoice_mbo.getString("contractrefid") if not invoice_mbo.isNull("contractrefid") else None
    
    logger.debug("Validating contract: {}, ID: {}".format(contract_ref_num, contract_ref_id))
    
    # Get approved contract
    translator = mbo_value.getTranslator()
    appr_status = translator.toExternalList("CONTRACTSTATUS", "APPR", invoice_mbo)
    
    logger.debug("Approved status list: {}".format(appr_status))
    
    # Build query for approved contract
    sqf = SqlFormat(invoice_mbo, "contractid = :1 and status in (" + appr_status + ")")
    sqf.setObject(1, "CONTRACT", "contractid", contract_ref_id)
    
    contract_set = invoice_mbo.getMboSet("$findcontract", "CONTRACT", sqf.format())
    contract_mbo = contract_set.getMbo(0)
    
    # Check if contract exists and is approved
    if contract_mbo is None:
        logger.error("Contract {} not found or not approved".format(contract_ref_num))
        raise MXApplicationException("po", "contractnotapproved")
    
    logger.debug("Contract found and approved")
    
    # Get contract type
    contract_type = contract_mbo.getString("contracttype")
    internal_type = translator.toInternalString("CONTRACTTYPE", contract_type)
    
    logger.debug("Contract type: {} (internal: {})".format(contract_type, internal_type))
    
    # Validation Rule 1: Cannot invoice MASTER contracts
    if internal_type.equalsIgnoreCase("MASTER"):
        logger.error("Cannot invoice MASTER contract")
        raise MXApplicationException("invoice", "notlabormaster")
    
    # Validation Rule 2: Purchase-type contracts
    if internal_type.equalsIgnoreCase("PURCHASE") or \
       internal_type.equalsIgnoreCase("PRICE") or \
       internal_type.equalsIgnoreCase("BLANKET") or \
       internal_type.equalsIgnoreCase("SWLICENSE"):
        
        logger.debug("Validating purchase-type contract")
        
        # Check if PO is required
        if contract_mbo.getBoolean("porequired"):
            logger.error("Purchase contract requires PO - cannot invoice directly")
            raise MXApplicationException("invoice", "ponotrequired")
        
        # Check if releases are required
        purchview_set = contract_mbo.getMboSet("PURCHVIEW")
        
        if not purchview_set.isEmpty():
            purchview_mbo = purchview_set.getMbo(0)
            
            if purchview_mbo.getBoolean("createrel"):
                logger.error("Contract requires release creation")
                raise MXApplicationException("po", "createrelfalse")
    
    # Validation Rule 3: Lease/Rental/Warranty/Service contracts
    elif internal_type.equalsIgnoreCase("LEASE") or \
         internal_type.equalsIgnoreCase("RENTAL") or \
         internal_type.equalsIgnoreCase("WARRANTY") or \
         internal_type.equalsIgnoreCase("SERVICE"):
        
        logger.debug("Validating lease/warranty/service contract")
        
        # Must have payment schedule
        if not contract_mbo.getBoolean("paymentsched"):
            logger.error("Contract requires payment schedule")
            raise MXApplicationException("invoice", "paymentschedtrue")
    
    # ALM 1030: LABOR contracts are allowed (no additional checks)
    elif internal_type.equalsIgnoreCase("LABOR"):
        logger.debug("Labor contract - validation passed")
    
    # Validation Rule 4: Date validation (all contract types)
    logger.debug("Validating contract dates")
    
    # Cast to ContractRemote to call validateDates
    if isinstance(contract_mbo, ContractRemote):
        contract_mbo.validateDates()
        logger.debug("Contract date validation passed")
    
    logger.debug("=== Contract Reference Validation Complete ===")
    
except MXApplicationException:
    # Re-raise application exceptions
    raise
    
except Exception as e:
    logger.error("Error validating invoice contract reference: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invoice.contractrefnum.validate",
    "description": "Validate invoice contract reference and compatibility",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVOICECONTRACTREFNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate contract is approved and compatible with invoice",
            "objectName": "INVOICE",
            "attributeName": "CONTRACTREFNUM",
            "event": "VALIDATE"
        }
    ]
}
