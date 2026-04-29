################
# Script: Invoice Line Contract Reference Number Configuration
# Object/Field: INVOICELINE.CONTRACTREFNUM
# Event: INIT
#
# Author: SDK Conversion Tool
#
# Naming Convention: invoiceline.contractrefnum.validate.py
#
# Conversion: Converted from TMG_FldInvoiceLineContractRefNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\invoice\TMG_FldInvoiceLineContractRefNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Low, Status: Good
#
# Purpose: Validates contract reference on invoice lines. Sets list criteria and
#          relationship for contract lookup. Filters to allowed contract types.
#
# Business Logic:
# - Sets list criteria to filter contracts by allowed types
# - Establishes relationship to CONTRACT object
# - Translates contract type domain values for multi-language support
# - Invoice lines can reference: WARRANTY, SERVICE, LEASE, RENTAL, BLANKET, PURCHASE, PRICE, LABOR
# - Uses external list for status and type translations
# - Invoice line flexibility - supports multiple contract types
# - Lookup filtering - restricts to valid contract types only
#
# PWC Recommendation:
# - Complexity: Low
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Invoice line contract reference configuration
#
# Launch Points: 1
# - SCINVLINECONTRACTREFNUM_INIT (INVOICELINE.CONTRACTREFNUM, INIT event)
#
# Dependencies: CONTRACTTYPE domain translation
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldInvoiceLineContractRefNum.java
################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.invoiceline.contractrefnum")

try:
    # Get the MboValue and invoice line MBO
    mbo_value = mbo
    invoiceline_mbo = mbo_value.getMbo()
    
    logger.debug("=== Invoice Line Contract Reference INIT ===")
    
    # Get field name
    field_name = mbo_value.getName()
    
    logger.debug("Field name: {}".format(field_name))
    
    # Define allowed contract types for invoice lines
    type_array = [
        "WARRANTY", 
        "SERVICE", 
        "LEASE", 
        "RENTAL", 
        "BLANKET",
        "PURCHASE", 
        "PRICE", 
        "LABOR"
    ]
    
    # Get translator for domain value conversion
    translator = mbo_value.getTranslator()
    
    # Convert internal type array to external list (for multi-language support)
    type_list = translator.toExternalList("CONTRACTTYPE", type_array)
    
    logger.debug("Allowed contract types: {}".format(type_list))
    
    # Set list criteria - filters contract lookup to allowed types only
    list_criteria = "contracttype in ({})".format(type_list)
    
    mbo_value.setListCriteria(list_criteria)
    
    logger.debug("Set list criteria: {}".format(list_criteria))
    
    # Set relationship to CONTRACT object
    # Links INVOICELINE.contractrefnum to CONTRACT.contractnum
    relationship_where = "contractnum = :{}".format(field_name)
    
    mbo_value.setRelationship("Contract", relationship_where)
    
    logger.debug("Set relationship: Contract where {}".format(relationship_where))
    
    # Set error message for invalid contract number
    mbo_value.setErrorMessage("contract", "notvalidcontractnum")
    
    logger.debug("=== Invoice Line Contract Reference INIT Complete ===")
    
except Exception as e:
    logger.error("Error in Invoice Line Contract Reference INIT: {}".format(str(e)))
    # Don't raise - allow field to initialize with defaults

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invoiceline.contractrefnum.validate",
    "description": "Configure invoice line contract reference lookup and validation",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVLINECONTRACTREFNUM_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Set list criteria for invoice line contract reference",
            "objectName": "INVOICELINE",
            "attributeName": "CONTRACTREFNUM",
            "event": "INIT"
        }
    ]
}
