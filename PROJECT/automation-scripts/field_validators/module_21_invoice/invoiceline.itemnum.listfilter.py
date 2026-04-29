################
# Script: Invoice Line Item Number List Filter
# Object/Field: INVOICELINE.ITEMNUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: invoiceline.itemnum.listfilter.py
#
# Conversion: Converted from TMG_FldInvoiceLineItemNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\invoice\TMG_FldInvoiceLineItemNum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Filter item lookup to exclude PENDING and OBSOLETE items from invoice lines
#
# Business Logic:
# - Filters items at organization level (ITEMORGINFO)
# - Excludes items with status PENDING or OBSOLETE
# - Uses SYNONYMDOMAIN to translate TMG_ITEMSTATUS domain values
# - Respects invoice line organization context
# - Only active items can be invoiced
# - Invoice data quality and financial accuracy
# - SC-6.15 Item Status Extension - consistent with contracts/POs
# - Identical logic to contract line item filtering
#
# PWC Recommendation:
# - Complexity: Medium
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Item status enforcement on invoice line items
#
# Launch Points: 1
# - SCINVOICELINEITEMNUM_LIST (INVOICELINE.ITEMNUM, RETRIEVE_LIST event)
#
# Dependencies: ITEMORGINFO, SYNONYMDOMAIN (TMG_ITEMSTATUS domain)
#
# Revision:
# Date        User                        Comment
# 2025-01-15  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldInvoiceLineItemNum.java (v1.5, TR006318, TR004466)
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.invoiceline.itemnum")

# Get the MboValue and MBO
mbo_value = mbo
invoiceline_mbo = mbo_value.getMbo()

try:
    logger.debug("=== Invoice Line Item Number List Filter ===")
    logger.debug("Invoice line org: {}".format(invoiceline_mbo.getString("orgid")))
    
    # Get the item list
    item_list = mbo_value.getList()
    
    # Build SQL format for filtering - exclude PENDING and OBSOLETE items
    sql_format = SqlFormat(
        invoiceline_mbo,
        """itemnum in (
            select itemnum from itemorginfo 
            where orgid=:orgid 
            and status not in (
                select value from synonymdomain 
                where domainid='TMG_ITEMSTATUS' 
                and maxvalue in ('PENDING','OBSOLETE')
            )
        )"""
    )
    
    # Apply the WHERE clause
    item_list.setWhere(sql_format.format())
    
    logger.debug("Applied item status filter - excluding PENDING and OBSOLETE items")

except Exception as e:
    logger.error("Error in invoice line item number list filter: {}".format(str(e)))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "invoiceline.itemnum.listfilter",
    "description": "Invoice Line Item Number List Filter - Exclude PENDING/OBSOLETE items",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCINVOICELINEITEMNUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Filters item lookup to exclude PENDING/OBSOLETE items (SC-6.15)",
            "objectName": "INVOICELINE",
            "attributeName": "ITEMNUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
