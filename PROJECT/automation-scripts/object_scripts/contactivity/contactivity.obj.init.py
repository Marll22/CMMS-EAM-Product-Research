# ============================================================================
# Script: contactivity.obj.init.py
# Object: TMG_CONTACTIVITY
# Launch Point: Object (INIT)
# 
# Description:
# Initialize contract activity with field security based on contract status
#
# Converted From:
# Java Class: tmg.app.contract.common.TMG_ContActivity.java
# Method: init(), customCheckContract()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Contract - Common
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: TMG_CONTACTIVITY_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTACTIVITY
#   Initialize: Yes
#
# Script Settings:
#   Script Name: TMG_CONTACTIVITY.OBJ.INIT
#   Language: python
#   Log Level: ERROR
#
# TR/ALM/PPM References:
# - PPM Reference: PPM35361 - Contract Activity enhancement
# - P2P-LR-D03: Labor Rate Contract field security requirements
# - Note: Fields readonly when contract status is NOT DRAFT/PNDREV/WAPPR
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (TMG_CONTACTIVITY record)
contactivity = mbo

# Only process for existing records (not new adds)
if not contactivity.toBeAdded():
    # Check if contract number and revision are populated
    tmg_contractnum = contactivity.getString("tmg_contractnum")
    tmg_revisionnum = contactivity.getInt("tmg_revisionnum")
    orgid = contactivity.getString("orgid")
    
    if tmg_contractnum is not None and tmg_contractnum != "" and tmg_revisionnum is not None:
        # Build SQL to get contract record
        sqf = service.getSqlFormat()
        sqf_str = "contractnum = :1 and revisionnum = :2 and orgid = :3"
        sqf.setObject(1, "CONTRACT", "CONTRACTNUM", tmg_contractnum)
        sqf.setInt(2, tmg_revisionnum)
        sqf.setObject(3, "CONTRACT", "ORGID", orgid)
        
        # Get contract MBO
        contract_set = contactivity.getMboSet("$CONTRACTSTAT", "CONTRACT", sqf.format())
        
        try:
            if contract_set.count() > 0:
                contract_mbo = contract_set.getMbo(0)
                
                # Get contract status
                contract_status = contract_mbo.getString("status")
                
                # Get internal status values
                status_internal = contactivity.getTranslator().toInternalString("CONTRACTSTATUS", contract_status)
                
                # Check if status is DRAFT, PNDREV, or WAPPR (editable statuses)
                is_editable_status = (status_internal == "DRAFT" or 
                                    status_internal == "PNDREV" or 
                                    status_internal == "WAPPR")
                
                # Define fields to make readonly (P2P-LR-D03)
                readonly_fields = [
                    "tmg_rateaddrtype",
                    "tmg_craft",
                    "tmg_skilllevel",
                    "tmg_lowfixedamt",
                    "tmg_highfixedamt",
                    "tmg_multiplieraddr"
                ]
                
                # Set fields readonly if status is NOT editable
                # Flag 7L = READONLY
                contactivity.setFieldFlag(readonly_fields, MboConstants.READONLY, not is_editable_status)
        finally:
            if contract_set is not None:
                contract_set.close()


scriptConfig = {
    "autoscript": "TMG_CONTACTIVITY.OBJ.INIT",
    "description": "Set field security based on contract status (PPM35361, P2P-LR-D03)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTACTIVITY_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Make fields readonly if status not DRAFT/PNDREV/WAPPR",
            "objectName": "TMG_CONTACTIVITY",
            "save": False,
            "add": False,
            "update": False,
            "delete": False,
            "initialize": True
        }
    ]
}
