################################################################################
# Script: incident.reportedemail.action.py
# Attribute Launch Point - ACTION
#
# Launch Point: INCIDENT.REPORTEDEMAIL.ACTION
# Object: INCIDENT
# Attribute: REPORTEDEMAIL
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
#   Restore the reported-by person's primary email if someone tries to change it.
#   Ensures data integrity by syncing with PERSON.EMAIL relationship.
#
# BUSINESS REQUIREMENTS:
#   - Reportedemail field should always reflect the primary email of reported-by person
#   - If changed, automatically restore to primary email from PERSON table
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule ID: 0424587846640169046
#   TRM Event: OnChange
#   Field: reportedemail
#   Original JS: Lookup primary email from EMAIL relationship and restore if changed
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "incident.reportedemail.action"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing reportedemail change")
    
    # Get reportedbyid and current reportedemail value
    reportedbyid = mbo.getString("REPORTEDBYID")
    reportedemail = mbo.getString("REPORTEDEMAIL")
    
    if reportedbyid:
        # Get primary email for reported-by person
        emailSet = mbo.getMboSet("$email", "EMAIL", 
                                 "isprimary=1 and personid='" + reportedbyid + "'")
        
        if emailSet and not emailSet.isEmpty():
            emailMbo = emailSet.getMbo(0)
            primary_emailaddress = emailMbo.getString("EMAILADDRESS")
            
            # If reported email doesn't match primary email, restore it
            if primary_emailaddress and primary_emailaddress != reportedemail:
                mbo.setFieldFlag("REPORTEDEMAIL", MboConstants.READONLY, False)
                mbo.setValue("REPORTEDEMAIL", primary_emailaddress, MboConstants.NOACCESSCHECK)
                logger.debug(className + ": Restored reportedemail to primary email: " + primary_emailaddress)
        
        if emailSet:
            emailSet.close()
    
    logger.debug(className + ": Reportedemail change processed")

except Exception as e:
    logger.error(className + ": Error processing reportedemail change: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INCIDENT.REPORTEDEMAIL.ACTION",
    "description": "Restore reported-by primary email if changed",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INCIDENT_REPORTEDEMAIL_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Sync reportedemail with person's primary email",
            "objectName": "INCIDENT",
            "attributeName": "REPORTEDEMAIL",
            "runAction": True
        }
    ]
}
