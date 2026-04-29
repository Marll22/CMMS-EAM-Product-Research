################################################################################
# Script: incident.reportedphone.action.py
# Attribute Launch Point - ACTION
#
# Launch Point: INCIDENT.REPORTEDPHONE.ACTION
# Object: INCIDENT
# Attribute: REPORTEDPHONE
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
#   Restore the reported-by person's primary phone number if someone tries to
#   change it. Ensures data integrity by syncing with PERSON.PHONE relationship.
#
# BUSINESS REQUIREMENTS:
#   - Reportedphone field should always reflect the primary phone of reported-by person
#   - If changed, automatically restore to primary phone from PERSON table
#
# TRM CONVERSION:
#   Source File: incident_rules.xml
#   Rule ID: 0424586574504558339
#   TRM Event: OnChange
#   Field: reportedphone
#   Original JS: Lookup primary phone from PHONE relationship and restore if changed
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INCIDENT")
className = "incident.reportedphone.action"


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Processing reportedphone change")
    
    # Get reportedbyid and current reportedphone value
    reportedbyid = mbo.getString("REPORTEDBYID")
    reportedphone = mbo.getString("REPORTEDPHONE")
    
    if reportedbyid:
        # Get primary phone for reported-by person
        phoneSet = mbo.getMboSet("$phone", "PHONE", 
                                 "isprimary=1 and personid='" + reportedbyid + "'")
        
        if phoneSet and not phoneSet.isEmpty():
            phoneMbo = phoneSet.getMbo(0)
            primary_phonenum = phoneMbo.getString("PHONENUM")
            
            # If reported phone doesn't match primary phone, restore it
            if primary_phonenum and primary_phonenum != reportedphone:
                mbo.setFieldFlag("REPORTEDPHONE", MboConstants.READONLY, False)
                mbo.setValue("REPORTEDPHONE", primary_phonenum, MboConstants.NOACCESSCHECK)
                logger.debug(className + ": Restored reportedphone to primary phone: " + primary_phonenum)
        
        if phoneSet:
            phoneSet.close()
    
    logger.debug(className + ": Reportedphone change processed")

except Exception as e:
    logger.error(className + ": Error processing reportedphone change: " + str(e))
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INCIDENT.REPORTEDPHONE.ACTION",
    "description": "Restore reported-by primary phone if changed",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INCIDENT_REPORTEDPHONE_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Sync reportedphone with person's primary phone",
            "objectName": "INCIDENT",
            "attributeName": "REPORTEDPHONE",
            "runAction": True
        }
    ]
}
