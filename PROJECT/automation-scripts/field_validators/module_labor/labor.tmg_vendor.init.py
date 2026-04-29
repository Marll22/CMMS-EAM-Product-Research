################
# Script: Labor Vendor Field Initialization and Action Handler
# Object/Field: LABOR.TMG_VENDOR
# Event: INITIALIZE_VALUE, ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: labor.tmg_vendor.init.py and labor.tmg_vendor.action.py
#
# Conversion: Converted from TMG_FldLaborVendor.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\labor\TMG_FldLaborVendor.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Medium, Status: Good
#
# Purpose: Sets up labor vendor lookup key mapping and initializes vendor based on default labor craft rate
#
# Business Logic:
# - Extends FldCompany for TMG_VENDOR field in LABOR
# - INITIALIZE_VALUE:
#   * Sets lookup key mapping between (orgid, tmg_vendor) and (orgid, company)
#   * Gets default LaborCraftRate from LABORCRAFTRATEDEFAULT relationship
#   * If default exists:
#     - Sets TMG_VENDOR to default vendor
#     - Makes field read-only
#   * If no default exists:
#     - Makes TMG_VENDOR required
# - ACTION:
#   * Checks first 2 characters of laborcode
#   * If laborcode starts with "X2":
#     - Creates new LaborCraftRate record
#     - Sets laborcode, orgid, vendor values
#     - Sets defaultcraft to true
#     - Uses MboConstants.NOVALIDATION (flag 2L)
#
# PWC Recommendation:
# - Complexity: Medium (50 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Labor Management, vendor associations
#
# Launch Points: 2
# - SCLABORVENDOR_INIT (LABOR.TMG_VENDOR, INITIALIZE_VALUE event)
# - SCLABORVENDOR_ACTION (LABOR.TMG_VENDOR, ACTION event)
#
# Dependencies: 
# - LABOR table
# - LABORCRAFTRATE table
# - COMPANIES table
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

logger = MXLoggerFactory.getLogger("maximo.script.labor.tmg_vendor")

# INITIALIZE_VALUE logic
try:
    labor_mbo = mbo
    vendor_value = getMboValue()
    
    logger.debug("Initializing labor vendor for: " + labor_mbo.getString("laborcode"))
    
    # Get default labor craft rate
    default_labor_craft = labor_mbo.getMboSet("LABORCRAFTRATEDEFAULT")
    
    try:
        if not default_labor_craft.isEmpty():
            default_rate = default_labor_craft.getMbo(0)
            vendor = default_rate.getString("vendor")
            
            # Set vendor from default and make read-only
            vendor_value.setValue(vendor)
            vendor_value.setReadOnly(True)
            logger.info("Set vendor to default: " + vendor + " (read-only)")
        else:
            # No default, make vendor required
            vendor_value.setRequired(True)
            logger.debug("No default vendor, field set to required")
    finally:
        default_labor_craft.close()

except Exception as e:
    logger.error("Error initializing labor vendor: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "labor.tmg_vendor.init",
    "description": "Labor Vendor Init - Set vendor from default or mark as required",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCLABORVENDOR_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LABOR",
            "attributeName": "TMG_VENDOR",
            "description": "Initialize vendor from default labor craft rate or mark as required",
            "runInitialize": True
        }
    ]
}
