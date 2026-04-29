################################################################################
#
#  SCRIPT:  assoccontinput.action.setautokey.py
#
#  DESCRIPTION:  Custom AutoKey generation for contract-to-PO association
#                Generates PO numbers with org prefix
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Medium
#  - Status: Converted to Python automation script
#  - Business Area: Contract - Virtual MBO
#  - Conversion Date: 2025-12-08
#  - Conversion Notes: setAutoKey() override as ACTION launch point
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_AssocContInput.java
#  - Java History:
#    * 20080108 SSANG: Created for SC-V5
#    * 20090205 SPARAB: Changed setAutoKey() for TR003544d
#    * 20100511 SS: TR18324 - Fixed orgid/ponum for different master contract org
#    * 20110514 SS: Modified PONUM for Non-Nuc Companies
#
#  BUSINESS REQUIREMENTS:
#  - Generate custom PO numbers when contract type is "PO"
#  - Format: {ORGID}{AutoKey_without_first_3_chars}
#  - Apply company-specific prefix via TMG_ModifyPONUMPrefix.refactorPONUM()
#  - For non-PO contracts, use standard AutoKey behavior
#
#  TR REFERENCES: TR003544d, TR18324
#
################################################################################

from psdi.mbo import MboConstants, AutoKey
from psdi.security import ConnectionKey
from psdi.server import MXServer
from psdi.util import MXException
from java.rmi import RemoteException
from tmg.app.common import TMG_ModifyPONUMPrefix

conKey = None

try:
    contractType = mbo.getString("contracttype")
    
    if contractType and contractType.upper() == "PO":
        orgid = mbo.getString("orgid")
        
        mxServer = MXServer.getMXServer()
        ti = mxServer.getMaximoDD().getMboSetInfo("PO")
        di = ti.getMboValueInfo("ponum")
        
        ui = mbo.getUserInfo()
        conKey = ConnectionKey(ui)
        con = mbo.getMboServer().getDBConnection(conKey)
        
        try:
            ak = AutoKey(con, di, ui, mbo.getOwner(), ti)
            autoKeyValue = ak.nextValue()
            
            val = autoKeyValue[3:] if len(autoKeyValue) > 3 else autoKeyValue
            ponum = orgid + val
            
            modifiedPonum = TMG_ModifyPONUMPrefix.refactorPONUM(mbo, ponum)
            finalPonum = modifiedPonum if modifiedPonum else ponum
            
            mbo.setValue("contractnum", finalPonum,
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
        finally:
            if conKey:
                mbo.getMboServer().freeDBConnection(conKey)
        
except MXException as mxe:
    print("Error in setAutoKey: " + str(mxe))
    if conKey:
        try:
            mbo.getMboServer().freeDBConnection(conKey)
        except:
            pass
    raise
except RemoteException as re:
    print("Remote exception: " + str(re))
    if conKey:
        try:
            mbo.getMboServer().freeDBConnection(conKey)
        except:
            pass
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    if conKey:
        try:
            mbo.getMboServer().freeDBConnection(conKey)
        except:
            pass
    raise


scriptConfig = {
    "autoscript": "ASSOCCONTINPUT.ACT.SETAUTOKEY",
    "description": "Custom AutoKey generation for PO contract numbers",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "ASSOCCONTINPUT_ACT_SETAUTOKEY",
        "launchPointType": "ACTION",
        "objectName": "ASSOCCONTINPUT",
        "action": "SETAUTOKEY",
        "active": True,
        "description": "Generate PO numbers with org prefix"
    }]
}
