################################################################################
# Script: laborview.action.createrelease.py
# Action Launch Point
#
# Launch Point: LABORVIEW.ACTION.CREATERELEASE
# Object: TMG_LABORVIEW
#
# Author: Converted from Java MBO TMG_LaborView
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_LaborView.java createRelease() method
#                                         TR4859: Duplicate functionality
#                                         CC4754274-2: Release PO creation
#                                         PPM32027, PPM32480, PPM35361: Updates
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Complex
# - Status: Converted to Python automation script
# - Business Area: Contract - Labor Rate Contract
#
################################################################################
#
# DESCRIPTION:
#   Creates a Release Purchase Order from a Labor Rate Contract. This action is
#   called when the user confirms the 'Create Release PO' dialog. It validates
#   required inputs, creates the PO header, copies contract values to the PO,
#   and returns the new Release PO.
#
# BUSINESS REQUIREMENTS (TR4859, CC4754274-2, PPM32027, PPM32480, PPM35361):
#   - Validate PONUM and VENDOR are provided in CREATERELINPUT
#   - Create Release PO header with type "REL"
#   - Copy Labor Rate Contract information to PO header
#   - Set contract reference fields (CONTRACTREFNUM, CONTRACTREFREV, CONTRACTREFID)
#   - Calculate and set CONTRELEASESEQ number
#   - Copy CONTRACTAUTH invoice approver to PO1 field
#   - Determine ORGID from SITEID using SITE service
#
# CONVERTED FROM: tmg.app.contract.labor.TMG_LaborView.createRelease(),
#                 createPOHeader(), copyLaborContractValuesToPOHeader()
#   Original: Java MBO custom action methods
#   TR: TR4859
#   CC: CC4754274-2
#   PPM: PPM32027, PPM32480, PPM35361
#
################################################################################

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.LABORVIEW")
className = "laborview.action.createrelease"

