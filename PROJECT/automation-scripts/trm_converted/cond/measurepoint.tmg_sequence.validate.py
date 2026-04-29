# ============================================================================
# Maximo Automation Script: measurepoint.tmg_sequence.validate.py
# Attribute Launch Point - MEASUREPOINT.TMG_SEQUENCE (and related fields)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: measurepoint.tmg_sequence.validate.py
# - Launch Point: MEASUREPOINT (Attribute)
# - Attribute: tmg_sequence, tmg_source, tmg_servicein, tmg_serviceout, tmg_turngear
# - Event: validate
# - scriptConfig:
#     validate: true
#
# Description:
# ------------
# Save nonpersistent custom fields (tmg_sequence, tmg_source, tmg_servicein, 
# tmg_serviceout, tmg_turngear) to persistent fields in ASSETMETER or 
# LOCATIONMETER tables when they are modified.
#
# Business Requirements:
# ----------------------
# - Detect when any of the 5 custom fields have changed
# - If ASSETMETER record exists, update fields in ASSETMETER
# - If no ASSETMETER but LOCATIONMETER exists, update LOCATIONMETER
# - Only update when values have actually changed (not equal to initial value)
#
# Dependencies:
# -------------
# - MEASUREPOINT.ASSETMETER relationship
# - MEASUREPOINT.LOCATIONMETER relationship
# - Custom fields: TMG_SEQUENCE, TMG_SOURCE, TMG_SERVICEIN, TMG_SERVICEOUT, TMG_TURNGEAR
#
# Source TRM Rule:
# ----------------
# - TRM File: cond_rules.xml
# - TRM Event: OnValidate
# - Rule ID: 0431513760618460849
# - Modified By: X2FAWLEY
# - Modified Date: 2016-03-31 10:00:18
#
# ============================================================================

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.measurepoint.tmg_sequence.validate")

try:
    # This script is triggered when ANY of the 5 custom fields are validated
    # Per TRM original logic: Check if ANY field has changed from initial value and sync ALL fields
    # TRM uses: field != field.initialvalue
    
    # Check if any of the fields have changed from their initial value
    # Using getMboInitialValue() to compare with current value (equivalent to TRM's initialvalue)
    changed = False
    
    if (mbo.toBeAdded() or 
        mbo.getMboValue("TMG_SEQUENCE").getInitialValue() != mbo.getMboValue("TMG_SEQUENCE").getValue() or
        mbo.getMboValue("TMG_SOURCE").getInitialValue() != mbo.getMboValue("TMG_SOURCE").getValue() or
        mbo.getMboValue("TMG_SERVICEIN").getInitialValue() != mbo.getMboValue("TMG_SERVICEIN").getValue() or
        mbo.getMboValue("TMG_SERVICEOUT").getInitialValue() != mbo.getMboValue("TMG_SERVICEOUT").getValue() or
        mbo.getMboValue("TMG_TURNGEAR").getInitialValue() != mbo.getMboValue("TMG_TURNGEAR").getValue()):
        changed = True
    
    if changed:
        # Try to update ASSETMETER first
        assetmeter_set = mbo.getMboSet("ASSETMETER")
        if not assetmeter_set.isEmpty():
            assetmeter = assetmeter_set.getMbo(0)
            if assetmeter is not None:
                # Copy all fields from MEASUREPOINT to ASSETMETER (unconditional assignment)
                if not mbo.isNull("TMG_SEQUENCE"):
                    assetmeter.setValue("SEQUENCE", mbo.getInt("TMG_SEQUENCE"), MboConstants.NOACCESSCHECK)
                if not mbo.isNull("TMG_SOURCE"):
                    assetmeter.setValue("TMG_SOURCE", mbo.getString("TMG_SOURCE"), MboConstants.NOACCESSCHECK)
                
                # Boolean fields - always set
                assetmeter.setValue("TMG_SERVICEIN", mbo.getBoolean("TMG_SERVICEIN"), MboConstants.NOACCESSCHECK)
                assetmeter.setValue("TMG_SERVICEOUT", mbo.getBoolean("TMG_SERVICEOUT"), MboConstants.NOACCESSCHECK)
                assetmeter.setValue("TMG_TURNGEAR", mbo.getBoolean("TMG_TURNGEAR"), MboConstants.NOACCESSCHECK)
                
                logger.debug("Saved nonpersistent fields to ASSETMETER for MEASUREPOINT: " + 
                             str(mbo.getString("METERNAME")))
        
        # If no ASSETMETER, try LOCATIONMETER
        else:
            locationmeter_set = mbo.getMboSet("LOCATIONMETER")
            if not locationmeter_set.isEmpty():
                locationmeter = locationmeter_set.getMbo(0)
                if locationmeter is not None:
                    # Copy all fields from MEASUREPOINT to LOCATIONMETER (unconditional assignment)
                    if not mbo.isNull("TMG_SEQUENCE"):
                        locationmeter.setValue("SEQUENCE", mbo.getInt("TMG_SEQUENCE"), MboConstants.NOACCESSCHECK)
                    if not mbo.isNull("TMG_SOURCE"):
                        locationmeter.setValue("TMG_SOURCE", mbo.getString("TMG_SOURCE"), MboConstants.NOACCESSCHECK)
                    
                    # Boolean fields - always set
                    locationmeter.setValue("TMG_SERVICEIN", mbo.getBoolean("TMG_SERVICEIN"), MboConstants.NOACCESSCHECK)
                    locationmeter.setValue("TMG_SERVICEOUT", mbo.getBoolean("TMG_SERVICEOUT"), MboConstants.NOACCESSCHECK)
                    locationmeter.setValue("TMG_TURNGEAR", mbo.getBoolean("TMG_TURNGEAR"), MboConstants.NOACCESSCHECK)
                    
                    logger.debug("Saved nonpersistent fields to LOCATIONMETER for MEASUREPOINT: " + 
                                 str(mbo.getString("METERNAME")))

except Exception as e:
    logger.error("Error in measurepoint.tmg_sequence.validate: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MEASUREPOINT.TMG_SEQUENCE.VALIDATE",
    "description": "Validate TMG_SEQUENCE and related fields for MEASUREPOINT (converted from cond_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MEASUREPOINT_SC_SEQUENCE_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate TMG_SEQUENCE for MEASUREPOINT",
            "objectName": "MEASUREPOINT",
            "attributeName": "TMG_SEQUENCE",
            "validate": True
        },
        {
            "launchPointName": "MEASUREPOINT_SC_SOURCE_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate TMG_SOURCE for MEASUREPOINT",
            "objectName": "MEASUREPOINT",
            "attributeName": "TMG_SOURCE",
            "validate": True
        },
        {
            "launchPointName": "MEASUREPOINT_SC_SERVICEIN_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate TMG_SERVICEIN for MEASUREPOINT",
            "objectName": "MEASUREPOINT",
            "attributeName": "TMG_SERVICEIN",
            "validate": True
        },
        {
            "launchPointName": "MEASUREPOINT_SC_SERVICEOUT_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate TMG_SERVICEOUT for MEASUREPOINT",
            "objectName": "MEASUREPOINT",
            "attributeName": "TMG_SERVICEOUT",
            "validate": True
        },
        {
            "launchPointName": "MEASUREPOINT_SC_TURNGEAR_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Validate TMG_TURNGEAR for MEASUREPOINT",
            "objectName": "MEASUREPOINT",
            "attributeName": "TMG_TURNGEAR",
            "validate": True
        }
    ]
}
