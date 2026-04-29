# ============================================================================
# Script: contlaborotr.obj.init.py
# Object: TMG_CONTLABOROTR
# Launch Point: Object (INIT)
# 
# Description:
# Initialize contract labor overtime with field-level security based on contract status
#
# Converted From:
# Java Class: tmg.app.contract.labor.TMG_ContLaborOtr.java
# Method: init(), customCheckContract()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Contract - Labor Rate Contract
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_CONTLABOROTR_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTLABOROTR
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: TMG_CONTLABOROTR.OBJ.INIT
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: P2P-LR-D03 - Labor Rate Contract requirements
# - ALM Reference: ALM 4131 - ImportLaborRates performance
# - Note: Set fields readonly based on contract status (not DRAFT/PNDREV/WAPPR)
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_CONTLABOROTR record)
contlaborotr = mbo

# Skip for new records
if not contlaborotr.toBeAdded():
    # Get user name
    user_name = contlaborotr.getUserName()
    
    # Skip validation for MXINTADM user (integration)
    if user_name != "MXINTADM":
        # Check if contract number and revision are not null
        if not contlaborotr.isNull("tmg_contractnum") and not contlaborotr.isNull("tmg_revisionnum"):
            # Build SQL to get contract status
            sqf = service.getSqlFormat()
            sqf_str = "contractnum = :1 and revisionnum = :2 and orgid = :3"
            sqf.setObject(1, "CONTRACT", "CONTRACTNUM", contlaborotr.getString("tmg_contractnum"))
            sqf.setInt(2, contlaborotr.getInt("tmg_revisionnum"))
            sqf.setObject(3, "CONTRACT", "ORGID", contlaborotr.getString("orgid"))
            
            # Get the contract
            contract_set = contlaborotr.getMboSet("$CONTRACTSTAT", "CONTRACT", sqf.format())
            
            try:
                if contract_set.count() > 0:
                    contract_mbo = contract_set.getMbo(0)
                    
                    if contract_mbo is not None:
                        # Get contract status
                        contract_status = contract_mbo.getString("status")
                        
                        # Get internal status values
                        status_draft = contlaborotr.getTranslator().toInternalString("CONTRACTSTATUS", contract_status)
                        
                        # Check if status is DRAFT, PNDREV, or WAPPR
                        is_editable_status = (status_draft == "DRAFT" or 
                                            status_draft == "PNDREV" or 
                                            status_draft == "WAPPR")
                        
                        # Define fields to make readonly
                        readonly_fields = [
                            "tmg_materialtype",
                            "tmg_contractorcode",
                            "tmg_description",
                            "tmg_fueladdr",
                            "tmg_quantity",
                            "tmg_maxqty",
                            "tmg_orderunit",
                            "tmg_unitcost"
                        ]
                        
                        # Set fields readonly if status is NOT editable
                        contlaborotr.setFieldFlag(readonly_fields, MboConstants.READONLY, not is_editable_status)
            finally:
                if contract_set is not None:
                    contract_set.close()


scriptConfig = {
    "autoscript": "TMG_CONTLABOROTR.OBJ.INIT",
    "description": "Set field editability based on contract status (P2P-LR-D03)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTLABOROTR_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Make fields readonly if status not DRAFT/PNDREV/WAPPR",
            "objectName": "TMG_CONTLABOROTR",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "initialize": True
        }
    ]
}
