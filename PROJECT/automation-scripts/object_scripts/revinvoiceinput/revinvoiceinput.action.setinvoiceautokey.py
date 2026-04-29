################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: REVINVOICEINPUT.ACTION.SETINVOICEAUTOKEY
# Object: TMG_REVINVOICEINPUT (Virtual)
#
# Author: Converted from Java MBO TMG_RevInvoiceInput
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_RevInvoiceInput.java
#                                         setInvoiceAutoKey() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Invoice Management
#
################################################################################
#
# DESCRIPTION:
#   Generates an auto-key invoice number with "-REV" suffix for reverse invoice
#   input virtual records. Uses AutoKey service to get next invoice number and
#   appends "-REV" to distinguish reverse invoices.
#
# BUSINESS REQUIREMENTS:
#   - Skip if INVOICENUM already has a value
#   - Get next AutoKey value from INVOICE.INVOICENUM
#   - Append "-REV" suffix to generated number
#   - Set field readonly after generating number
#   - Manage database connection properly
#
# CONVERTED FROM: tmg.app.invoice.virtual.TMG_RevInvoiceInput.setInvoiceAutoKey()
#   Original: Java virtual MBO method for reverse invoice numbering
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, AutoKey
from psdi.server import MXServer
from psdi.security import ConnectionKey

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_REVINVOICEINPUT")
className = "revinvoiceinput.action.setinvoiceautokey"


def set_invoice_autokey():
    # Generate auto-key invoice number with "-REV" suffix.
    # This method creates a unique invoice number for reverse invoices by:
    # 1. Getting the next AutoKey value from INVOICE.INVOICENUM
    # 2. Appending "-REV" suffix
    # 3. Setting the field readonly
    #
    # Business Rules:
    # - Only generate if INVOICENUM is empty
    # - Use AutoKey service for number generation
    # - Append "-REV" to distinguish reverse invoices
    # - Properly manage database connection
    
    logger.info(className + ": Starting auto-key generation for reverse invoice")
    
    con_key = None
    
    try:
        # Check if invoice number already set
        if mbo.getString("INVOICENUM") != "":
            logger.info(className + ": Invoice number already set, skipping auto-key generation")
            return
        
        # Get MboSetInfo and MboValueInfo for INVOICE.INVOICENUM
        mx_server = MXServer.getMXServer()
        maximo_dd = mx_server.getMaximoDD()
        mboset_info = maximo_dd.getMboSetInfo("INVOICE")
        mbo_value_info = mboset_info.getMboValueInfo("INVOICENUM")
        
        # Get user info and database connection
        user_info = mbo.getUserInfo()
        con_key = ConnectionKey(user_info)
        connection = mbo.getMboServer().getDBConnection(con_key)
        
        # Create AutoKey instance
        owner = mbo.getOwner()
        auto_key = AutoKey(connection, mbo_value_info, user_info, owner, mboset_info)
        
        # Generate next value and append "-REV" suffix
        next_value = auto_key.nextValue()
        rev_invoice_num = str(next_value) + "-REV"
        
        logger.info(className + ": Generated reverse invoice number: " + rev_invoice_num)
        
        # Set field to not readonly temporarily
        mbo.setFieldFlag("INVOICENUM", MboConstants.READONLY, False)
        
        # Set the generated invoice number
        mbo.setValue("INVOICENUM", rev_invoice_num, 
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Make field readonly
        mbo.setFieldFlag("INVOICENUM", MboConstants.READONLY, True)
        
        logger.info(className + ": Auto-key generation completed successfully")
        
    except Exception as e:
        logger.error(className + ": Error generating auto-key for reverse invoice", e)
        raise
    finally:
        # Always free database connection
        if con_key is not None:
            try:
                mbo.getMboServer().freeDBConnection(con_key)
                logger.info(className + ": Database connection freed")
            except Exception as e:
                logger.error(className + ": Error freeing database connection", e)


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

# Note: This is a custom action method
# Invoke this method when generating reverse invoice numbers

set_invoice_autokey()

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "REVINVOICEINPUT.ACTION.SETINVOICEAUTOKEY",
    "description": "Generate auto-key invoice number with -REV suffix for reverse invoices",
    "version": "1.0.0",
    "active": True,
    "logLevel": "INFO",
    "scriptLaunchPoints": [
        {
            "launchPointName": "REVINVOICEINPUT_ACTION_SETINVOICEAUTOKEY",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom action method for auto-key invoice generation with -REV suffix",
            "objectName": "REVINVOICEINPUT"
        }
    ]
}
