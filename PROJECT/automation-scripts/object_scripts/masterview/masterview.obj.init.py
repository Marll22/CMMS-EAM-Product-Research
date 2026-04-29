################################################################################
# Script: masterview.obj.init.py
# Object Launch Point - INIT
#
# Launch Point: MASTERVIEW.OBJECT.INIT
# Object: TMG_MASTERVIEW
#
# Author: Converted from Java MBO TMG_MasterView
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-01  Automation                  Converted from TMG_MasterView.java initRelationship() method
#                                         TR004589, PPM32476, PPM32480, PPM35361
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Contract - Master Contract
#
################################################################################
#
# DESCRIPTION:
#   Controls field editability for Master Contracts based on status. When the
#   contract status is APPR (Approved), sets a large list of fields to readonly
#   to prevent modifications to approved contracts.
#
# BUSINESS REQUIREMENTS (TR004589, PPM32476, PPM32480, PPM35361):
#   - In APPR status: Make most Master Contract fields readonly
#   - Protects approved contract data from unauthorized changes
#   - Maintains contract integrity after approval
#
# CONVERTED FROM: tmg.app.contract.master.TMG_MasterView.initRelationship()
#   Original: Java MBO initRelationship() method
#   TR: TR004589
#   PPM: PPM32476, PPM32480, PPM35361
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.MASTERVIEW")
className = "masterview.obj.init"

