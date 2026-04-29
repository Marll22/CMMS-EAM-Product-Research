# ============================================================================
# Script: contlaboraddr.obj.init.py
# Object: TMG_CONTLABORADDR
# Launch Point: Object (INIT)
# 
# Description:
# Initialize contract labor address with field-level security based on contract status
#
# Converted From:
# Java Class: tmg.app.contract.labor.TMG_ContLaborAddr.java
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
# Launch Point Name: TMG_CONTLABORADDR_OBJ_INIT
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: TMG_CONTLABORADDR
#   Initialize Value: Yes
#
# Script Settings:
#   Script Name: TMG_CONTLABORADDR.OBJ.INIT
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       TR10915: Contract status-based field security
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

logger = MXLoggerFactory.getLogger("maximo.application.TMG_CONTLABORADDR")
className = "contlaboraddr.obj.init"


def initialize_contlaboraddr():
    # Initialize contract labor address with field-level security.
    #
    # Business Rules:
    # - Lock fields when contract status is not DRAFT, PNDREV, or WAPPR
    # - Fields locked: rateaddrtype, craft, skilllevel, lowfixedamt, 
    #   highfixedamt, multiplieraddr
    # - Only check if not a new record
    #
    # TR References:
    # - TR10915: Contract labor address field security
    
    logger.debug(className + ": Initializing contract labor address")
    
    try:
        # Only check existing records
        if not mbo.toBeAdded():
            # Check if contract number and revision are set
            if not mbo.isNull("tmg_contractnum") and not mbo.isNull("tmg_revisionnum"):
                contract_num = mbo.getString("tmg_contractnum")
                revision_num = mbo.getInt("tmg_revisionnum")
                orgid = mbo.getString("orgid")
                
                # Query contract to get status
                sqf = SqlFormat(mbo.getUserInfo(), 
                               "contractnum = :1 and revisionnum = :2 and orgid = :3")
                sqf.setObject(1, "CONTRACT", "CONTRACTNUM", contract_num)
                sqf.setInt(2, revision_num)
                sqf.setObject(3, "CONTRACT", "ORGID", orgid)
                
                contract_set = mbo.getMboSet("$CONTRACTSTAT", "CONTRACT", sqf.format())
                
                if contract_set is not None and not contract_set.isEmpty():
                    contract_mbo = contract_set.getMbo(0)
                    
                    if contract_mbo is not None:
                        contract_status = contract_mbo.getString("status")
                        
                        # Convert to internal status
                        translator = mbo.getTranslator()
                        internal_status = translator.toInternalString("CONTRACTSTATUS", contract_status)
                        
                        # Check if status allows editing
                        is_editable = internal_status in ["DRAFT", "PNDREV", "WAPPR"]
                        
                        # Lock fields if not editable
                        if not is_editable:
                            lock_fields = [
                                "tmg_rateaddrtype",
                                "tmg_craft",
                                "tmg_skilllevel",
                                "tmg_lowfixedamt",
                                "tmg_highfixedamt",
                                "tmg_multiplieraddr"
                            ]
                            mbo.setFieldFlag(lock_fields, 7, True)
                            logger.debug(className + ": Locked fields for contract status: " + contract_status)
                        else:
                            logger.debug(className + ": Fields editable for status: " + contract_status)
                
                if contract_set is not None:
                    contract_set.close()
    
    except Exception as e:
        logger.error(className + ": Error initializing contract labor address", e)
        raise


try:
    initialize_contlaboraddr()
except Exception as e:
    logger.error(className + ": Error in init script", e)
    raise


scriptConfig = {
    "autoscript": "TMG_CONTLABORADDR.OBJ.INIT",
    "description": "Initialize contract labor address field security (TR10915)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_CONTLABORADDR_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Lock fields based on contract status (not DRAFT/PNDREV/WAPPR)",
            "objectName": "TMG_CONTLABORADDR",
            "initializeValue": True
        }
    ]
}
