# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_FldInvUseChangeStatusStatus - Inventory Use Change Status Status Validator
# Launch Point: ATTRIBUTE on INVUSECHANGESTATUS.STATUS (VALIDATE event)
# ==========================================================================================
#
# DESCRIPTION:
#   Virtual field validator for inventory use status changes. Warns user if there are
#   INVUSE lines with zero-dollar transactions before changing status to COMPLETE or SHIPPED.
#   Prevents status changes when items have been issued/returned/transferred at $0 cost
#   (except for MXINTADM user).
#
# BUSINESS REQUIREMENTS (PPM31296, ALM4781):
#   - Validate INVUSELINE transactions have non-zero costs before status change
#   - Check all ISSUE, RETURN, and TRANSFER transactions
#   - Exclude tool line types from validation
#   - Prompt user with Yes/No/Cancel dialog for zero-cost items
#   - Allow MXINTADM user to bypass validation
#   - Only validate when changing status to SHIPPED or COMPLETE
#
# CONVERTED FROM: tmg.app.inventory.virtual.TMG_FldInvUseChangeStatusStatus
#   Original: 86 LOC (Medium complexity)
#   TR/PPM: PPM31296, ALM4781
#
# ==========================================================================================

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException, MXApplicationYesNoCancelException
from psdi.server import MXServer

def validate(mbo, launchPointName):
    """
    VALIDATE event - Checks for zero-dollar transactions before status change to COMPLETE/SHIPPED.
    
    Validation Logic:
    1. Get owner INVUSE object
    2. Check if desired status is SHIPPED or COMPLETE
    3. Iterate through all INVUSELINE records
    4. Identify non-tool lines with unitcost <= 0 (exclude MXINTADM)
    5. If zero-cost items found, prompt user with Yes/No/Cancel
    6. Throw exception if user cancels or says No
    """
    
    owner = mbo.getOwner()
    if owner is None:
        return
    
    desired_status = mbo.getString("STATUS")
    
    # Only validate for SHIPPED and COMPLETE status changes
    if desired_status not in ["SHIPPED", "COMPLETE"]:
        return
    
    owner_name = owner.getName()
    if owner_name != "INVUSE":
        return
    
    # Check all INVUSELINE records for zero-cost transactions
    invuse_lines = owner.getMboSet("INVUSELINE")
    user_info = mbo.getUserInfo()
    
    zero_cost_items = []
    
    for i in range(invuse_lines.count()):
        line_mbo = invuse_lines.getMbo(i)
        if line_mbo is not None:
            # Get line type and translate to internal value
            line_type = line_mbo.getString("linetype")
            from psdi.util import Translator
            translator = Translator(user_info)
            line_type_internal = translator.toInternalString("LINETYPE", line_type)
            
            # Skip tool lines
            if line_type_internal == "TOOL":
                continue
            
            # Check enterby and unitcost
            itemnum = line_mbo.getString("ITEMNUM")
            enterby = line_mbo.getString("ENTERBY")
            unitcost = line_mbo.getDouble("UNITCOST")
            
            # Skip if entered by MXINTADM or cost > 0
            if enterby == "MXINTADM" or unitcost > 0:
                continue
            
            # Found zero-cost item not entered by MXINTADM
            if itemnum not in zero_cost_items:
                zero_cost_items.append(itemnum)
    
    # If zero-cost items found, prompt user
    if len(zero_cost_items) > 0:
        # Check if interactive session
        if not user_info.isInteractive():
            raise MXApplicationException("ism", "InvalidISM")
        
        # Build comma-separated item list
        items_str = ",".join(zero_cost_items)
        
        # Prompt user with Yes/No/Cancel dialog
        yes_no_id = "tmg.app.inventory.virtual.TMG_FldInvUseChangeStatusStatus"
        user_input = MXApplicationYesNoCancelException.getUserInput(
            yes_no_id, MXServer.getMXServer(), user_info
        )
        
        # Handle user response
        if user_input == MXApplicationYesNoCancelException.NULL:
            # First prompt - show message
            params = [items_str]
            raise MXApplicationYesNoCancelException(yes_no_id, "ism", "ZeroAmt", params)
        elif user_input == MXApplicationYesNoCancelException.YES or user_input == MXApplicationYesNoCancelException.OK:
            # User accepted - allow status change
            pass
        elif user_input == MXApplicationYesNoCancelException.NO or user_input == MXApplicationYesNoCancelException.CANCEL:
            # User declined - prevent status change
            raise MXApplicationException("ism", "ISMNOMsg")


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.FLDINVUSECHANGESTATUSSTATUS",
    "description": "Inventory Use Change Status Validator - Warns on zero-cost transactions",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "INVUSECHANGESTATUS",
            "attribute": "STATUS",
            "events": ["VALIDATE"]
        }
    ],
    "references": {
        "extension": "PPM31296 / ALM4781",
        "description": "Zero-dollar transaction validation for INVUSE status changes",
        "javaClass": "tmg.app.inventory.virtual.TMG_FldInvUseChangeStatusStatus",
        "priority": "Medium",
        "complexity": "Medium",
        "ppms": ["PPM31296"],
        "alms": ["ALM4781"]
    }
}
