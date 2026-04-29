################################################################################
# Script: poline.storeloc.action.py
# Extension: IBE7
# Author: Charles Mahan
# Date: 2010-11-23
#
# Description:
# Field validation script for POLINE.STORELOC that updates accrual logic when
# store location changes. Calls IBE7-specific code to modify TMG_ACCRUEONREC
# flag and GLCREDITACCT fields based on store location.
#
# Business Logic:
# - When store location changes: Updates accrual-on-receipt flag
# - Sets GL credit account based on store location configuration
# - Uses TMG_PlusPOLine.updateAccrueOnReceipt() utility method
#
# TR/PPM References:
# - IBE7 implementation (Accrual on receipt logic)
#
# Dependencies:
# - FldPurStoreloc (parent class logic)
# - TMG_PlusPOLine.updateAccrueOnReceipt() (accrual logic utility)
# - LOCATIONS table (store location definitions)
#
# Launch Point: SCPOLINEPURSTORELOC_ACTION
# Object: POLINE
# Event: ACTION
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runAction - Execute when STORELOC field changes
################################################################################
def runAction():
    """
    Handles store location change logic. Updates accrual-on-receipt settings
    and GL credit account based on the selected store location.
    """
    poline_mbo = mbo_value.getMbo()
    
    # Call utility method to update accrual on receipt settings
    # This is the IBE7-specific code that modifies:
    # - TMG_ACCRUEONREC flag
    # - GLCREDITACCT field
    update_accrue_on_receipt(poline_mbo)


################################################################################
# Helper Functions
################################################################################
def update_accrue_on_receipt(poline_mbo):
    """
    Updates accrual-on-receipt flag and GL credit account based on store location.
    This calls the TMG_PlusPOLine.updateAccrueOnReceipt() Java utility method.
    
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
    "autoscript": "TMG.POLINE.STORELOC.ACTION",
    "description": "Update accrual-on-receipt settings when store location changes",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2010-11-23",
    "references": ["IBE7"],
    "launchpoints": [
        {
            "name": "SCPOLINEPURSTORELOC_ACTION",
            "object": "POLINE",
            "attribute": "STORELOC",
            "event": "ACTION",
            "description": "Update accrual logic when store location changes"
        }
    ]
}
