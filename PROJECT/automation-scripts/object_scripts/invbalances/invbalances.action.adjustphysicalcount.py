################################################################################
#
#  SCRIPT:  invbalances.action.adjustphysicalcount.py
#
#  DESCRIPTION:  Adjust physical count and set GL accounts on INVTRANS.
#                Custom action to override adjustPhysicalCount() method.
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Simple
#  - Status: Converted to Python automation script
#  - Business Area: Inventory Management
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_InvBalances.adjustPhysicalCount()
#  - Java History:
#    * 20100115 SV: TR014812 - Set GL credit/debit accounts
#    * 20140317 BC: ALM 1919 - Copy TMG_PCOUNTMEMO
#    * 20180704 VD: Set TMG_PCOUNTMEMO from InvBalances mbo
#
#  BUSINESS REQUIREMENTS:
#  - Set glcreditacct and gldebitacct on INVTRANS
#  - Copy TMG_PCOUNTMEMO from invbalances if owner is Inventory
#
#  TR REFERENCES: TR014812, ALM 1919
#
################################################################################

from psdi.mbo import MboConstants
from psdi.app.inventory import Inventory

# Get input parameters
adjustmentQty = 0.0
adjustmentDate = None

if 'adjustmentQty' in scriptVariables:
    adjustmentQty = scriptVariables['adjustmentQty']
if 'adjustmentDate' in scriptVariables:
    adjustmentDate = scriptVariables['adjustmentDate']

# Call super adjustPhysicalCount
invtransMbo = mbo.adjustPhysicalCount(adjustmentQty, adjustmentDate)

if invtransMbo:
    # Set GL accounts for validation
    invtransMbo.setValue("glcreditacct", mbo.getString("shrinkageacc"),
        MboConstants.NOACCESSCHECK)
    invtransMbo.setValue("gldebitacct", mbo.getString("controlacc"),
        MboConstants.NOACCESSCHECK)
    
    # Copy physical count memo if owner is Inventory
    owner = mbo.getOwner()
    if owner and isinstance(owner, Inventory):
        invtransMbo.setValue("TMG_PCOUNTMEMO", mbo.getString("TMG_PCOUNTMEMO"),
            MboConstants.NOACCESSCHECK)

# Return the INVTRANS mbo
scriptVariables['result'] = invtransMbo

scriptConfig = {
    "autoscript": "INVBALANCES.ACT.ADJUSTPHYSICALCOUNT",
    "description": "Adjust physical count and set GL accounts on INVTRANS",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "INVBALANCES_ACT_ADJUSTPHYSICALCOUNT",
        "launchPointType": "ACTION",
        "objectName": "INVBALANCES",
        "action": "ADJUSTPHYSICALCOUNT",
        "active": True,
        "description": "Custom adjustPhysicalCount with GL account setup"
    }],
    "scriptVariables": [
        {
            "varName": "adjustmentQty",
            "varBindingType": "INPARAM",
            "varBindingValue": "adjustmentQty",
            "varType": "DECIMAL"
        },
        {
            "varName": "adjustmentDate",
            "varBindingType": "INPARAM",
            "varBindingValue": "adjustmentDate",
            "varType": "DATETIME"
        },
        {
            "varName": "result",
            "varBindingType": "OUTPARAM",
            "varBindingValue": "result",
            "varType": "YORN"
        }
    ]
}
