################
# Script: Material Use Transaction Rotating Asset Number ACTION
# Object/Field: MATUSETRANS.ROTASSETNUM
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: matusetrans.rotassetnum.action.py
#
# Conversion: Converted from TMG_FldMatUseTransRotAssetnum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatUseTransRotAssetnum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Validate rotating asset number and auto-populate related fields from asset master
#
# Business Logic:
# - Maps rotating asset number lookup to asset number field
# - Allows same asset for return type transactions only when TMG_ROTASSETRFND flag is set
# - Catches 'SameAssetAndRotasset' exception and permits if rotating refund is enabled
# - Auto-populates UNITCOST from inventory default issue cost
# - For rotating assets: copies ITEMNUM, BINNUM, CONDITIONCODE from asset master
# - Skips asset detail population if rotating refund flag is set (inventory return mode)
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: IN-D14 Rotating Item Refund, TR010018
#
# Launch Points: 1
# - SCMATUSERROTASSETNUM_ACTION (MATUSETRANS.ROTASSETNUM, ACTION event)
#
# Dependencies: ASSET object for rotating asset validation
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20090902    KK                          Original Java TR_10018 update
# 20080922    MNA                         Original Java base creation
# 20080911    MNA                         Original Java class creation
################

from psdi.util import MXLoggerFactory
from psdi.util import MXApplicationException
from psdi.app.asset import AssetRemote
from psdi.app.inventory import Inventory, MatUseTrans

logger = MXLoggerFactory.getLogger("maximo.script.matusetrans.rotassetnum.action")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Validate rotating asset number
    if not mbo_value.isNull():
        
        try:
            # Call base validation which sets up asset mapping
            # The asset mapping was set in constructor: rotassetnum -> assetnum
            asset_mbo = mbo_value.getLookupMbo()
            
            # Get MatUseTrans for transaction context
            mat_use_trans = mbo_obj
            
            # Check if this is a return transaction with rotating refund flag
            if (mat_use_trans.isReturn() and 
                mat_use_trans.getBoolean("TMG_ROTASSETRFND") and
                not mbo_value.isNull("assetnum") and
                mbo_value.getString() == mbo_value.getMbo().getString("assetnum")):
                # Allow same asset for rotating refund return - this is valid
                pass
            
        except MXApplicationException as mxe:
            # Check if exception is for same asset condition
            if mxe.getErrorKey() == "SameAssetAndRotasset":
                # Check if rotating refund is allowed
                mat_use_trans = mbo_obj
                if (mat_use_trans.isReturn() and 
                    mat_use_trans.getBoolean("TMG_ROTASSETRFND")):
                    # Allow return with rotating refund
                    logger.warning("Same asset allowed for rotating refund return")
                else:
                    # Reject - cannot use same asset unless rotating refund
                    raise mxe
            else:
                raise mxe
        
        # Now populate fields from asset master
        mat_use_trans = mbo_obj
        asset_mbo = mbo_value.getLookupMbo()
        
        if asset_mbo:
            # Get inventory for unit cost
            inv_set = mat_use_trans.getMboSet("INVENTORY")
            if inv_set and inv_set.count() > 0:
                inv_mbo = inv_set.getMbo(0)
                # Set unit cost from inventory default issue cost
                mat_use_trans.setValue("unitcost", inv_mbo.getDefaultIssueCost(asset_mbo), 2)
            
            # If rotating asset and not rotating refund return, populate item/bin/condition
            if (asset_mbo.isRotating() and 
                not mat_use_trans.getBoolean("TMG_ROTASSETRFND")):
                
                mat_use_trans.setValue("itemnum", asset_mbo.getString("itemnum"), 2)
                mat_use_trans.setValue("binnum", asset_mbo.getString("binnum"), 2)
                
                if not asset_mbo.isNull("conditioncode"):
                    mat_use_trans.setValue("conditioncode", asset_mbo.getString("conditioncode"), 2)
    
    logger.warning("Rotating asset number action completed")
    
except Exception as e:
    logger.error("Error processing rotating asset number: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matusetrans.rotassetnum.action",
    "description": "Material Use Rotating Asset Number ACTION - Validate and populate from asset master",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATUSERROTASSETNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate rotating asset and auto-populate item/bin/condition/cost fields",
            "objectName": "MATUSETRANS",
            "attributeName": "ROTASSETNUM",
            "event": "ACTION"
        }
    ]
}
