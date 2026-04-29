################################################################################
#
#  SCRIPT:  invcost.action.createinvtrans.py
#
#  DESCRIPTION:  Create INVTRANS with correct balance and line cost calculation.
#                Override to fix average cost adjustment balance calc.
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Medium
#  - Status: Converted to Python automation script
#  - Business Area: Inventory Management
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_InvCost.createInvTrans()
#  - Java History:
#    * 20151210 SK: ALM 4340
#    * 20160411 SK: PPM M 31625 - Fix avg cost adjustment line cost
#
#  BUSINESS REQUIREMENTS:
#  - For AVGCSTADJ: include staged balance (curbal + stagedcurbal)
#  - For other types: use only current balance
#  - Calculate line cost: (newcost - old_cost) * current_balance
#
#  TR REFERENCES: ALM 4340, PPM M 31625
#
################################################################################

from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat

# Get input parameters
old_cost = 0.0
newcost = 0.0
costType = ""

if 'old_cost' in scriptVariables:
    old_cost = scriptVariables['old_cost']
if 'newcost' in scriptVariables:
    newcost = scriptVariables['newcost']
if 'costType' in scriptVariables:
    costType = scriptVariables['costType']

# Call super createInvTrans
invTran = mbo.createInvTrans(old_cost, newcost, costType)

if invTran:
    # Determine which balance to use based on cost type
    includeStaged = (costType.upper() == "AVGCSTADJ")
    
    # Get current balance from INVBALANCES
    invBalSet = mbo.getMboSet("$InvBalance", "INVBALANCES",
        "itemnum = :itemnum and location = :location and siteid = :siteid and itemsetid = :itemsetid")
    
    try:
        cur_bal = 0.0
        
        if not invBalSet.isEmpty():
            if includeStaged:
                # Include staged balance for average cost adjustments
                cur_bal = invBalSet.sum("curbal") + invBalSet.sum("stagedcurbal")
            else:
                # Use only current balance
                cur_bal = invBalSet.sum("curbal")
        
        # Set balance values and calculate line cost
        invTran.setValue("curbal", cur_bal,
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        invTran.setValue("quantity", cur_bal,
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        linecost = (newcost - old_cost) * cur_bal
        invTran.setValue("linecost", linecost,
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    finally:
        invBalSet.close()

# Return the INVTRANS mbo
scriptVariables['result'] = invTran

scriptConfig = {
    "autoscript": "INVCOST.ACT.CREATEINVTRANS",
    "description": "Create INVTRANS with correct balance and line cost",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "INVCOST_ACT_CREATEINVTRANS",
        "launchPointType": "ACTION",
        "objectName": "INVCOST",
        "action": "CREATEINVTRANS",
        "active": True,
        "description": "Custom createInvTrans with accurate balance calculation"
    }],
    "scriptVariables": [
        {
            "varName": "old_cost",
            "varBindingType": "INPARAM",
            "varBindingValue": "old_cost",
            "varType": "DECIMAL"
        },
        {
            "varName": "newcost",
            "varBindingType": "INPARAM",
            "varBindingValue": "newcost",
            "varType": "DECIMAL"
        },
        {
            "varName": "costType",
            "varBindingType": "INPARAM",
            "varBindingValue": "costType",
            "varType": "ALN"
        },
        {
            "varName": "result",
            "varBindingType": "OUTPARAM",
            "varBindingValue": "result",
            "varType": "YORN"
        }
    ]
}
