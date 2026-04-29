################################################################################
# Script:
# Object Launch Point - SAVE
#
# Launch Point: SERVRECTRANS.OBJ.SAVE
# Object: SERVRECTRANS
#
# Author: Converted from Java MBO TMG_ServRecTrans
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-01-XX  Automation                  Converted from TMG_ServRecTrans.java save() method
#                                         PO date management and cost line tracking
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Medium
# - Status: Good
# - Business Area: Purchasing/Receipts
#
################################################################################
#
# DESCRIPTION:
#   Updates PO dates and handles cost line numbers on service receipt transactions.
#   For RETURN transactions, copies cost line number from parent RECEIPT.
#   For RECEIPT/RETURN, updates PO last activity date and calculates expected
#   close date (last activity + 120 days).
#
# CONVERTED FROM: tmg.app.servrectrans.TMG_ServRecTrans.save()
#   Original: Java MBO save method
#
################################################################################

from java.util import Calendar, Date
from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.SERVRECTRANS")
className = "servrectrans.obj.save"

try:
    logger.debug(className + ": Entering SAVE event")
    
    issue_type = mbo.getString("ISSUETYPE").upper()
    
    # Handle RETURN issue type - copy cost line number from parent receipt
    if issue_type == "RETURN":
        logger.debug(className + ": Processing RETURN transaction")
        issueType = mbo.getTranslator().toExternalDefaultValue("ISSUETYP", "RECEIPT", mbo)
        
        parent_rec_mboset = mbo.getMboSet("$TMG_ReceiptForThisReturn", "SERVRECTRANS", 
                                          "servrectransid = '" + str(mbo.getLong("RECEIPTREF")) + 
                                          "' and issuetype = '" + issueType + "'")
        
        if parent_rec_mboset is not None and not parent_rec_mboset.isEmpty():
            parent_rec_mbo = parent_rec_mboset.getMbo(0)
            
            if parent_rec_mbo is not None:
                cost_line = parent_rec_mbo.getString("TMG_COSTLINENUM")
                logger.debug(className + ": Copying cost line number: " + str(cost_line))
                mbo.setValue("TMG_COSTLINENUM", cost_line,
                            MboConstants.NOVALIDATION | MboConstants.NOACCESSCHECK | MboConstants.NOACTION)
        
        if parent_rec_mboset is not None:
            parent_rec_mboset.close()
    
    # Update PO last activity date and expected close date for RECEIPT and RETURN
    if issue_type in ["RECEIPT", "RETURN"]:
        logger.debug(className + ": Updating PO dates for " + issue_type)
        po_mbo = mbo.getPO()
        
        if po_mbo is not None:
            exp_close_date = po_mbo.getDate("tmg_expclosedate")
            last_activity_date = po_mbo.getDate("tmg_lastactivitydate")
            current_date = Date()
            
            # Update last activity date if null or before current date
            if po_mbo.getMboValueData("tmg_lastactivitydate").isNull():
                po_mbo.setValue("tmg_lastactivitydate", 
                              mbo.getMXServer().getDate(),
                              MboConstants.NOACCESSCHECK)
                last_activity_date = current_date
            else:
                if po_mbo.getDate("tmg_lastactivitydate").before(current_date):
                    po_mbo.setValue("tmg_lastactivitydate", 
                                  mbo.getMXServer().getDate(),
                                  MboConstants.NOACCESSCHECK)
                    last_activity_date = current_date
            
            # Calculate expected close date (last activity + 120 days)
            calendar1 = Calendar.getInstance()
            calendar2 = Calendar.getInstance()
            
            calendar1.set(last_activity_date.getYear(), 
                         last_activity_date.getMonth(), 
                         last_activity_date.getDate())
            calendar2.set(exp_close_date.getYear(), 
                         exp_close_date.getMonth(), 
                         exp_close_date.getDate())
            
            calendar1.add(Calendar.DATE, 120)
            
            last_activity_date_120 = Date(calendar1.get(Calendar.YEAR), 
                                           calendar1.get(Calendar.MONTH),
                                           calendar1.get(Calendar.DAY_OF_MONTH))
            
            # Update expected close date if current date is before last activity + 120
            if calendar2.compareTo(calendar1) < 0:
                logger.debug(className + ": Updating expected close date to 120 days from last activity")
                po_mbo.setValue("tmg_expclosedate", 
                              last_activity_date_120,
                              MboConstants.NOACCESSCHECK)
    
    logger.debug(className + ": Exiting SAVE event")
    
except Exception as e:
    logger.error(className + ": Error in SAVE event", e)
    raise

scriptConfig = {
    "autoscript": "SERVRECTRANS.OBJ.SAVE",
    "description": "Update PO dates and cost line numbers on service receipt transactions",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "objectName": "SERVRECTRANS",
            "launchPointType": "OBJECT",
            "launchPointName": "SERVRECTRANS_OBJ_SAVE",
            "description": "Handle PO date updates and cost line tracking for RECEIPT/RETURN transactions",
            "active": True,
            "save": True,
            "add": False,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}

# scriptConfig: This script handles service receipt transaction save logic.
# Register as: OBJECT (Object Launch Point)
# Object: SERVRECTRANS
# Event: SAVE (beforeSave)
# Active: True
