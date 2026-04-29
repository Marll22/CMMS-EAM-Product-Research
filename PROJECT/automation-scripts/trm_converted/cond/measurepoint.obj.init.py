# ============================================================================
# Maximo Automation Script: measurepoint.obj.init.py
# Object Launch Point - MEASUREPOINT (Condition Monitoring)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: measurepoint.obj.init.py
# - Launch Point: MEASUREPOINT (Object)
# - Event: initializeValue / init
# - scriptConfig:
#     initializeValue: true
#
# Description:
# ------------
# Load nonpersistent custom fields from persistent fields in ASSETMETER or 
# LOCATIONMETER tables. This allows condition monitoring data to be 
# synchronized from the meter tables into the MEASUREPOINT record.
#
# Business Requirements:
# ----------------------
# - Check if MEASUREPOINT has related ASSETMETER records
# - If found, copy sequence, source, servicein, serviceout, and turngear
# - If no ASSETMETER, check LOCATIONMETER records
# - Copy same fields from LOCATIONMETER if found
# - Suppress validations during field population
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
# - TRM Event: OnInit
# - Rule ID: 0431507270127209532
# - Modified By: MAXADMIN
# - Modified Date: 2023-10-16 16:19:49
#
# ============================================================================

from psdi.mbo import MboConstants, MboSetRemote
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.measurepoint.obj.init")

try:
    # Suppress validations while loading nonpersistent fields
    # Note: Python/Jython doesn't have direct equivalent of "fields.suppressValidations"
    # We'll use NOACCESSCHECK flag when setting values
    
    # Check for ASSETMETER records first
    assetmeter_set = mbo.getMboSet("ASSETMETER")
    if not assetmeter_set.isEmpty():
        assetmeter = assetmeter_set.getMbo(0)
        if assetmeter is not None:
            # Copy fields from ASSETMETER to MEASUREPOINT
            if not assetmeter.isNull("SEQUENCE"):
                mbo.setValue("TMG_SEQUENCE", assetmeter.getInt("SEQUENCE"), MboConstants.NOACCESSCHECK)
            if not assetmeter.isNull("TMG_SOURCE"):
                mbo.setValue("TMG_SOURCE", assetmeter.getString("TMG_SOURCE"), MboConstants.NOACCESSCHECK)
            if not assetmeter.isNull("TMG_SERVICEIN"):
                mbo.setValue("TMG_SERVICEIN", assetmeter.getBoolean("TMG_SERVICEIN"), MboConstants.NOACCESSCHECK)
            if not assetmeter.isNull("TMG_SERVICEOUT"):
                mbo.setValue("TMG_SERVICEOUT", assetmeter.getBoolean("TMG_SERVICEOUT"), MboConstants.NOACCESSCHECK)
            if not assetmeter.isNull("TMG_TURNGEAR"):
                mbo.setValue("TMG_TURNGEAR", assetmeter.getBoolean("TMG_TURNGEAR"), MboConstants.NOACCESSCHECK)
            
            logger.debug("Loaded nonpersistent fields from ASSETMETER for MEASUREPOINT: " + 
                         str(mbo.getString("METERNAME")))
    
    # If no ASSETMETER, check for LOCATIONMETER records
    else:
        locationmeter_set = mbo.getMboSet("LOCATIONMETER")
        if not locationmeter_set.isEmpty():
            locationmeter = locationmeter_set.getMbo(0)
            if locationmeter is not None:
                # Copy fields from LOCATIONMETER to MEASUREPOINT
                if not locationmeter.isNull("SEQUENCE"):
                    mbo.setValue("TMG_SEQUENCE", locationmeter.getInt("SEQUENCE"), MboConstants.NOACCESSCHECK)
                if not locationmeter.isNull("TMG_SOURCE"):
                    mbo.setValue("TMG_SOURCE", locationmeter.getString("TMG_SOURCE"), MboConstants.NOACCESSCHECK)
                if not locationmeter.isNull("TMG_SERVICEIN"):
                    mbo.setValue("TMG_SERVICEIN", locationmeter.getBoolean("TMG_SERVICEIN"), MboConstants.NOACCESSCHECK)
                if not locationmeter.isNull("TMG_SERVICEOUT"):
                    mbo.setValue("TMG_SERVICEOUT", locationmeter.getBoolean("TMG_SERVICEOUT"), MboConstants.NOACCESSCHECK)
                if not locationmeter.isNull("TMG_TURNGEAR"):
                    mbo.setValue("TMG_TURNGEAR", locationmeter.getBoolean("TMG_TURNGEAR"), MboConstants.NOACCESSCHECK)
                
                logger.debug("Loaded nonpersistent fields from LOCATIONMETER for MEASUREPOINT: " + 
                             str(mbo.getString("METERNAME")))

except Exception as e:
    logger.error("Error in measurepoint.obj.init: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MEASUREPOINT.OBJ.INIT",
    "description": "Initialize MEASUREPOINT record (converted from cond_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MEASUREPOINT_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize MEASUREPOINT record",
            "objectName": "MEASUREPOINT",
            "initializeValue": True
        }
    ]
}
