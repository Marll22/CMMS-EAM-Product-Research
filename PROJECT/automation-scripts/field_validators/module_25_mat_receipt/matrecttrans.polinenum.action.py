################
# Script: Material Receipt Transaction PO Line Number ACTION Validation
# Object/Field: MATRECTRANS.POLINENUM
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: matrecttrans.polinenum.action.py
#
# Conversion: Converted from TMG_FldMatRecTransPoLineNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\inventory\TMG_FldMatRecTransPoLineNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Validate PO line number and restrict based on PR approval status when receiving from RECEIPTS application
#
# Business Logic:
# - Prevents receiving from PO lines where the associated PR was approved by the current user
# - Only applies validation when parent owner is RECEIPTS application
# - Looks up related PRLINE through POLINE relationship
# - Checks if PR approval type is '6' and approver matches current user
# - Throws exception if direct issue item from PR approved by user (prevent user from approving own items)
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: SC-9.2 Amendment 01, TR005085
#
# Launch Points: 1
# - SCMATRECTTRANSPOLINENUM_ACTION (MATRECTRANS.POLINENUM, ACTION event)
#
# Dependencies: None (direct Maximo MboSet relationships)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion
# 20140205    SS                          Original Java merge EMR 537380/95888
# 20090430    SP                          Original Java TR5085 update
# 20080509    PP                          Original Java SC-9.2 Stores Handling Fees
# 20080507    SS                          Original Java class creation
################

from psdi.util import MXLoggerFactory
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.matrecttrans.polinenum.action")

try:
    # Get the current MboValue and parent Mbo
    mbo_value = mbo
    mbo_obj = mbo_value.getMbo()
    
    # Check if field is null - if so, skip validation
    if mbo_value.isNull():
        logger.warning("POLINENUM is null, skipping validation")
    else:
        # Get the owner of the MATRECTRANS record
        owner = mbo_obj.getOwner()
        
        # Only validate if this is from RECEIPTS application
        if owner and owner.getThisMboSet().getApp() == "RECEIPTS":
            
            # Get current user
            user = mbo_obj.getThisMboSet().getUserName()
            
            # Get the POLINE related to this MATRECTRANS
            poline_set = mbo_obj.getMboSet("POLINE")
            if poline_set and not poline_set.isEmpty():
                poline = poline_set.getMbo(0)
                
                # Get the PRLINE related to this POLINE
                prline_set = poline.getMboSet("PRLINE")
                prline_set.setOrderBy("prnum desc")
                prline_set.reset()
                
                if prline_set and not prline_set.isEmpty():
                    prline = prline_set.getMbo(0)
                    
                    # Get the PR related to this PRLINE
                    pr = prline.getMboSet("PR").getMbo(0)
                    
                    # Check if PR was approved by current user with approval type '6'
                    if (pr and 
                        not pr.isNull("tmg_wfapprtype") and 
                        pr.getString("tmg_wfapprtype") == "6" and 
                        not pr.isNull("tmg_wfapprver") and 
                        pr.getString("tmg_wfapprver") == user):
                        
                        # Throw exception - user cannot receive item approved by themselves
                        msg_params = [poline.getString("ponum"), poline.getString("polinenum")]
                        raise MXApplicationException("inventory", "receiveMatNotApprByUser", msg_params)
                
                # Clean up MboSet resources
                try:
                    prline_set.close()
                    pr.getThisMboSet().close()
                    poline.getThisMboSet().close()
                except:
                    pass
    
    logger.warning("PO line number validation completed successfully")
    
except MXApplicationException as e:
    logger.error("PO line validation error: " + str(e))
    raise
except Exception as e:
    logger.error("Error validating PO line number: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "matrecttrans.polinenum.action",
    "description": "Material Receipt PO Line Number ACTION - Restrict receiving from PR approved by current user",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMATRECTTRANSPOLINENUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate PO line and prevent receiving from PR approved by current user",
            "objectName": "MATRECTRANS",
            "attributeName": "POLINENUM",
            "event": "ACTION"
        }
    ]
}
