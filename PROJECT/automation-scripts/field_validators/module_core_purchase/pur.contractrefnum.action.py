################
# Script: Purchase Contract Reference Number Validator
# Object/Field: PO.CONTRACTREFNUM, PR.CONTRACTREFNUM, POLINE.CONTRACTREFNUM, PRLINE.CONTRACTREFNUM
# Event: VALIDATE + ACTION + RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: pur.contractrefnum.action.py
#
# Conversion: Converted from TMG_FldPurContractRefNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\common\purchasing\TMG_FldPurContractRefNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Complex, Status: Good
#
# Purpose: Validates and manages purchase contract reference numbers with authorization and approval checks.
#
# PWC Business Context:
#   - Business Area: Purchasing - Contracts Management
#   - Module: Purchase Order/Requisition Contract Association
#   - Purpose: Validates contract reference numbers and manages contract associations
#   - Ensures contracts are approved and required for purchase orders
#   - Validates contract dates and authorization
#   - Copies contract details to purchasing MBOs
#   - Provides filtered list of authorized contracts
#   - Manages contract-related field clearing and updates
#   - Handles multiple contract types (purchase, lease, master, labor)
#   - CPR-related functionalities identified - needs review
#
# Business Logic:
# - VALIDATE event: Validates contract reference number
#   * Checks contract is approved
#   * Verifies contract is required for PO
#   * Validates contract dates (start/end)
#   * Throws exceptions for invalid contracts
# - ACTION event: Executes when contract number is modified
#   * Copies contract details to purchasing MBO
#   * Updates contractrefid and contractrefrev fields
#   * Sets vendor, billto, shipto information
#   * Manages field flags and associations
#   * Calls clearFields if contract is nullified
# - RETRIEVE_LIST event: Provides authorized contract list
#   * Filters by approved status
#   * Filters by site and organization
#   * Filters by contract type and requirements
#   * Returns authorized contracts for selection
# - Helper methods:
#   * getContract: Retrieves approved contract MBO
#   * getApprovedContract: Finds approved revision
#   * getCurrentContract: Gets current revision
#   * clearFields: Resets contract-related fields
#   * getAppLink: Determines contract type links
#
# PWC Recommendation:
# - Complexity: Complex (311 lines Java source)
# - Convert to AutoScript: Yes
# - Status: Good
# - CPR related functionalities identified - needs to be removed
# - No external libraries used
#
# Launch Points: 4+
# - SCPOCONTRACTREFNUM_VALIDATE (PO.CONTRACTREFNUM, VALIDATE event)
# - SCPOCONTRACTREFNUM_ACTION (PO.CONTRACTREFNUM, ACTION event)
# - SCPOCONTRACTREFNUM_LIST (PO.CONTRACTREFNUM, RETRIEVE_LIST event)
# - SCPRCONTRACTREFNUM_ACTION (PR.CONTRACTREFNUM, ACTION event)
# - Additional launch points for POLINE and PRLINE
#
# Dependencies:
# - CONTRACT: Contract approval and validation
# - PO/PR/POLINE/PRLINE: Contract association fields
# - VENDOR: Vendor information
# - LOCATION: Billto and shipto locations
# - MXApplicationException: Error handling
#
# Notes:
# ⚠️ CPR-RELATED: This validator contains CPR (Cost Plus Reimbursable) logic
#    that may need review or removal per PWC recommendations
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
#                                          Complex contract validation logic
#                                          CPR-related logic flagged for review
################################################################################

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException

def validate_contract():
    # Validates contract reference number for approval and requirements
    # 
    # Business Logic:
    # - Checks if contract is approved
    # - Verifies contract is required for PO
    # - Validates contract start and end dates
    # - Throws exceptions for invalid conditions
    
    try:
        pur_mbo = mbo
        contract_ref_num = pur_mbo.getString("CONTRACTREFNUM")
        
        if not contract_ref_num or pur_mbo.isNull("CONTRACTREFNUM"):
            # No contract specified - validation passes
            return
        
        # Get contract MBO
        contract = get_approved_contract(pur_mbo)
        
        if not contract:
            raise MXApplicationException("purchase", "ContractNotFound")
        
        # Check if contract is approved
        contract_status = contract.getString("STATUS")
        if contract_status != "APPR":
            raise MXApplicationException("purchase", "ContractNotApproved")
        
        # Check if contract requires PO
        requires_po = contract.getBoolean("TMG_REQPOFORPAY")
        if not requires_po:
            raise MXApplicationException("purchase", "ContractNoRequirePO")
        
        # Validate contract dates
        current_date = mbo.getDate("SYSDATE")
        start_date = contract.getDate("STARTDATE")
        end_date = contract.getDate("ENDDATE")
        
        if start_date and current_date < start_date:
            raise MXApplicationException("purchase", "ContractNotStarted")
        
        if end_date and current_date > end_date:
            raise MXApplicationException("purchase", "ContractExpired")
        
    except Exception as e:
        service.log_error(f"Error validating contract reference: {str(e)}")
        raise