try:
    # Get the CREATERELINPUT record (user input from dialog)
    createRelInputSet = mbo.getMboSet("CREATERELINPUT")
    createRelInput = createRelInputSet.getMbo(0)
    
    if createRelInput is None:
        raise MXApplicationException("contract", "noCreateRelInput")
    
    # Validate required fields
    if createRelInput.getString("PONUM") == "":
        raise MXApplicationException("contract", "noPONum")
    
    if createRelInput.getString("VENDOR") == "":
        raise MXApplicationException("contract", "noVendor")
    
    # Create new PO header
    logger.debug(className + ": Creating Release PO header")
    
    poSet = mbo.getMboSet("$newPOHeader", "PO", "1=2")
    poSet.reset()
    poSet.setAutoKeyFlag(False)
    
    # Post bulletin to indicate PO creation in progress
    MXServer.getBulletinBoard().post("po.CREATINGRELEASE", mbo.getUserInfo())
    
    try:
        poSet.setFlag(MboConstants.DISCARDABLE, False)
        poSet.setApp("PO")
        poSet.checkMethodAccess("ADD")
        poHeader = poSet.add()
    finally:
        # Always remove bulletin board posting
        if MXServer.getBulletinBoard().isPosted("po.CREATINGRELEASE", mbo.getUserInfo()):
            MXServer.getBulletinBoard().remove("po.CREATINGRELEASE", mbo.getUserInfo())
    
    poSet.setAutoKeyFlag(True)
    
    # Copy values from CREATERELINPUT to PO header
    poHeader.setValue("PONUM", createRelInput.getString("PONUM"), MboConstants.NOACCESSCHECK)
    poHeader.setValue("VENDOR", createRelInput.getString("VENDOR"), MboConstants.NOACCESSCHECK)
    poHeader.setValue("SITEID", createRelInput.getString("SITEID"), MboConstants.NOACCESSCHECK)
    
    # Get ORGID from SITEID using SiteService
    siteService = MXServer.getMXServer().lookup("SITE")
    orgID = siteService.getOrgForSite(createRelInput.getString("SITEID"), mbo.getUserInfo())
    poHeader.setValue("ORGID", orgID, MboConstants.NOACCESSCHECK)
    
    # Copy description if provided in input
    if createRelInput.getString("DESCRIPTION") != "":
        poHeader.setValue("DESCRIPTION", createRelInput.getString("DESCRIPTION"), MboConstants.NOVALIDATION)
    else:
        # Use contract description if not provided
        if poHeader.isNull("DESCRIPTION"):
            poHeader.setValue("DESCRIPTION", mbo.getString("DESCRIPTION"), MboConstants.NOVALIDATION)
    
    # Copy vendor if not already set
    if poHeader.isNull("VENDOR"):
        poHeader.setValue("VENDOR", mbo.getString("VENDOR"), MboConstants.NOVALIDATION)
    
    # Set PO type to REL (Release)
    poHeader.setValue("POTYPE", 
                     mbo.getTranslator().toExternalDefaultValue("POTYPE", "REL", poHeader),
                     MboConstants.NOVALIDATION)
    
    # Copy contract header fields to PO
    poHeader.setValue("PURCHASEAGENT", mbo.getString("PURCHASEAGENT"), MboConstants.NOVALIDATION)
    poHeader.setValue("CONTACT", mbo.getString("CONTACT"), MboConstants.NOVALIDATION)
    poHeader.setValue("FREIGHTTERMS", mbo.getString("FREIGHTTERMS"), MboConstants.NOVALIDATION)
    poHeader.setValue("PAYMENTTERMS", mbo.getString("PAYMENTTERMS"), MboConstants.NOVALIDATION)
    poHeader.setValue("SHIPVIA", mbo.getString("SHIPVIA"), MboConstants.NOVALIDATION)
    poHeader.setValue("CUSTOMERNUM", mbo.getString("CUSTOMERNUM"), MboConstants.NOVALIDATION)
    poHeader.setValue("FOB", mbo.getString("FOB"), MboConstants.NOVALIDATION)
    
    # Set contract reference fields
    poHeader.setValue("CONTRACTREFNUM", mbo.getString("CONTRACTNUM"), MboConstants.NOVALIDATION)
    poHeader.setValue("CONTRACTREFREV", mbo.getString("REVISIONNUM"), MboConstants.NOVALIDATION)
    poHeader.setValue("CONTRACTREFID", mbo.getString("CONTRACTID"), MboConstants.NOACCESSCHECK)
    
    # Set contract release sequence number
    poHeader.setValue("CONTRELEASESEQ", mbo.getContractReleaseSeqNumber(), MboConstants.NOVALIDATION)
    
    # Copy CONTRACTAUTH invoice approver to PO1 field
    contAuthSet = createRelInput.getMboSet("TMG_CONTRACTAUTH")
    contAuth = contAuthSet.getMbo(0)
    if contAuth is not None:
        poHeader.setValue("PO1", contAuth.getString("TMG_INVCAPPVER"), MboConstants.NOVALIDATION)
    
    logger.debug(className + ": Release PO created successfully: " + poHeader.getString("PONUM"))
    
    # Return the created PO header
    scriptResult = poHeader
    
except MXApplicationException as e:
    logger.error(className + ": Application error creating Release PO - " + str(e))
    raise
except Exception as e:
    logger.error(className + ": Error creating Release PO - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "LABORVIEW.CREATERELEASE",
    "description": "Create Release PO from Labor Rate Contract",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_LABORVIEW.CREATERELEASE",
            "launchPointType": "ACTION",
            "objectName": "TMG_LABORVIEW",
            "description": "Create Release PO action",
            "action": "CREATERELEASE"
        }
    ],
    
    "scriptVariables": [
        {
            "varname": "scriptResult",
            "vartype": "OUT",
            "description": "Returns the created Release PO MboRemote"
        }
    ]
}