try:
    # Get internal status
    internalStatus = mbo.getInternalStatus()
    
    # If status is APPR (Approved), make fields readonly
    if internalStatus.upper() == "APPR":
        # Define the extensive list of fields to make readonly in APPR status
        masterviewReadonly = [
            "CONTRACTNUM", "DESCRIPTION", "MASTERNUM", "VENDORREFNUM", "CONTRACTTYPE",
            "REVISIONNUM", "PURCHASEAGENT", "STATUS", "STATUSDATE", "STARTDATE", "ENDDATE",
            "EXTENDABLE", "AUTOEXTENDPERIOD", "CONDFOREXT", "CUSTTERMALLOWED", 
            "CUSTNOTIFYPERIOD", "VENDTERMALLOWED", "VENDNOTIFYPERIOD", "VENDOR",
            "FREIGHTTERMS", "PAYMENTTERMS", "SHIPVIA", "CUSTOMERNUM", "FOB", "TOTALCOST",
            "CHANGEBY", "CHANGEDATE", "HISTORYFLAG", "CURRENCYCODE", "EXCHANGERATE",
            "EXCHANGERATE2", "EXCHANGEDATE", "BUYAHEAD", "INCLUSIVE1", "INCLUSIVE2",
            "INCLUSIVE3", "INCLUSIVE4", "INCLUSIVE5", "EXTERNALREFID", "OWNERSYSID",
            "SENDERSYSID", "ORGID", "TOTALBASECOST", "POREQUIRED", "PAYMENTSCHED",
            "HASINSURANCE", "INSURANCEEXPDATE", "CONTRACTID", "REVCOMMENTS", "LANGCODE",
            "MASTERREVNUM", "PROCESSCLAIM", "INSPECTIONREQUIRED",
            # Custom TMG_ fields
            "TMG_ACCESS", "TMG_CONANCIL", "TMG_CONASSOCCON", "TMG_CONASSOCLOC", "TMG_CONCAMP",
            "TMG_CONEFFECTDATE", "TMG_CONINQUIRY", "TMG_CONINVTOTAL", "TMG_CONLABTOTAL",
            "TMG_CONLEGNUM", "TMG_CONLTRCRED", "TMG_CONPERFBOND", "TMG_CONPOTOTAL",
            "TMG_CONPRIVATE", "TMG_CONPRTOTAL", "TMG_CONPWRHOUSE", "TMG_CONRCN", "TMG_CONRCNNAME",
            "TMG_CONSOFLICUSE", "TMG_CONSPECWAR", "TMG_CONTCAPMAX", "TMG_CONTMAINTCAP",
            "TMG_CONTMAINTCAPCPI", "TMG_CREATEREL", "TMG_ESTIMATEAMOUNT", "TMG_HIGHEST_REV",
            "TMG_PAYTERMDETAIL", "TMG_PAYTO", "TMG_RISK", "TMG_SENTDATE", "TMG_TOTALAMOUNT",
            "TMG_AUTORELEASE", "TMG_BUYOUT", "TMG_CANAUDIT", "TMG_CASUALTYBUYOUT",
            "TMG_CASUALTYNOTIFY",
            # Checklist checkbox fields (CB1-CB32)
            "TMG_CHKLSTCB1", "TMG_CHKLSTCB2", "TMG_CHKLSTCB3", "TMG_CHKLSTCB4", "TMG_CHKLSTCB5",
            "TMG_CHKLSTCB6", "TMG_CHKLSTCB7", "TMG_CHKLSTCB8", "TMG_CHKLSTCB9", "TMG_CHKLSTCB10",
            "TMG_CHKLSTCB11", "TMG_CHKLSTCB12", "TMG_CHKLSTCB13", "TMG_CHKLSTCB14", "TMG_CHKLSTCB15",
            "TMG_CHKLSTCB16", "TMG_CHKLSTCB17", "TMG_CHKLSTCB18", "TMG_CHKLSTCB19", "TMG_CHKLSTCB20",
            "TMG_CHKLSTCB21", "TMG_CHKLSTCB22", "TMG_CHKLSTCB23", "TMG_CHKLSTCB24", "TMG_CHKLSTCB25",
            "TMG_CHKLSTCB26", "TMG_CHKLSTCB26A", "TMG_CHKLSTCB26B", "TMG_CHKLSTCB26C", "TMG_CHKLSTCB26D",
            "TMG_CHKLSTCB26E", "TMG_CHKLSTCB26G", "TMG_CHKLSTCB26H", "TMG_CHKLSTCB26I", "TMG_CHKLSTCB26J",
            "TMG_CHKLSTCB26K", "TMG_CHKLSTCB27", "TMG_CHKLSTCB28", "TMG_CHKLSTCB29", "TMG_CHKLSTCB30",
            "TMG_CHKLSTCB31", "TMG_CHKLSTCB32",
            # Checklist comment fields (COM1-COM32)
            "TMG_CHKLSTCOM1", "TMG_CHKLSTCOM2", "TMG_CHKLSTCOM3", "TMG_CHKLSTCOM4", "TMG_CHKLSTCOM5",
            "TMG_CHKLSTCOM6", "TMG_CHKLSTCOM7", "TMG_CHKLSTCOM8", "TMG_CHKLSTCOM9", "TMG_CHKLSTCOM10",
            "TMG_CHKLSTCOM11", "TMG_CHKLSTCOM12", "TMG_CHKLSTCOM13", "TMG_CHKLSTCOM14", "TMG_CHKLSTCOM15",
            "TMG_CHKLSTCOM16", "TMG_CHKLSTCOM17", "TMG_CHKLSTCOM18", "TMG_CHKLSTCOM19", "TMG_CHKLSTCOM20",
            "TMG_CHKLSTCOM21", "TMG_CHKLSTCOM22", "TMG_CHKLSTCOM23", "TMG_CHKLSTCOM24", "TMG_CHKLSTCOM25",
            "TMG_CHKLSTCOM26", "TMG_CHKLSTCOM26A", "TMG_CHKLSTCOM26B", "TMG_CHKLSTCOM26C", "TMG_CHKLSTCOM26D",
            "TMG_CHKLSTCOM26E", "TMG_CHKLSTCOM26F", "TMG_CHKLSTCOM26G", "TMG_CHKLSTCOM26H", "TMG_CHKLSTCOM26I",
            "TMG_CHKLSTCOM26J", "TMG_CHKLSTCOM26K", "TMG_CHKLSTCOM27", "TMG_CHKLSTCOM28", "TMG_CHKLSTCOM29",
            "TMG_CHKLSTCOM30", "TMG_CHKLSTCOM31", "TMG_CHKLSTCOM32",
            # Checklist date fields (DATE1-DATE32)
            "TMG_CHKLSTDATE1", "TMG_CHKLSTDATE2", "TMG_CHKLSTDATE3", "TMG_CHKLSTDATE4", "TMG_CHKLSTDATE5",
            "TMG_CHKLSTDATE6", "TMG_CHKLSTDATE7", "TMG_CHKLSTDATE8", "TMG_CHKLSTDATE9", "TMG_CHKLSTDATE10",
            "TMG_CHKLSTDATE11", "TMG_CHKLSTDATE12", "TMG_CHKLSTDATE13", "TMG_CHKLSTDATE14", "TMG_CHKLSTDATE15",
            "TMG_CHKLSTDATE16", "TMG_CHKLSTDATE17", "TMG_CHKLSTDATE18", "TMG_CHKLSTDATE19", "TMG_CHKLSTDATE20",
            "TMG_CHKLSTDATE21", "TMG_CHKLSTDATE22", "TMG_CHKLSTDATE23", "TMG_CHKLSTDATE24", "TMG_CHKLSTDATE25",
            "TMG_CHKLSTDATE26", "TMG_CHKLSTDATE26A", "TMG_CHKLSTDATE26B", "TMG_CHKLSTDATE26C", "TMG_CHKLSTDATE26D",
            "TMG_CHKLSTDATE26E", "TMG_CHKLSTDATE26F", "TMG_CHKLSTDATE26G", "TMG_CHKLSTDATE26H", "TMG_CHKLSTDATE26I",
            "TMG_CHKLSTDATE26J", "TMG_CHKLSTDATE26K", "TMG_CHKLSTDATE27", "TMG_CHKLSTDATE28", "TMG_CHKLSTDATE29",
            "TMG_CHKLSTDATE30", "TMG_CHKLSTDATE31", "TMG_CHKLSTDATE32",
            # Checklist Q fields (Q1-Q32)
            "TMG_CHKLSTQ1", "TMG_CHKLSTQ2", "TMG_CHKLSTQ3", "TMG_CHKLSTQ4", "TMG_CHKLSTQ5",
            "TMG_CHKLSTQ6", "TMG_CHKLSTQ7", "TMG_CHKLSTQ8", "TMG_CHKLSTQ9", "TMG_CHKLSTQ10",
            "TMG_CHKLSTQ11", "TMG_CHKLSTQ12", "TMG_CHKLSTQ13", "TMG_CHKLSTQ14", "TMG_CHKLSTQ15",
            "TMG_CHKLSTQ16", "TMG_CHKLSTQ17", "TMG_CHKLSTQ18", "TMG_CHKLSTQ19", "TMG_CHKLSTQ20",
            "TMG_CHKLSTQ21", "TMG_CHKLSTQ22", "TMG_CHKLSTQ23", "TMG_CHKLSTQ24", "TMG_CHKLSTQ25",
            "TMG_CHKLSTQ26", "TMG_CHKLSTQ26A", "TMG_CHKLSTQ26B", "TMG_CHKLSTQ26C", "TMG_CHKLSTQ26D",
            "TMG_CHKLSTQ26E", "TMG_CHKLSTQ26F", "TMG_CHKLSTQ26G", "TMG_CHKLSTQ26H", "TMG_CHKLSTQ26I",
            "TMG_CHKLSTQ26J", "TMG_CHKLSTQ26K", "TMG_CHKLSTQ27", "TMG_CHKLSTQ28", "TMG_CHKLSTQ29",
            "TMG_CHKLSTQ30", "TMG_CHKLSTQ31", "TMG_CHKLSTQ32",
            # Additional custom fields
            "TMG_CONFIGURENOTIFY", "TMG_CONRETDET", "TMG_CONRETENTION", "TMG_CONSIGNED",
            "TMG_DAYSTONOTIFY", "TMG_DOCAWARDJUST", "TMG_INCLUDESMAINT", "TMG_INSURANCEREQ",
            "TMG_LEASETOOWN", "TMG_NOTIFYCONTACT", "TMG_NOTIFYONMOVE", "TMG_OUTSIDEMAINT",
            "TMG_PAYMENTDET", "TMG_SELFINSURED", "TMG_SHIPMETHOD", "TMG_SOFTMAINTINC",
            "TMG_SOLESOURCE", "TMG_SUBONRETURN", "TMG_TECHREFRESH", "TMG_TIMEUNIT",
            "TMG_TRANSFERWARR", "TMG_WARRDURATION", "TMG_WFADMIN", "TMG_WFMGR",
            "TMG_CONSKIPFLAG", "TMG_SENDMETHOD", "TMG_SENDSTATUS"
        ]
        
        # Set all fields to readonly
        mbo.setFieldFlag(masterviewReadonly, MboConstants.READONLY, True)
        logger.debug(className + ": Master Contract fields set to readonly for APPR status")
    
except Exception as e:
    logger.error(className + ": Error in init() - " + str(e))
    raise

################################################################################
# Launch Point Configuration
################################################################################
scriptConfig = {
    "autoscript": "MASTERVIEW.INIT",
    "description": "Control field editability based on Master Contract status",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    
    "scriptLaunchPoint": [
        {
            "launchPointName": "TMG_MASTERVIEW.INIT",
            "launchPointType": "OBJECT",
            "objectName": "TMG_MASTERVIEW",
            "description": "Initialize field flags based on status",
            "initializeValue": True  # Runs after object initialization
        }
    ]
}
