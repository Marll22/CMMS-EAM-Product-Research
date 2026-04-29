################################################################################
# Script: createrelinput.action.setpoautokey.py
# Launch Point Type: ACTION
#
# Launch Point: CREATERELINPUT.ACT.SETPOAUTOKEY
# Object: CREATERELINPUT
#
# Author: Converted from Java TMG_CreateRelInput.setPOAutoKey()
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_CreateRelInput.java
#                                         TR19850, CC4793768-1: Auto-generate PO numbers
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Complex
# - Status: Converted to Python automation script  
# - Business Area: Contract - Purchase/Labor Rate
#
################################################################################
#
# DESCRIPTION:
#   Auto-generate PO number for contract release POs based on contract reference,
#   revision/release sequence, and organization
#
# BUSINESS REQUIREMENTS (TR19850, CC4793768-1):
#   - SC-2.26 Amendment 1: Custom PO numbering for Purchase View
#   - LR-D04: Append appropriate ORGID when creating Release PO from Labor Rate Contract
#   - Format: {ORGID_3CHAR}{CONTRACTNUM}-{PADDED_SEQ}
#   - Use MXServer.getMboSet for duplicate PO prevention
#
# CONVERTED FROM: tmg.app.contract.virtual.TMG_CreateRelInput.setPOAutoKey()
#   Original: TMG_CreateRelInput.java
#   TR: TR19850, CC4793768-1
#
################################################################################

from psdi.mbo import MboConstants, SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory
from tmg.app.common import TMG_ModifyPONUMPrefix

logger = MXLoggerFactory.getLogger("maximo.application.CONTRACT")
className = "createrelinput.action.setpoautokey"

mboSet = None
purchViewSet = None

try:
    owner = mbo.getOwner()
    ownerClass = owner.getClass().getName() if owner else ""
    
    # For Purchase View contracts
    if "PurchView" in ownerClass:
        logger.debug(className + ": Processing Purchase View contract")
        
        # Validate site ID is provided
        siteid = mbo.getString("SITEID")
        if not siteid or siteid == "":
            raise MXApplicationException("contract", "siteIDNull")
        
        # Get contract details
        conRef = mbo.getString("CONTRACTNUM")
        conRev = mbo.getString("REVISIONNUM")
        
        if conRef and conRef != "":
            # Find highest existing release sequence number
            sqlf = SqlFormat(mbo.getUserInfo(), "CONTRACTREFNUM=:1")
            sqlf.setObject(1, "PO", "CONTRACTREFNUM", conRef)
            
            mboSet = mbo.getMboSet("$po", "PO", sqlf.format())
            mboSet.setOrderBy("CONTRELEASESEQ desc")
            
            if mboSet.isEmpty():
                conRel = "1"
                incConRelInt = 1
            else:
                incConRelInt = mboSet.getMbo(0).getInt("CONTRELEASESEQ") + 1
                conRel = str(incConRelInt)
            
            mboSet.close()
            mboSet = None
        
        # Get organization ID
        orgID = mbo.getString("ORGID")
        
        # Check if createrel flag is set
        purchViewSet = MXServer.getMXServer().getMboSet("PURCHVIEW", mbo.getUserInfo())
        purchViewSet.setWhere("contractnum = '" + conRef + "' and revisionnum=" + conRev)
        pView = purchViewSet.getMbo(0)
        
        if pView.getInt("createrel") == 1 and siteid != "":
            # Get org for site
            siteService = MXServer.getMXServer().lookup("SITE")
            orgID = siteService.getOrgForSite(siteid, mbo.getUserInfo())
            
            # Validate no PO number already exists
            if mbo.getString("ponum") and mbo.getString("ponum") != "":
                raise MXApplicationException("tmg_purch", "tmg_purchase")
            
            # Pad release sequence to 4 digits
            conRelLength = len(conRel)
            if conRelLength == 4:
                nConRel = str(incConRelInt)
            elif conRelLength == 3:
                nConRel = "0" + str(incConRelInt)
            elif conRelLength == 2:
                nConRel = "00" + str(incConRelInt)
            else:  # length == 1
                nConRel = "000" + str(incConRelInt)
            
            # Generate PO number: {ORG_3CHAR}{CONTRACTNUM}-{PADDED_SEQ}
            poValue = orgID[0:3] + conRef + "-" + nConRel
            TMG_ModifyPONUMPrefix.setRefactoredPONUM(mbo, poValue,
                MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            logger.debug(className + ": Generated PO number: " + poValue)
        
        purchViewSet.close()
        purchViewSet = None
    
    # For Labor Rate contracts
    else:
        logger.debug(className + ": Processing Labor Rate contract")
        
        # Get contract details
        conRef = mbo.getString("CONTRACTNUM")
        conRev = mbo.getString("REVISIONNUM")
        conRevInt = mbo.getInt("REVISIONNUM")
        incConRevInt = conRevInt + 1
        
        # Get organization ID
        orgID = mbo.getString("ORGID")
        
        # LR-D04: Append appropriate ORGID when creating Release PO from Labor Rate Contract
        if "LaborView" in ownerClass:
            siteService = MXServer.getMXServer().lookup("SITE")
            orgID = siteService.getOrgForSite(mbo.getString("siteid"), mbo.getUserInfo())
        
        # Pad revision number to 4 digits
        conRevLength = len(conRev)
        if conRevLength == 4:
            nConRev = str(incConRevInt)
        elif conRevLength == 3:
            nConRev = "0" + str(incConRevInt)
        elif conRevLength == 2:
            nConRev = "00" + str(incConRevInt)
        else:  # length == 1
            nConRev = "000" + str(incConRevInt)
        
        # Generate PO number: {ORG_3CHAR}{CONTRACTNUM}-{PADDED_REV}
        poValue = orgID[0:3] + conRef + "-" + nConRev
        TMG_ModifyPONUMPrefix.setRefactoredPONUM(mbo, poValue,
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        logger.debug(className + ": Generated PO number: " + poValue)

except Exception as e:
    logger.error(className + ": Error generating PO autokey: " + str(e))
    raise

finally:
    if mboSet is not None:
        mboSet.close()
    if purchViewSet is not None:
        purchViewSet.close()


scriptConfig = {
    "autoscript": "CREATERELINPUT.ACT.SETPOAUTOKEY",
    "description": "Auto-generate PO number for contract release POs",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CREATERELINPUT_ACT_SETPOAUTOKEY",
            "launchPointType": "ACTION",
            "objectName": "CREATERELINPUT",
            "action": "SETPOAUTOKEY",
            "active": True,
            "description": "Generate PO number for contract release"
        }
    ]
}
