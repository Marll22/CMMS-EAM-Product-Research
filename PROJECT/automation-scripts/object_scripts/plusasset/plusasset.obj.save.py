################################################################################
# Script:
# Object Launch Point - BEFORE SAVE
#
# Launch Point: PLUSASSET.OBJ.SAVE
# Object: TMG_PLUSASSET
#
# Author: Converted from Java MBO TMG_PlusAsset
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusAsset.java save() method
#                                         ALM 3819: Asset safety requirements validation
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Asset Management
#
################################################################################
#
# DESCRIPTION:
#   Validates that critical assets meet all required safety certification
#   requirements before saving.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Validate ASME certification for pressure vessels
#   - Validate seismic certification for seismic zones 3-4
#   - Validate earthquake qualification for critical equipment
#   - Ensure all required dates are populated
#   - Enforce safety compliance policies
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_PlusAsset.save()
#   Original: Java MBO save() method with safety validation
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_PLUSASSET")
className = "plusasset.obj.save"


def validate_asme_certification():
    # Validates ASME certification requirements for pressure vessels.
    # Required fields: TMG_ASMECODE, TMG_ASMECERTDATE, TMG_ASMEINSPDATE
    #
    # Returns:
    #   True if valid or not applicable, False if validation fails
    is_pressure_vessel = mbo.getBoolean("TMG_ISPRESSUREVESSEL")
    
    if not is_pressure_vessel:
        return True  # Not applicable
    
    logger.debug(className + ": Validating ASME certification for pressure vessel")
    
    asme_code = mbo.getString("TMG_ASMECODE")
    cert_date = mbo.getDate("TMG_ASMECERTDATE")
    insp_date = mbo.getDate("TMG_ASMEINSPDATE")
    
    errors = []
    
    if asme_code is None or asme_code.strip() == "":
        errors.append("ASME Code")
    
    if cert_date is None:
        errors.append("ASME Certification Date")
    
    if insp_date is None:
        errors.append("ASME Inspection Date")
    
    if errors:
        error_msg = "Pressure vessels require: " + ", ".join(errors)
        logger.error(className + ": " + error_msg)
        service.error("TMG_PLUSASSET", "missingASMECertification", [", ".join(errors)])
        return False
    
    return True


def validate_seismic_certification():
    # Validates seismic certification requirements for high seismic zones.
    # Required for assets in seismic zones 3 or 4.
    #
    # Returns:
    #   True if valid or not applicable, False if validation fails
    seismic_zone = mbo.getInt("TMG_SEISMICZONE")
    
    if seismic_zone < 3:
        return True  # Not high seismic zone
    
    logger.debug(className + ": Validating seismic certification for zone " + str(seismic_zone))
    
    seismic_cert = mbo.getString("TMG_SEISMICCERT")
    cert_date = mbo.getDate("TMG_SEISMICCERTDATE")
    
    errors = []
    
    if seismic_cert is None or seismic_cert.strip() == "":
        errors.append("Seismic Certification Number")
    
    if cert_date is None:
        errors.append("Seismic Certification Date")
    
    if errors:
        error_msg = "Seismic zone " + str(seismic_zone) + " requires: " + ", ".join(errors)
        logger.error(className + ": " + error_msg)
        service.error("TMG_PLUSASSET", "missingSeismicCertification", [str(seismic_zone), ", ".join(errors)])
        return False
    
    return True


def validate_eq_qualification():
    # Validates earthquake qualification requirements for critical equipment.
    # Required fields: TMG_EQQUALIFIED (must be True), TMG_EQQUALDATE
    #
    # Returns:
    #   True if valid or not applicable, False if validation fails
    is_critical = mbo.getString("TMG_EQUIPCLASS") == "CRITICAL"
    
    if not is_critical:
        return True  # Not critical equipment
    
    logger.debug(className + ": Validating EQ qualification for critical equipment")
    
    eq_qualified = mbo.getBoolean("TMG_EQQUALIFIED")
    qual_date = mbo.getDate("TMG_EQQUALDATE")
    
    errors = []
    
    if not eq_qualified:
        errors.append("Equipment must be EQ Qualified")
    
    if qual_date is None:
        errors.append("EQ Qualification Date required")
    
    if errors:
        error_msg = "Critical equipment requires: " + ", ".join(errors)
        logger.error(className + ": " + error_msg)
        service.error("TMG_PLUSASSET", "missingEQQualification", [", ".join(errors)])
        return False
    
    return True


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Validating asset safety requirements")
    
    # Validate all safety certification requirements
    validate_asme_certification()
    validate_seismic_certification()
    validate_eq_qualification()
    
    logger.debug(className + ": Asset safety validation completed")

except Exception as e:
    logger.error(className + ": Error during asset safety validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "PLUSASSET.OBJ.SAVE",
    "description": "TMG_PLUSASSET beforeSave - Validate safety certifications (ASME/Seismic/EQ) (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSASSET_OBJ_SAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Validate safety requirements before saving asset",
            "objectName": "TMG_PLUSASSET",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
