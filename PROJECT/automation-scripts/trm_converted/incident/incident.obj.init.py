################################################################################
# Script: incident.obj.init.py
# Object Launch Point - INIT
#
# Launch Point: INCIDENT.OBJ.INIT
# Object: INCIDENT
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
#   Initialize INCIDENT record - handle readonly permissions based on status,
#   site validation, and ESS security group permissions for reported-by fields.
#
# BUSINESS REQUIREMENTS:
#   - Ticket only editable if user's default site matches ticket site
#   - Reportedby fields only editable for ESS groups (C2_WM-ADMIN, C2_SYSADM)
#   - Entire record readonly after Manager Approval (status = APPROVED)
#   - Manager review fields readonly if user not in responsible manager group
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule IDs: 04243447062975435419, 04243447062976622294
#   TRM Event: OnInit
#   appfamily: INCIDENT
#   Original JS: Site validation, ESS group checks, status-based readonly logic
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "incident.obj.init"


# ==========================================================================================
# HELPER FUNCTIONS
# ==========================================================================================

def user_in_group(group_name):
    """Check if current user is member of specified security group"""
    try:
        user = mbo.getUserInfo()
        groupList = user.getGroupList()
        for grp in groupList:
            if grp.getGroupName() == group_name:
                return True
        return False
    except:
        return False


def user_in_person_group(person_group_name, username, siteid):
    """Check if user is member of a person group"""
    try:
        personGroupSet = mbo.getMboSet("$persongroup", "PERSONGROUP", 
                                       "persongroup='" + person_group_name + "' and respparty='" + username + "' and siteid='" + siteid + "'")
        if personGroupSet and not personGroupSet.isEmpty():
            personGroupSet.close()
            return True
        personGroupSet.close()
        return False
    except:
        return False


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Initializing INCIDENT record")
    
    # Get current user info
    userInfo = mbo.getUserInfo()
    username = userInfo.getUserName()
    user_site = userInfo.getDefsite()
    
    # Get record values
    siteid = mbo.getString("SITEID")
    status = mbo.getString("STATUS")
    orgid = mbo.getString("ORGID")
    reportedpriority = mbo.getInt("REPORTEDPRIORITY")
    tmg_aitype = mbo.getString("TMG_AITYPE")
    tmg_respmgr = mbo.getString("TMG_RESPMGR")
    
    # Rule 1: Ensure ticket only editable if user's default site matches ticket site
    if siteid != user_site:
        mbo.setFieldFlag("SITEID", MboConstants.READONLY, True)
        # Make entire record readonly
        mbo.setFlag(MboConstants.READONLY, True)
        logger.debug(className + ": Record set to readonly - site mismatch (user: " + user_site + ", ticket: " + siteid + ")")
    
    # Rule 2: Ensure reportedby fields only editable if user in ESS groups
    is_ess_admin = user_in_group("C2_WM-ADMIN") or user_in_group("C2_SYSADM")
    if not is_ess_admin:
        mbo.setFieldFlag("REPORTEDBYID", MboConstants.READONLY, True)
        mbo.setFieldFlag("REPORTEDBYNAME", MboConstants.READONLY, True)
        mbo.setFieldFlag("REPORTEDEMAIL", MboConstants.READONLY, True)
        mbo.setFieldFlag("REPORTEDPHONE", MboConstants.READONLY, True)
        logger.debug(className + ": Reportedby fields set to readonly - user not in ESS groups")
    
    # Rule 3: Protect entire record after Manager Approval
    if status == "APPROVED":
        mbo.setFlag(MboConstants.READONLY, True)
        logger.debug(className + ": Record set to readonly - status is APPROVED")
    
    # Rule 4: Manager review required field readonly logic (ORG1 org only)
    if orgid == "ORG1":
        if reportedpriority == 1 or reportedpriority == 2:
            mbo.setFieldFlag("TMG_MANREVREQ", MboConstants.READONLY, True)
        elif reportedpriority == 3:
            if tmg_aitype in ["CA", "CAPR", "EFFR"]:
                mbo.setFieldFlag("TMG_MANREVREQ", MboConstants.READONLY, True)
    
    # Rule 5: Manager approval fields readonly if user not in responsible manager group
    if tmg_respmgr:
        if not user_in_person_group(tmg_respmgr, username, user_site):
            mbo.setFieldFlag("TMG_MANAGER", MboConstants.READONLY, True)
            mbo.setFieldFlag("TMG_MANDATE", MboConstants.READONLY, True)
            mbo.setFieldFlag("TMG_MANCOMMENTS", MboConstants.READONLY, True)
            logger.debug(className + ": Manager fields set to readonly - user not in responsible manager group")
    
    logger.debug(className + ": INCIDENT record initialized successfully")

except Exception as e:
    logger.error(className + ": Error initializing INCIDENT record: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INCIDENT.OBJ.INIT",
    "description": "Initialize INCIDENT record with security and readonly logic",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INCIDENT_OBJ_INIT",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Initialize INCIDENT record permissions and readonly flags",
            "objectName": "INCIDENT",
            "initializeValue": True
        }
    ]
}
