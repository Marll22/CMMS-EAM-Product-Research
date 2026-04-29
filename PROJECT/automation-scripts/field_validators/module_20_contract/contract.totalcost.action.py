################
# Script: Contract Total Cost ACTION - Cost Aggregation and Currency Conversion
# Object/Field: CONTRACT.TOTALCOST
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: contract.totalcost.action.py
#
# Conversion: Converted from TMG_FldCommonContractTotalCost.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\common\TMG_FldCommonContractTotalCost.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Calculate total contract cost from line items with currency conversion.
#          Recalculates and updates total cost based on current contract lines.
#
# Business Logic:
# - Sums CONTRACTLINE.linecost for all non-deleted lines
# - For contracts with revision numbers: uses specific revision lines
# - For contracts without revision: queries all lines by contractnum + orgid
# - Converts total to base currency using exchange rate at current date
# - Updates both TOTALCOST (contract currency) and base TOTALCOST fields
# - Initializes value of total cost field when new contract record created
# - Executes actions when field value changed or specific events triggered
# - Calculates total cost by summing costs of all associated contract lines
# - Converts total to base currency for accurate financial overview
# - Financial accuracy - ensures contract totals match line items
# - Multi-currency support for international contracts
# - Financial reporting - base currency totals for consolidated reporting
#
# PWC Recommendation:
# - Complexity: Complex
# - Convert to AutoScript: Partially
# - Status: Good
# - Additional Comments: None
# - Business Case: Automatic contract total cost calculation and currency conversion
#
# Launch Points: 1
# - SCCONTRACTTOTALCOST_ACTION (CONTRACT.TOTALCOST, ACTION event)
#
# Dependencies: CONTRACTLINE, CURRENCY service for exchange rates
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldCommonContractTotalCost.java (Defects 4124, 7420, 016743)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.contract.totalcost")

try:
    # Get the MBO value and MBO
    mbo_value = mbo
    contract_mbo = mbo_value.getMbo()
    
    logger.debug("=== Contract Total Cost Calculation ===")
    
    contract_num = contract_mbo.getString("contractnum") if not contract_mbo.isNull("contractnum") else "NEW"
    logger.debug("Contract: {}".format(contract_num))
    
    total_cost = 0.0
    
    # Determine which contract lines to use based on revision number
    if mbo_value.getMboValue("REVISIONNUM").isNull():
        # No specific revision - query all lines for this contract and org
        logger.debug("No revision number - querying all contract lines")
        
        sqf = SqlFormat(contract_mbo, "contractnum=:contractnum and orgid=:orgid")
        contractline_set = contract_mbo.getMboSet("$purchcont", "CONTRACTLINE", sqf.format())
    else:
        # Specific revision - use standard relationship
        logger.debug("Using revision-specific contract lines")
        contractline_set = contract_mbo.getMboSet("CONTRACTLINE")
    
    # Sum line costs from all non-deleted contract lines
    if not contractline_set.isEmpty():
        logger.debug("Processing contract lines...")
        
        for j in range(contractline_set.count()):
            contractline_mbo = contractline_set.getMbo(j)
            
            if contractline_mbo is not None and not contractline_mbo.toBeDeleted():
                line_cost = contractline_mbo.getDouble("LINECOST")
                total_cost += line_cost
                logger.debug("Line {}: cost = {}".format(j, line_cost))
        
        logger.debug("Total cost (contract currency): {}".format(total_cost))
        
        # Set the total cost value (contract currency)
        mbo_value.setValue(total_cost, 
                          MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Calculate base currency total cost
        currency_service = MXServer.getMXServer().lookup("CURRENCY")
        
        contract_currency = contract_mbo.getString("currencycode")
        org_id = contract_mbo.getString("orgid")
        user_info = contract_mbo.getUserInfo()
        current_date = MXServer.getMXServer().getDate()
        
        # Get base currency for this organization
        base_currency = currency_service.getBaseCurrency1(org_id, user_info)
        
        logger.debug("Converting from {} to {} (base)".format(contract_currency, base_currency))
        
        # Get exchange rate
        exchange_rate = currency_service.getCurrencyExchangeRate(
            user_info, 
            contract_currency,
            base_currency,
            current_date,
            org_id
        )
        
        logger.debug("Exchange rate: {}".format(exchange_rate))
        
        # Calculate base currency total
        total_base_cost = total_cost * exchange_rate
        
        logger.debug("Total cost (base currency): {}".format(total_base_cost))
        
        # Set base currency total cost
        contract_mbo.setValue("TOTALCOST", total_base_cost,
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    else:
        # No contract lines - set total to zero
        logger.debug("No contract lines found - setting total cost to 0.0")
        
        mbo_value.setValue(0.0,
                          MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        mbo_value.getMboValue("TOTALCOST").setValue(0.0,
                                                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug("=== Contract Total Cost Calculation Complete ===")
    
except Exception as e:
    logger.error("Error calculating contract total cost: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "contract.totalcost.action",
    "description": "Calculate total contract cost from contract lines",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTRACTTOTALCOST_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Calculate total cost by summing contract line costs",
            "objectName": "CONTRACT",
            "attributeName": "TOTALCOST",
            "event": "ACTION"
        }
    ]
}
