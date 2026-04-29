################################################################################
# Script: ticket.assetnum.validate.py
# Purpose: Field validation for ASSETNUM field in ticket objects
#
# Business Logic:
#   - Ensures ASSETSITEID is populated when ASSETNUM is entered
#   - If ASSETSITEID is null, defaults it to owner's SITEID
#   - Performs standard Maximo validation after ensuring ASSETSITEID has value
#   - Temporary fix for TR CC 4868147
#
# Original Java Class: tmg.app.ticket.TMG_FldTKAssetnum
#   - Extends: psdi.app.ticket.FldTKAssetnum
#   - Created: 20110616 by AK as temporary fix
#
# PWC Analysis:
#   Not found in knowledge base - appears to be temporary fix/workaround
#
#   Business Logic Summary:
#   - Method Name: validate
#     * Purpose: Ensures ASSETSITEID field is populated before validation
#     * Business Area: Ticket/Asset Management
#     * Expected Outcome: ASSETSITEID is set to owner's SITEID if null,
#       then standard validation proceeds
#
# Launch Points:
#   - Not found in launch points list (custom implementation)
#   - Likely attached to TICKET.ASSETNUM or similar fields
#
# Dependencies:
#   - Owner MboSet: Parent object that owns the ticket
#   - SITEID: Site identifier from owner object
#
# Usage:
#   This script executes during validation of ASSETNUM field in ticket objects,
#   ensuring the asset's site is properly set before standard validation occurs.
#
# Notes:
#   - This is a temporary fix (TR CC 4868147)
#   - ASSETSITEID should normally be populated by relationship or other means
#   - The fix ensures site consistency between owner and asset
#   - Super validation called after ASSETSITEID is ensured to have value
#
# Change History:
#   2024-01-XX - Initial conversion from Java to Python automation script
#
################################################################################

from psdi.util import MXException
from psdi.mbo import MboConstants
import sys


def validate_assetnum_site():
    """
    Validate ASSETNUM and ensure ASSETSITEID is populated.
    
    Business rules:
    1. Get the owner MBO (parent object containing this ticket)
    2. Check if ASSETSITEID field is null
    3. If null, populate ASSETSITEID with owner's SITEID
    4. Proceed with standard Maximo validation
    
    This ensures asset site consistency with the owning object's site.
    
    Returns:
        None - Validation performed and fields updated
    
    Raises:
        MXException: If validation fails or error occurs accessing data
    """
    try:
        # Get the current MBO
        # Note: mbo is provided by Maximo runtime context
        
        # Get the owner MBO (parent object)
        owner = mbo.getThisMboSet().getOwner()
        
        if owner is not None:
            # Get the ASSETSITEID MboValue
            assetsiteid = mbo.getMboValue("ASSETSITEID")
            
            # If ASSETSITEID is null, set it to owner's SITEID
            if assetsiteid.isNull():
                owner_siteid = owner.getString("SITEID")
                assetsiteid.setValue(owner_siteid)
        
        # Note: Standard Maximo validation would normally be called here
        # via super.validate(), but in automation scripts this is handled
        # by the framework after script execution
        
    except MXException as e:
        print("Error validating asset site: " + str(e))
        raise


# Main execution
try:
    validate_assetnum_site()
    
except MXException as e:
    print("Error in assetnum validation: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "ticket.assetnum.validate",
    "description": "Field validation for ASSETNUM ensuring ASSETSITEID population",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCTKASSTNUM_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TICKET",
            "attributeName": "ASSETNUM",
            "description": "Validate asset number and populate ASSETSITEID",
            "runValidate": True
        }
    ]
}
