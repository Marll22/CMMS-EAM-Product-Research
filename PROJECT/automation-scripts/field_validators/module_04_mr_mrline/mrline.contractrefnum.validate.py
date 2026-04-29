################################################################################
# Script: mrline.contractrefnum.validate.py
# Description: Field validator for MRLINE.CONTRACTREFNUM attribute
#              Validates contract reference and manages contract-related fields
#
# PWC Business Context:
#   - Business Area: Contract Management within Procurement (Purchasing)
#   - Module: Material Request (MR) Line Contract Integration
#   - Purpose: Validates contract references are approved and authorized,
#     manages contract-based pricing, and enforces contract line restrictions
#   - Critical for contract compliance and financial accuracy
#   - Ensures MRs reference valid contracts (PURCHASE, PRICE, BLANKET types only)
#
# Business Logic:
#   - Validates contract is approved and authorized for site/org
#   - Checks contract type (PURCHASE, PRICE, BLANKET only)
#   - Validates item is on contract line or contract allows adding lines
#   - Sets unit cost from contract line when item matches
#   - Manages store location field readonly state
#   - Clears dependent fields when contract is cleared
#   - Enforces "addlinesonuse" contract flag for flexibility
#
# Launch Points:
#   1. SCMRLINECONTRACTREF_VALIDATE (MRLINE.CONTRACTREFNUM, VALIDATE)
#   2. SCMRLINECONTRACTREF_ACTION (MRLINE.CONTRACTREFNUM, ACTION)
#   3. SCMRLINECONTRACTREF_INIT (MRLINE.CONTRACTREFNUM, INITIALIZE_VALUE)
#
# History:
#   Date       Developer  Description
#   ---------- ---------- -------------------------------------------------------
#   2025-01-18 SDK        Converted from TMG_FldContractRefNum.java (CC4932686-1)
#
################################################################################

from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")

