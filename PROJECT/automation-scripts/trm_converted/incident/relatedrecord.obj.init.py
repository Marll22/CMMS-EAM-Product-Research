################################################################################
# Script: relatedrecord.obj.init.py
# Object Launch Point - INIT
#
# Launch Point: RELATEDRECORD.OBJ.INIT
# Object: RELATEDRECORD
#
# Author: TRM Conversion
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-12  TRM Conversion             Initial conversion from incident_rules.xml
#
################################################################################
#
# DESCRIPTION:
#   Initialize RELATEDRECORD object. Populates nonpersistent TMG fields for
#   display based on the type of related record (PM, MASTERPM, WORKORDER, etc.)
#
# BUSINESS REQUIREMENTS:
#   - Populate description, status, frequency fields from related PM records
#   - Populate CMT number when related record is a CMT workorder
#   - Handle readonly state based on parent INCIDENT record
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule IDs: 0431611483079614090, 0431887135326337610
#   TRM Event: OnInit
#   appfamily: RELATEDRECORD
#   Original JS: Populate TMG fields based on relatedrecclass type
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "relatedrecord.obj.init"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Initializing RELATEDRECORD record")
    
    # Make record editable initially
    mbo.setFieldFlag(MboConstants.READONLY, False)
    
    # Get parent record
    parent = mbo.getOwner()
    if parent and parent.getName() == "INCIDENT":
        parent_readonly = parent.getBoolean(MboConstants.READONLY)
        parent.setFlag(MboConstants.READONLY, False)
    
    # Get related record class
    relatedrecclass = mbo.getString("RELATEDRECCLASS")
    relatedreckey = mbo.getString("RELATEDRECKEY")
    
    # Rule 1: Handle WORKORDER related records (CMT type)
    if relatedrecclass == "WORKORDER":
        relatedrecWOSet = mbo.getMboSet("RELATEDRECWO")
        if relatedrecWOSet and not relatedrecWOSet.isEmpty():
            relatedWO = relatedrecWOSet.getMbo(0)
            worktype = relatedWO.getString("WORKTYPE")
            
            if worktype == "CMT":
                relatedrecwonum = mbo.getString("RELATEDRECWONUM")
                mbo.setValue("TMG_CMTNUM", relatedrecwonum, MboConstants.NOACCESSCHECK)
                logger.debug(className + ": Set TMG_CMTNUM from CMT workorder")
    
    # Rule 2: Handle PM related records
    if relatedrecclass == "PM":
        mbo.setValue("TMG_PMNUM", relatedreckey, MboConstants.NOACCESSCHECK)
        
        pmSet = mbo.getMboSet("TMG_PM")
        if pmSet and not pmSet.isEmpty():
            pm = pmSet.getMbo(0)
            mbo.setValue("TMG_DESCRIPTION", pm.getString("DESCRIPTION"), MboConstants.NOACCESSCHECK)
            mbo.setValue("TMG_STATUS", pm.getString("STATUS"), MboConstants.NOACCESSCHECK)
            mbo.setValue("TMG_PMFREQ", pm.getString("FREQUENCY"), MboConstants.NOACCESSCHECK)
            logger.debug(className + ": Populated TMG fields from PM record")
    
    # Rule 3: Handle MASTERPM related records
    if relatedrecclass == "MASTERPM":
        mbo.setValue("TMG_MASTERPMNUM", relatedreckey, MboConstants.NOACCESSCHECK)
        
        mpmSet = mbo.getMboSet("TMG_MASTERPM")
        if mpmSet and not mpmSet.isEmpty():
            mpm = mpmSet.getMbo(0)
            mbo.setValue("TMG_DESCRIPTION", mpm.getString("DESCRIPTION"), MboConstants.NOACCESSCHECK)
            mbo.setValue("TMG_PMFREQ", mpm.getString("FREQUENCY"), MboConstants.NOACCESSCHECK)
            logger.debug(className + ": Populated TMG fields from MASTERPM record")
    
    # Restore parent readonly state if needed
    if parent and parent.getName() == "INCIDENT" and parent_readonly:
        parent.setFlag(MboConstants.READONLY, True)
    
    logger.debug(className + ": RELATEDRECORD initialized successfully")

except Exception as e:
    logger.error(className + ": Error initializing RELATEDRECORD: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "RELATEDRECORD.OBJ.INIT",
    "description": "Initialize RELATEDRECORD with TMG fields from related objects",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "RELATEDRECORD_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Populate TMG fields based on related record type",
            "objectName": "RELATEDRECORD",
            "initializeValue": True
        }
    ]
}
