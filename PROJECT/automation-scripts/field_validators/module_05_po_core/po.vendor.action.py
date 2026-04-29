################################################################################
# Script: po.vendor.action.py
# Extension: IBE7
# Author: Charles Mahan
# Date: 2010-12-04
#
# Description:
# Field validation script for PO.VENDOR that updates accrual logic for all PO
# lines when vendor changes. Calls IBE7-specific code to modify TMG_ACCRUEONREC
# flag and GLCREDITACCT fields for each PO line.
#
# Business Logic:
# - When vendor changes: Iterates through all PO lines
# - For each line: Updates accrual-on-receipt flag based on vendor/item/location
# - Sets GL credit account for each line
# - Uses TMG_PlusPOLine.updateAccrueOnReceipt() utility method
#
# TR/PPM References:
# - IBE7 implementation (Accrual on receipt logic)
#
# Dependencies:
# - PlusFldVendor (parent class logic)
# - TMG_PlusPOLine.updateAccrueOnReceipt() (accrual logic utility)
# - POLINE relationship
#
# Launch Point: SCPOVENDOR_ACTION
# Object: PO
# Event: ACTION
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runAction - Execute when VENDOR field changes
################################################################################
def runAction():
    """
    Handles vendor change logic. Updates accrual-on-receipt settings for all
    PO lines when vendor is selected or changed.
    """
    po_mbo = mbo_value.getMbo()
    
    # Get all PO lines
    po_lines_set = po_mbo.getMboSet("POLINE")
    count = po_lines_set.count()
    
    # Update accrual settings for each PO line
    for i in range(count):
        po_line_mbo = po_lines_set.getMbo(i)
        update_accrue_on_receipt(po_line_mbo)
    
    # Close the set
    po_lines_set.close()


################################################################################
# Helper Functions
################################################################################
def update_accrue_on_receipt(poline_mbo):
    """
    Updates accrual-on-receipt flag and GL credit account for a PO line.
    This calls the TMG_PlusPOLine.updateAccrueOnReceipt() Java utility method.
    
    The utility method sets:
    - TMG_ACCRUEONREC flag based on vendor/item/location
    - GLCREDITACCT field for proper accounting
    
    Args:
        poline_mbo: The POLINE MboRemote object
    """
    from tmg.plus.app.po import TMG_PlusPOLine
    
    # Call the static utility method to update accrual settings
    TMG_PlusPOLine.updateAccrueOnReceipt(poline_mbo)


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.PO.VENDOR.ACTION",
    "description": "Update accrual-on-receipt settings for all PO lines when vendor changes",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2010-12-04",
    "references": ["IBE7"],
    "launchpoints": [
        {
            "name": "SCPOVENDOR_ACTION",
            "object": "PO",
            "attribute": "VENDOR",
            "event": "ACTION",
            "description": "Update accrual logic for all PO lines when vendor changes"
        }
    ]
}
