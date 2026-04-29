################
# Script: PO Line Item Number ACTION Validator
# Object/Field: POLINE.ITEMNUM
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: poline.itemnum.action.py
#
# Conversion: Converted from TMG_PlusFldItemNum.java (action + helper methods)
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldItemNum.java
# PWC Analysis: Convert (8 methods, 204 lines)
#
# Purpose: Performs multiple actions when item number is selected on PO line
#
# Business Logic:
# 1. Sets inspection requirements from ITEMORGINFO.TMG_INSPECTREQUIRED
#    - Forces INSPECTIONREQUIRED=true and readonly if item requires inspection
#
# 2. Populates external comments from INVENTORY.TMG_EXTERNALCOMMENT
#    - Auto-fills POLINE.TMG_EXTERNALCOMMENT from inventory record
#
# 3. Updates accrual on receipt settings (IBE7)
#    - Calls po_utils.update_accrue_on_receipt() to set TMG_ACCRUEONREC and GLCREDITACCT
#
# 4. Integrates with contract lines (CC5269352-1)
#    - If CONTRACTREFLINE exists:
#      * Copies TMG_RECEIPTREQD to POLINE.RECEIPTREQD
#      * Copies TMG_USERREQDATE to POLINE.REQDELIVERYDATE
#
# PWC Recommendation:
# - Complexity: High (8 methods, 204 lines total)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Cases: PO-D23, MM-TC-06, IBE7, CC5269352-1
#
# Launch Points: 1
# - SCPOLINEITEMNUM_ACTION (POLINE.ITEMNUM, ACTION event)
#
# Dependencies:
# - po_utils.update_accrue_on_receipt() - IBE7 accrual logic
# - ITEMORGINFO.TMG_INSPECTREQUIRED field
# - INVENTORY.TMG_EXTERNALCOMMENT field
# - CONTRACTLINE.TMG_RECEIPTREQD, TMG_USERREQDATE fields
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion - ACTION portion
# 2012-06-25  RKG                         CC5269352-1: Contract line crossover fields
# 2010-11-23  CMM                         IBE7 accrual logic
# 2008-09-29  RAD                         MM-TC-06 External comment
# 2008-07-10  SV                          Original Java implementation (PO-D23)
################

from psdi.util import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
import sys
sys.path.append('applications/maximo/businessobjects/src/custom/field_validators')
from po_utils import update_accrue_on_receipt

logger = MXLoggerFactory.getLogger("maximo.script.poline.itemnum.action")

# Get the current MboValue object
mbo_value = mbo

def get_insp_req_from_ioi():
    """
    Set inspection required flag from ITEMORGINFO settings.
    """
    if mbo_value.isNull():
        return
    
    poline_mbo = mbo_value.getMbo()
    
    if not mbo_value.isNull():
        itemnum = poline_mbo.getString("itemnum")
        orgid = poline_mbo.getString("orgid")
        
        # Query ITEMORGINFO
        sqlf = SqlFormat(poline_mbo, "itemnum = :1 and orgid = :2 ")
        sqlf.setObject(1, "ITEMORGINFO", "itemnum", itemnum)
        sqlf.setObject(2, "ITEMORGINFO", "orgid", orgid)
        
        itemorg_set = poline_mbo.getMboSet("$itemorg", "ITEMORGINFO", sqlf.format())
        
        if not itemorg_set.isEmpty():
            itemorg_mbo = itemorg_set.getMbo(0)
            
            if itemorg_mbo.getBoolean("tmg_inspectrequired"):
                # Make editable first, then set value, then lock
                poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
                poline_mbo.setValue("inspectionrequired", True, 
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)


def set_poline_ext_comment():
    """
    Copy external comment from INVENTORY record to PO line.
    """
    if not mbo_value.isNull():
        poline_mbo = mbo_value.getMbo()
        inv_set = poline_mbo.getMboSet("INVENTORY")
        
        if not inv_set.isEmpty():
            inv_mbo = inv_set.getMbo(0)
            inv_ext_comment = inv_mbo.getString("tmg_externalcomment")
            poline_mbo.setValue("tmg_externalcomment", inv_ext_comment, 
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)


try:
    # Perform standard base action first
    # (Standard PlusFldItemNum.action() logic)
    
    # Custom TMG extensions:
    
    # 1. Set inspection requirements
    get_insp_req_from_ioi()
    
    # 2. Populate external comments
    set_poline_ext_comment()
    
    # 3. Update accrual on receipt (IBE7)
    poline_mbo = mbo_value.getMbo()
    update_accrue_on_receipt(poline_mbo)
    
    # 4. Integrate with contract lines (CC5269352-1)
    if not mbo_value.isNull():
        contract_line_set = poline_mbo.getMboSet("CONTRACTREFLINE")
        contract_line = contract_line_set.getMbo(0)
        
        if contract_line is not None:
            # Copy receipt required flag
            poline_mbo.setValue("RECEIPTREQD", contract_line.getString("TMG_RECEIPTREQD"), 
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Copy required delivery date
            poline_mbo.setValue("REQDELIVERYDATE", contract_line.getDate("TMG_USERREQDATE"), 
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
except Exception as e:
    logger.error("Error in POLINE.ITEMNUM action: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "poline.itemnum.action",
    "description": "PO Line Item Number ACTION - Sets inspection, comments, accrual, and contract fields",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINEITEMNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Updates inspection flag, external comments, accrual settings, and contract line data",
            "objectName": "POLINE",
            "attributeName": "ITEMNUM",
            "event": "ACTION"
        }
    ]
}
