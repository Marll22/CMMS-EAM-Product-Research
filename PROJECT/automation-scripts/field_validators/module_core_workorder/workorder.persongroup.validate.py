################
# Script: Work Order Person Group Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WOPERSONGROUP_VALIDATE
# Object: WORKORDER
# Attribute: PERSONGROUP
#
# Author: SDK Conversion Tool
#
# Naming Convention: workorder.persongroup.validate.py
#
# Conversion: Converted from TMG_FldWOPersonGroup.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWOPersonGroup.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WORKORDER.PERSONGROUP
#
# History:
# 20080729  SRI   Created - Original Java version
# 20081021  MNA   Defect fixes 001755,001756,001757
# 20140725  ST    Modified to fix ALM-2846
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WO Person Group
################

from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat

# Script: TMG_FldWOPersonGroup - action() method
# Purpose: Populate department and lead when person group is selected

# Get the current Work Order MBO
workorder = mbo

# Check if organization is NOT 'ORG1'
orgid = workorder.getString("ORGID")

if orgid != "ORG1":
    # If PERSONGROUP has a value, populate department
    if not workorder.isNull("PERSONGROUP"):
        personGroup = workorder.getString("PERSONGROUP")
        
        # Get the person group record to retrieve department
        personGroupSet = workorder.getMboSet("PERSONGROUP")
        if personGroupSet and not personGroupSet.isEmpty():
            personGroupMbo = personGroupSet.getMbo(0)
            department = personGroupMbo.getString("TMG_DEPARTMENT")
            
            # Set the department on the work order
            if department:
                workorder.setValue("TMG_DEPARTMENT", department, MboConstants.NOACCESSCHECK)
    else:
        # Clear department if person group is cleared
        workorder.setValueNull("TMG_DEPARTMENT")

# Populate LEAD field when PERSONGROUP is selected
if not workorder.isNull("PERSONGROUP"):
    personGroup = workorder.getString("PERSONGROUP")
    site = workorder.getString("SITEID")
    currentLead = workorder.getString("LEAD")
    
    # Get person group members
    personGroupSet = workorder.getMboSet("$PERSONGROUPTEAM", "PERSONGROUPTEAM", 
                                         "persongroup='" + personGroup + "'")
    
    # Check if current lead is still in the team
    leadStillValid = False
    siteDefaultPerson = None
    groupDefaultPerson = None
    
    # Loop through team members
    personGroupTeam = personGroupSet.moveFirst()
    while personGroupTeam:
        person = personGroupTeam.getString("RESPPARTY")
        
        # Check for site default
        if personGroupTeam.getBoolean("SITEDEFAULT"):
            siteDefaultPerson = person
            
        # Check for group default
        if personGroupTeam.getBoolean("GROUPDEFAULT"):
            groupDefaultPerson = person
            
        # Check if current lead is in team
        if currentLead and person == currentLead:
            leadStillValid = True
            
        personGroupTeam = personGroupSet.moveNext()
    
    # Set lead if current lead is not valid or empty
    if not currentLead or not leadStillValid:
        # Prefer site default, then group default
        newLead = siteDefaultPerson if siteDefaultPerson else groupDefaultPerson
        
        if newLead:
            workorder.setValue("LEAD", newLead, MboConstants.NOACCESSCHECK)
    
    # Close the temporary set
    personGroupSet.close()

scriptConfig="""{
    "autoscript": "TMG.WOPERSONGROUP.VALIDATE",
    "description": "Populates department and lead when person group is selected on work order",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKORDER.PERSONGROUP.VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Work Order Person Group Validator",
            "objectName": "WORKORDER",
            "attributeName": "PERSONGROUP",
            "runAction": true
        },
        {
            "launchPointName": "PLUSPERMIT.PERSONGROUP.VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Plus Permit Person Group Validator",
            "objectName": "PLUSPERMIT",
            "attributeName": "PERSONGROUP",
            "runAction": true
        }
    ]
}"""