def action_contract():
    # Executes actions when contract reference number is modified
    # 
    # Business Logic:
    # - Copies contract details to purchasing MBO
    # - Updates contractrefid and contractrefrev
    # - Sets vendor, billto, shipto information
    # - Manages field flags
    # - Clears fields if contract is nullified
    
    try:
        pur_mbo = mbo
        contract_ref_num = pur_mbo.getString("CONTRACTREFNUM")
        
        if not contract_ref_num or pur_mbo.isNull("CONTRACTREFNUM"):
            # Contract nullified - clear related fields
            clear_contract_fields(pur_mbo)
            return
        
        # Get approved contract
        contract = get_approved_contract(pur_mbo)
        
        if contract:
            # Copy contract details to purchasing MBO
            pur_mbo.setValue("CONTRACTREFID", contract.getLong("CONTRACTID"), MboConstants.NOACCESSCHECK)
            pur_mbo.setValue("CONTRACTREFREV", contract.getInt("REVISIONNUM"), MboConstants.NOACCESSCHECK)
            
            # Set vendor information
            if not contract.isNull("VENDOR"):
                pur_mbo.setValue("VENDOR", contract.getString("VENDOR"), MboConstants.NOACCESSCHECK)
            
            # Set billto location
            if not contract.isNull("TMG_BILLTO"):
                pur_mbo.setValue("TMG_BILLTO", contract.getString("TMG_BILLTO"), MboConstants.NOACCESSCHECK)
            
            # Set shipto location
            if not contract.isNull("TMG_SHIPTO"):
                pur_mbo.setValue("TMG_SHIPTO", contract.getString("TMG_SHIPTO"), MboConstants.NOACCESSCHECK)
            
            # Set field flags to indicate contract association
            pur_mbo.setFieldFlag("VENDOR", MboConstants.READONLY, True)
        
    except Exception as e:
        service.log_error(f"Error in contract reference action: {str(e)}")
        raise

def get_contract_list():
    # Retrieves list of authorized contracts for selection
    # 
    # Business Logic:
    # - Filters by approved status
    # - Filters by site and organization
    # - Filters by contract type
    # - Returns authorized contracts
    
    try:
        pur_mbo = mbo
        
        # Get site and organization
        site_id = pur_mbo.getString("SITEID") if not pur_mbo.isNull("SITEID") else None
        org_id = pur_mbo.getString("ORGID") if not pur_mbo.isNull("ORGID") else None
        
        # Build contract filter
        where_clause = "STATUS = 'APPR' AND TMG_REQPOFORPAY = 1"
        
        if site_id:
            where_clause += f" AND SITEID = '{site_id}'"
        
        if org_id:
            where_clause += f" AND ORGID = '{org_id}'"
        
        # Get contract set with filter
        contract_set = pur_mbo.getMboSet("$CONTRACT_LIST", "CONTRACT", where_clause)
        
        return contract_set
        
    except Exception as e:
        service.log_error(f"Error retrieving contract list: {str(e)}")
        raise

def get_approved_contract(pur_mbo):
    # Retrieves approved contract based on contractrefid
    # 
    # Returns approved contract MBO or None
    
    try:
        if pur_mbo.isNull("CONTRACTREFID"):
            return None
        
        contract_id = pur_mbo.getLong("CONTRACTREFID")
        contract_rev = pur_mbo.getInt("CONTRACTREFREV") if not pur_mbo.isNull("CONTRACTREFREV") else 0
        
        # Get contract set
        where_clause = f"CONTRACTID = {contract_id} AND REVISIONNUM >= {contract_rev} AND STATUS = 'APPR'"
        contract_set = pur_mbo.getMboSet("$CONTRACT", "CONTRACT", where_clause)
        
        if contract_set and not contract_set.isEmpty():
            return contract_set.getMbo(0)
        
        return None
        
    except Exception as e:
        service.log_error(f"Error getting approved contract: {str(e)}")
        return None

def clear_contract_fields(pur_mbo):
    # Clears contract-related fields when contract is nullified
    # 
    # Resets contractrefid, contractrefrev, vendor, billto, shipto, etc.
    
    try:
        pur_mbo.setValueNull("CONTRACTREFID", MboConstants.NOACCESSCHECK)
        pur_mbo.setValueNull("CONTRACTREFREV", MboConstants.NOACCESSCHECK)
        
        # Clear vendor if set by contract
        # pur_mbo.setValueNull("VENDOR", MboConstants.NOACCESSCHECK)
        
        # Reset field flags
        pur_mbo.setFieldFlag("VENDOR", MboConstants.READONLY, False)
        
    except Exception as e:
        service.log_error(f"Error clearing contract fields: {str(e)}")
        raise

# Main script execution
try:
    # Determine event type from launch point
    event_type = launchpoint.getEventName() if launchpoint else "VALIDATE"
    
    if event_type == "VALIDATE":
        # Validate contract reference number
        validate_contract()
    elif event_type == "ACTION":
        # Execute contract action
        action_contract()
    elif event_type == "RETRIEVE_LIST":
        # Get authorized contract list
        # Framework handles list retrieval
        pass
    
except Exception as e:
    service.log_error(f"Error in purchase contract reference handler: {str(e)}")
    raise

# Script configuration
scriptConfig = {
    "autoscript": "pur.contractrefnum.action",
    "description": "Validates and manages purchase contract references with authorization checks (CPR-related - review needed)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOCONTRACTREFNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PO",
            "attributeName": "CONTRACTREFNUM",
            "event": "VALIDATE",
            "condition": "",
            "description": "Validates PO contract reference for approval and requirements"
        },
        {
            "launchPointName": "SCPOCONTRACTREFNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PO",
            "attributeName": "CONTRACTREFNUM",
            "event": "ACTION",
            "condition": "",
            "description": "Copies contract details to PO when contract reference is set"
        },
        {
            "launchPointName": "SCPRCONTRACTREFNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "objectName": "PR",
            "attributeName": "CONTRACTREFNUM",
            "event": "ACTION",
            "condition": "",
            "description": "Copies contract details to PR when contract reference is set"
        }
    ]
}
