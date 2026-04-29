################
# Script: Contract Line Inspection Required INIT
# Object/Field: CONTRACTLINE.INSPECTIONREQUIRED
# Event: INIT
#
# Author: SDK Conversion Tool
#
# Naming Convention: contractline.inspectionrequired.init.py
#
# Conversion: Converted from TMG_FldContractLineInspectionRequired.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\contract\TMG_FldContractLineInspectionRequired.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Initialize inspection required flag from ITEMORGINFO.tmg_inspectrequired settings.
#          Sets field value and readonly status based on item inspection requirements.
#
# Business Logic:
# - Only applies to Purchase Contract types
# - Checks parent contract PURCHVIEW.inspectionrequired flag first
# - If parent allows inspection (false), checks ITEMORGINFO.tmg_inspectrequired
# - When item requires inspection: Sets field=true and makes read-only
# - When item does not require inspection: Leaves field editable (user choice)
# - Overrides base Maximo init method with custom initialization logic
# - Sets Inspection Required field to true and adjusts READONLY property
# - Determines if inspection required and sets field value/readonly accordingly
# - Quality control - ensures inspection-required items cannot bypass requirements
# - Quality assurance process automation
# - Rice ID: PC-D12a
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Additional Comments: No External Libraries used
# - Business Case: Automatic inspection requirement enforcement at contract line level
#
# Launch Points: 1
# - SCCONTRACTLINEINSPECT_INIT (CONTRACTLINE.INSPECTIONREQUIRED, INIT event)
#
# Dependencies: ITEMORGINFO.tmg_inspectrequired (custom field), PurchViewRemote
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldContractLineInspectionRequired.java (RICE ID PC-D12a)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.app.contract.purch import PurchViewRemote

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.contractline.inspectionrequired")

try:
    # Get the MBO and check if it's a new record
    contractline_mbo = mbo
    
    # Skip processing for new records being added
    if contractline_mbo.toBeAdded():
        logger.debug("Skipping INIT for new contract line record")
        scriptExit()
    
    logger.debug("=== Contract Line Inspection Required INIT ===")
    
    # Get item and org for this contract line
    item_num = contractline_mbo.getString("itemnum") if not contractline_mbo.isNull("itemnum") else None
    org_id = contractline_mbo.getString("orgid") if not contractline_mbo.isNull("orgid") else None
    
    logger.debug("Item: {}, Org: {}".format(item_num, org_id))
    
    # Get parent contract (owner)
    owner = contractline_mbo.getOwner()
    
    # Only process if parent is a Purchase Contract (PURCHVIEW)
    if owner is not None and isinstance(owner, PurchViewRemote):
        
        # Check if parent contract already requires inspection
        is_inspection_required = owner.getBoolean("inspectionrequired")
        
        logger.debug("Parent contract inspection required: {}".format(is_inspection_required))
        
        # If parent contract does NOT require inspection, check item-level setting
        if not is_inspection_required and item_num is not None and org_id is not None:
            
            # Build SQL format to lookup item organization record
            from psdi.mbo import SqlFormat
            
            sqlf = SqlFormat(contractline_mbo, "itemnum = :1 and orgid = :2")
            sqlf.setObject(1, "ITEMORGINFO", "itemnum", item_num)
            sqlf.setObject(2, "ITEMORGINFO", "orgid", org_id)
            
            # Get ITEMORGINFO record
            itemorg_set = contractline_mbo.getMboSet("$itemorg", "ITEMORGINFO", sqlf.format())
            
            if not itemorg_set.isEmpty():
                itemorg_mbo = itemorg_set.getMbo(0)
                
                # Check if item requires inspection at organization level
                if itemorg_mbo.getBoolean("tmg_inspectrequired"):
                    logger.debug("Item {} requires inspection - setting field read-only".format(item_num))
                    
                    # Set field to read-only and value to true
                    contractline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)
                    contractline_mbo.setValue("inspectionrequired", True, 
                                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                else:
                    logger.debug("Item {} does not require inspection - field editable".format(item_num))
                    # Make field editable (user can choose)
                    contractline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
                    
                # Close the temporary MboSet
                itemorg_set.close()
            else:
                logger.debug("No ITEMORGINFO record found for item {} org {}".format(item_num, org_id))
                # No item org record - make field editable
                contractline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
        else:
            logger.debug("Parent contract requires inspection or missing item/org - skipping item check")
    else:
        logger.debug("Owner is not a PURCHVIEW contract - skipping inspection logic")
        
except Exception as e:
    logger.error("Error in Contract Line Inspection Required INIT: {}".format(str(e)))
    # Don't raise exception - allow processing to continue

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "contractline.inspectionrequired.init",
    "description": "Initialize inspection required flag from item org settings",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCONTRACTLINEINSPECTIONREQ_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Initialize inspection required on contract line from ITEMORGINFO",
            "objectName": "CONTRACTLINE",
            "attributeName": "INSPECTIONREQUIRED",
            "event": "INIT"
        }
    ]
}
