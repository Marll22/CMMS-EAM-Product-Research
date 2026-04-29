# ============================================================================
# Maximo Automation Script: measurement.obj.init.py
# Object Launch Point - MEASUREMENT (Condition Monitoring Readings)
# ============================================================================
#
# Script Configuration:
# ---------------------
# - Script Name: measurement.obj.init.py
# - Launch Point: MEASUREMENT (Object)
# - Event: initializeValue / init
# - scriptConfig:
#     initializeValue: true
#
# Description:
# ------------
# Set fields to readonly when measurement source is "OPROUNDS" and user is not 
# in EZMAXROUNDSADMIN person group. This protects operator rounds data from 
# being edited by unauthorized users.
#
# Business Requirements:
# ----------------------
# - Check if TMG_SOURCE = "OPROUNDS"
# - Verify if user is NOT in EZMAXROUNDSADMIN person group
# - If both conditions true, set measurement fields to readonly:
#   - measurementvalue
#   - observation
#   - tmg_remarks
#   - tmg_noreading
#   - startmeasure
#   - endmeasure
#
# Dependencies:
# -------------
# - MEASUREMENT.TMG_SOURCE field
# - Person group: EZMAXROUNDSADMIN
# - Helper function: user_in_person_group()
#
# Source TRM Rule:
# ----------------
# - TRM File: cond_rules.xml
# - TRM Event: OnInit
# - Rule ID: 0431944308016890954
# - Modified By: MAXADMIN
# - Modified Date: 2023-10-16 16:21:20
#
# ============================================================================

from psdi.mbo import MboConstants, MboSetRemote
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script.measurement.obj.init")

def user_in_person_group(person_group_name, username, siteid):
    """
    Check if user is a member of a person group.
    
    Args:
        person_group_name: Name of the person group
        username: Username to check
        siteid: Site ID for the record
    
    Returns:
        Boolean indicating if user is in the person group
    """
    try:
        # Get MXServer and construct query
        mxserver = MXServer.getMXServer()
        
        # Query PERSONGROUPTEAM table for membership
        query = ("PERSONGROUP = '" + person_group_name + "' " +
                 "AND RESPPARTYGROUP IN (" +
                 "SELECT PERSONID FROM PERSON WHERE PERSONID = '" + username + "' " +
                 "UNION " +
                 "SELECT PERSONID FROM PERSON WHERE PERSONID IN (" +
                 "SELECT PERSONID FROM LABOR WHERE LABORCODE = '" + username + "'))")
        
        # Get system user info for the query
        userInfo = mxserver.getSystemUserInfo()
        pg_set = mxserver.getMboSet("PERSONGROUPTEAM", userInfo)
        pg_set.setWhere(query)
        pg_set.reset()
        
        result = not pg_set.isEmpty()
        pg_set.close()
        
        return result
        
    except Exception as e:
        logger.error("Error checking person group membership: " + str(e))
        return False

try:
    # Check if source is OPROUNDS
    if not mbo.isNull("TMG_SOURCE") and mbo.getString("TMG_SOURCE") == "OPROUNDS":
        # Get current username
        username = mbo.getUserInfo().getUserName()
        siteid = mbo.getString("SITEID") if not mbo.isNull("SITEID") else ""
        
        # Check if user is NOT in EZMAXROUNDSADMIN person group
        if not user_in_person_group("EZMAXROUNDSADMIN", username, siteid):
            # Set fields to readonly
            mbo.setFieldFlag("MEASUREMENTVALUE", MboConstants.READONLY, True)
            mbo.setFieldFlag("OBSERVATION", MboConstants.READONLY, True)
            mbo.setFieldFlag("TMG_REMARKS", MboConstants.READONLY, True)
            mbo.setFieldFlag("TMG_NOREADING", MboConstants.READONLY, True)
            mbo.setFieldFlag("STARTMEASURE", MboConstants.READONLY, True)
            mbo.setFieldFlag("ENDMEASURE", MboConstants.READONLY, True)
            
            logger.debug("Set MEASUREMENT fields to readonly for OPROUNDS source - User: " + 
                         username + ", METERNAME: " + str(mbo.getString("METERNAME")))

except Exception as e:
    logger.error("Error in measurement.obj.init: " + str(e))
    raise

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "MEASUREMENT.OBJ.INIT",
    "description": "Initialize MEASUREMENT record (converted from cond_rules.xml)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "MEASUREMENT_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize MEASUREMENT record",
            "objectName": "MEASUREMENT",
            "initializeValue": True
        }
    ]
}
