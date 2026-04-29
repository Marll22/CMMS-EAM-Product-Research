################
# Script: PO Line Store Location ACTION Validator
# Object/Field: POLINE.STORELOC
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: po.storeloc.action.py
#
# Conversion: Converted from TMG_PlusFldPurStoreLoc.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldPurStoreLoc.java
# PWC Analysis: Convert to AutoScript: Yes
#
# Purpose: Triggers IBE7 accrual logic when store location changes on PO line
#
# Business Logic:
# - Calls TMG_PlusPOLine.updateAccrueOnReceipt() to evaluate accrual settings
# - Sets TMG_ACCRUEONREC flag based on organization, item, and GL account rules
# - Updates GLCREDITACCT to TMG_STKINVRBNIACCT or RBNIACC accordingly
# - Applies for stocked, non-capitalized items with valid FERCSUB GL accounts
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: MA-IBE7 - Accrual on receipt accounting rules
#
# Launch Points: 1
# - SCPOSTORELOC_ACTION (POLINE.STORELOC, ACTION event)
#
# Dependencies:
# - po_utils.update_accrue_on_receipt() - IBE7 accrual logic
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion
# 2010-11-23  CMM                         Original Java implementation
################

from psdi.util import MXLoggerFactory
import sys
sys.path.append('applications/maximo/businessobjects/src/custom/field_validators')
from po_utils import update_accrue_on_receipt

logger = MXLoggerFactory.getLogger("maximo.script.po.storeloc.action")

# Get the current MboValue object
mbo_value = mbo

# Perform standard base action
# (Standard FldPurStoreloc.action() - no custom logic to replicate)

# Call IBE7 accrual logic
try:
    poline_mbo = mbo_value.getMbo()
    update_accrue_on_receipt(poline_mbo)
    
except Exception as e:
    logger.error("Error in POLINE.STORELOC action: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "po.storeloc.action",
    "description": "PO Line Store Location ACTION - Updates accrual on receipt settings",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOSTORELOC_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Triggers IBE7 accrual logic when store location changes",
            "objectName": "POLINE",
            "attributeName": "STORELOC",
            "event": "ACTION"
        }
    ]
}
