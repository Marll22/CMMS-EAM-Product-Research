################################################################################
# Script: itemorginfo.tmg_capitalized.action.py
# Extension: IN-D01
# Author: Samidha Parab
# Date: 2008-06-30
#
# Description:
# Field validation script for ITEMORGINFO.TMG_CAPITALIZED that controls the
# editability of the capitalized flag and capital account field. Makes
# TMG_CAPITALIZED readonly once set to 'Y', and controls TMG_CAPITALACC
# editability based on capitalized status.
#
# Business Logic:
# - INITIALIZE:
#   * For existing records with TMG_CAPITALIZED = 'Y': Makes field readonly
#   * Makes TMG_CAPITALACC readonly for existing records
#
# - ACTION (when TMG_CAPITALIZED changes):
#   * If checked (Y): Makes TMG_CAPITALACC editable
#   * If unchecked: Clears TMG_CAPITALACC and makes it readonly
#
# Financial Accounting Purpose:
# Once an item is marked as capitalized, it cannot be unmarked to prevent
# accounting issues. The capital account can only be set when capitalized is true.
#
# TR/PPM References:
# - IN-D01: Capitalized item accounting extension
#
# Dependencies:
# - MboValueAdapter (parent class)
# - ITEMORGINFO.TMG_CAPITALIZED (boolean/ALN field)
# - ITEMORGINFO.TMG_CAPITALACC (capital account GL string)
#
# Launch Point: SCITEMCAP_INIT, SCITEMCAP_ACTION
# Object: ITEMORGINFO
# Event: INITIALIZE, ACTION
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runInitialize - Execute when record is loaded
################################################################################
def runInitialize():
    """
    Sets readonly status for capitalized field and capital account on record load.
    Once capitalized is 'Y', it becomes readonly. Capital account is always readonly
    for existing records until capitalized is changed.
    """
    itemorginfo_mbo = mbo_value.getMbo()
    
    # Only process existing records
    if itemorginfo_mbo.toBeAdded():
        return
    
    # If already capitalized, make the field readonly
    if itemorginfo_mbo.getString("TMG_CAPITALIZED").upper() == "Y":
        # Flag 7L = READONLY
        itemorginfo_mbo.setFieldFlag("TMG_CAPITALIZED", 7, True)
    
    # Make capital account readonly for existing records
    itemorginfo_mbo.setFieldFlag("TMG_CAPITALACC", 7, True)


################################################################################
# runAction - Execute when TMG_CAPITALIZED field changes
################################################################################
def runAction():
    """
    Handles capitalized flag changes. Controls the editability of TMG_CAPITALACC
    based on the capitalized status.
    """
    itemorginfo_mbo = mbo_value.getMbo()
    
    # If capitalized is checked, enable capital account field
    if itemorginfo_mbo.getBoolean("TMG_CAPITALIZED"):
        # Flag 7L = READONLY
        itemorginfo_mbo.setFieldFlag("TMG_CAPITALACC", 7, False)
    else:
        # If not capitalized, clear and readonly capital account
        clear_capital_account(itemorginfo_mbo)
        itemorginfo_mbo.setFieldFlag("TMG_CAPITALACC", 7, True)


################################################################################
# Helper Functions
################################################################################
def clear_capital_account(itemorginfo_mbo):
    """
    Clears the TMG_CAPITALACC field by setting it to null.
    Uses internal _setValueNull() method.
    
    Args:
        itemorginfo_mbo: The ITEMORGINFO MboRemote object
    """
    # Get the MboValue for TMG_CAPITALACC
    capital_acc_value = itemorginfo_mbo.getMboValue("TMG_CAPITALACC")
    
    # Set to null using internal method
    capital_acc_value._setValueNull()


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.ITEMORGINFO.CAPITALIZED.ACTION",
    "description": "Control editability of capitalized flag and capital account for financial accounting",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-06-30",
    "references": ["IN-D01"],
    "launchpoints": [
        {
            "name": "SCITEMCAP_INIT",
            "object": "ITEMORGINFO",
            "attribute": "TMG_CAPITALIZED",
            "event": "INITIALIZE",
            "description": "Set readonly state for capitalized and capital account on load"
        },
        {
            "name": "SCITEMCAP_ACTION",
            "object": "ITEMORGINFO",
            "attribute": "TMG_CAPITALIZED",
            "event": "ACTION",
            "description": "Control capital account editability when capitalized changes"
        }
    ]
}
