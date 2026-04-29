################################################################################
#
#  SCRIPT:  invbalances.obj.init.py
#
#  DESCRIPTION:  Initialize inventory balance defaults and display custom lot
#                fields from INVLOT. Sets readonly flags on custom fields.
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Medium
#  - Status: Converted to Python automation script
#  - Business Area: Inventory Management
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_InvBalances.java init()
#  - Java History:
#    * 20081020 PP: Created
#    * 20120223 MDF: Save nonpersistent custom fields to INVLOT
#
#  BUSINESS REQUIREMENTS:
#  - Display custom lot fields (heat, batch, mfglotnum) from INVLOT
#  - Set readonly flags on custom lot fields for display-only
#  - Only process existing records (not zombie or toBeAdded)
#
#  TR REFERENCES: None specific
#
################################################################################

from psdi.mbo import MboConstants

try:
    # Only process existing records
    if not mbo.isZombie() and not mbo.toBeAdded():
        invlotset = mbo.getMboSet("INVLOT")
        
        if not invlotset.isEmpty():
            invlot = invlotset.getMbo(0)
            
            # Set custom invlot fields from relationship
            mbo.setValue("tmg_lotheat", invlot.getString("tmg_heat"),
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("tmg_lotbatch", invlot.getString("tmg_batch"),
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            mbo.setValue("tmg_mfglotnum", invlot.getString("mfglotnum"),
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set readonly flags for display-only fields
        mbo.setFieldFlag("tmg_lotheat", MboConstants.READONLY, True)
        mbo.setFieldFlag("tmg_lotbatch", MboConstants.READONLY, True)
        mbo.setFieldFlag("tmg_mfglotnum", MboConstants.READONLY, True)

except Exception:
    # Allow init to complete even if custom fields fail
    pass

scriptConfig = {
    "autoscript": "INVBALANCES.OBJ.INIT",
    "description": "Initialize inventory balance defaults and custom lot fields",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "INVBALANCES_OBJ_INIT",
        "launchPointType": "OBJECT",
        "objectName": "INVBALANCES",
        "active": True,
        "description": "Initialize custom lot fields on display",
        "initializeValue": True
    }]
}
