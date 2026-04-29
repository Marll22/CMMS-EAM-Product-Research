################
# Script: PO Line Item Number INITIALIZE Validator
# Object/Field: POLINE.ITEMNUM
# Event: INITIALIZE
#
# Author: SDK Conversion Tool
#
# Naming Convention: poline.itemnum.init.py
#
# Conversion: Converted from TMG_PlusFldItemNum.java (initValue + poD23InitValue methods)
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\po\TMG_PlusFldItemNum.java
# PWC Analysis: Convert (8 methods, 204 lines)
#
# Purpose: Initializes inspection required flag based on item organization settings
#
# Business Logic:
# - Skips processing for new (toBeAdded) records
# - Checks PO-level inspectionrequired flag
# - Queries ITEMORGINFO.TMG_INSPECTREQUIRED for the item/org combination
# - If item requires inspection:
#   * Sets POLINE.INSPECTIONREQUIRED = true
#   * Makes field READONLY
# - If PO status is APPR (approved):
#   * Forces INSPECTIONREQUIRED to READONLY regardless of value
# - For non-inspection items: Makes field editable
#
# PWC Recommendation:
# - Complexity: High (8 methods, 204 lines total)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: PO-D23 - Inspection requirements
#
# Launch Points: 1
# - SCPOLINEITEMNUM_INIT (POLINE.ITEMNUM, INITIALIZE event)
#
# Dependencies:
# - ITEMORGINFO.TMG_INSPECTREQUIRED field
#
# Revision:
# Date        User                        Comment
# 2025-01-14  SDK Conversion              Initial Python conversion - INIT portion
# 2008-07-10  SV                          Original Java implementation (PO-D23)
# 2009-08-07  KK                          TR_9164 update
################

from psdi.util import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat

logger = MXLoggerFactory.getLogger("maximo.script.poline.itemnum.init")

# Get the current MboValue object
mbo_value = mbo

try:
    poline_mbo = mbo_value.getMbo()
    
    # Skip for new records
    if poline_mbo.toBeAdded():
        pass
    else:
        # Get parent PO
        po_mbo = poline_mbo.getOwner()
        
        if po_mbo is not None and po_mbo.isBasedOn("PO"):
            # Check PO-level inspection flag
            is_pr_inspection_required = po_mbo.getBoolean("inspectionrequired")
            
            if not is_pr_inspection_required:
                # Query ITEMORGINFO for item inspection settings
                itemnum = poline_mbo.getString("itemnum")
                orgid = poline_mbo.getString("orgid")
                
                sqlf = SqlFormat(poline_mbo, "itemnum = :1 and orgid = :2 ")
                sqlf.setObject(1, "ITEMORGINFO", "itemnum", itemnum)
                sqlf.setObject(2, "ITEMORGINFO", "orgid", orgid)
                
                itemorg_set = poline_mbo.getMboSet("$itemorg", "ITEMORGINFO", sqlf.format())
                
                if not itemorg_set.isEmpty():
                    itemorg_mbo = itemorg_set.getMbo(0)
                    
                    if itemorg_mbo.getBoolean("tmg_inspectrequired"):
                        # Item requires inspection - set flag and make readonly
                        poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)
                        poline_mbo.setValue("inspectionrequired", True, 
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    else:
                        # Item doesn't require inspection - make editable
                        poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
                else:
                    # No itemorg record - make editable
                    poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, False)
            
            # If PO is approved, lock inspection field
            po_status = poline_mbo.getTranslator().toInternalString("POSTATUS", po_mbo.getString("status"))
            if po_status.upper() == "APPR":
                poline_mbo.setFieldFlag("inspectionrequired", MboConstants.READONLY, True)

except Exception as e:
    logger.error("Error in POLINE.ITEMNUM init: " + str(e))
    raise


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "poline.itemnum.init",
    "description": "PO Line Item Number INITIALIZE - Sets inspection required flag",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCPOLINEITEMNUM_INIT",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Initializes inspection flag based on item organization settings",
            "objectName": "POLINE",
            "attributeName": "ITEMNUM",
            "event": "INITIALIZE"
        }
    ]
}