try:
    ############################################################################
    # Helper Functions
    ############################################################################
    
    def get_contract(mrline):
        """Get the approved contract for the selected contract reference"""
        siteid = mrline.getString("SITEID")
        orgid = mrline.getString("ORGID")
        contractid = mrline.getString("CONTRACTREFID")
        
        # Build SQL to find approved contract authorized for this site/org
        sql = (
            "contractnum in ("
            "select contractnum from contractauth "
            "where authsiteid = '" + siteid.upper() + "' "
            "and authorgid = '" + orgid.upper() + "'"
            ") "
            "and contractid = '" + contractid + "' "
            "and status = 'APPR'"
        )
        
        contract_set = mrline.getMboSet("$findcontract", "CONTRACT", sql)
        contract_set.setOrderBy("revisionnum desc")
        
        contract = None
        if not contract_set.isEmpty():
            contract = contract_set.getMbo(0)
        
        return contract
    
    def clear_contract_fields(mrline):
        """Clear contract-related fields"""
        mrline.setValueNull("CONTRACTREFID", 2)  # NOACCESSCHECK = 2
        mrline.setValueNull("CONTRACTREFREV", 2)
        mrline.setValueNull("VENDOR", 2)
        mrline.setFieldFlag("STORELOC", 7, False)  # READONLY = 7
    
    ############################################################################
    # Main script logic
    ############################################################################
    
    # Get the MR line Mbo
    mrline = mbo
    
    # Determine which event triggered this script
    if launchpoint is not None:
        event_type = launchpoint.getEventType()
    else:
        event_type = None
    
    # INITIALIZE event - enable dependent fields
    if event_type == "INIT" or event_type is None:
        mrline.setFieldFlag("CONTRACTREFREV", 7, False)  # READONLY = 7, False = editable
        mrline.setFieldFlag("CONTRACTREFID", 7, False)
    
    # VALIDATE event
    if event_type == "VALIDATE" or event_type is None:
        # If contract reference is null, skip validation
        if mrline.isNull("CONTRACTREFNUM"):
            # Validation passes for null value
            pass
        else:
            # Get the contract
            contract = get_contract(mrline)
            
            if contract is None:
                from psdi.util import MXApplicationException
                raise MXApplicationException("po", "contractnotapproved")
            
            # Check contract type - must be PURCHASE, PRICE, or BLANKET
            contract_type = contract.getString("CONTRACTTYPE")
            
            valid_types = ["PURCHASE", "PRICE", "BLANKET"]
            if contract_type not in valid_types:
                from psdi.util import MXApplicationException
                raise MXApplicationException("contract", "notvalidcontracttype")
            
            # Get purchase view to check addlinesonuse flag
            purchview_set = contract.getMboSet("PURCHVIEW")
            if not purchview_set.isEmpty():
                purchview = purchview_set.getMbo(0)
                
                # Check if item is specified on MR line
                itemnum = mrline.getString("ITEMNUM")
                
                if itemnum and itemnum != "":
                    # Item specified - check if adding lines is allowed
                    if purchview.getBoolean("ADDLINESONUSE"):
                        # Adding lines allowed - validation passes
                        pass
                    else:
                        # Must validate item exists on contract lines
                        item_on_contract = False
                        contline_set = contract.getMboSet("CONTRACTLINE")
                        
                        if not contline_set.isEmpty():
                            idx = 0
                            contline = contline_set.getMbo(idx)
                            
                            while contline is not None:
                                if contline.getString("ITEMNUM").upper() == itemnum.upper():
                                    item_on_contract = True
                                    break
                                idx += 1
                                contline = contline_set.getMbo(idx)
                        
                        contline_set.close()
                        
                        if not item_on_contract:
                            from psdi.util import MXApplicationException
                            raise MXApplicationException("po", "cannotaddmorelines")
                else:
                    # No item specified - check if adding lines allowed
                    if not purchview.getBoolean("ADDLINESONUSE"):
                        from psdi.util import MXApplicationException
                        raise MXApplicationException("po", "cannotaddmorelines")
    
    # ACTION event
    if event_type == "ACTION" or event_type is None:
        if mrline.isNull("CONTRACTREFNUM"):
            # Contract cleared - clear dependent fields
            clear_contract_fields(mrline)
        else:
            # Contract selected - populate fields from contract
            contract = get_contract(mrline)
            
            if contract is not None:
                itemnum = mrline.getString("ITEMNUM")
                
                # If item is specified, try to set unit cost from contract line
                if itemnum and itemnum != "":
                    contline_set = contract.getMboSet("CONTRACTLINE")
                    
                    if not contline_set.isEmpty():
                        idx = 0
                        contline = contline_set.getMbo(idx)
                        
                        while contline is not None:
                            if contline.getString("ITEMNUM").upper() == itemnum.upper():
                                # Found matching item - set unit cost
                                mrline.setFieldFlag("UNITCOST", 7, False)  # Enable editing
                                mrline.setValue("UNITCOST", contline.getDouble("UNITCOST"), 2)  # NOACCESSCHECK
                                break
                            idx += 1
                            contline = contline_set.getMbo(idx)
                    
                    contline_set.close()
                
                # Clear store location and make it readonly when contract is selected
                mrline.setValueNull("STORELOC", 14)  # NOACCESSCHECK | NOVALIDATION_AND_NOACTION = 14
                mrline.setFieldFlag("STORELOC", 7, True)  # READONLY = True

except Exception as e:
    logger.error("Error in mrline.contractrefnum.validate: %s", str(e))
    raise

################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "mrline.contractrefnum.validate",
    "description": "Validates contract reference and manages contract-related fields",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRLINECONTRACTREF_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Initialize contract reference field flags",
            "objectName": "MRLINE",
            "attributeName": "CONTRACTREFNUM",
            "event": "INITIALIZE_VALUE"
        },
        {
            "launchPointName": "SCMRLINECONTRACTREF_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate contract is approved and item is on contract",
            "objectName": "MRLINE",
            "attributeName": "CONTRACTREFNUM",
            "event": "VALIDATE"
        },
        {
            "launchPointName": "SCMRLINECONTRACTREF_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Handle contract selection and populate related fields",
            "objectName": "MRLINE",
            "attributeName": "CONTRACTREFNUM",
            "event": "ACTION"
        }
    ]
}
